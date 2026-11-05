"""Behavioral checks for scope-specific factory document generation."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "bootstrap_factory_run.py"
SCOPES = (
    "discovery", "product_design", "prototype", "mvp", "audit", "release_candidate",
)
WORKFLOW_STATE = Path("docs/factory/WORKFLOW_STATE.json")


def legacy_intake(scope="prototype"):
    """A pre-upgrade intake without any new collaboration fields."""
    return {
        "app_name": "便签整理",
        "working_name": "note_sorter",
        "target_user": "需要整理会议便签的人",
        "problem": "便签分散且难以交接",
        "core_loop": "输入便签 → 整理 → 校对 → 导出",
        "scope": scope,
    }


class BootstrapTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name).resolve()
        self.project = self.directory / "项目 with spaces"
        self.project.mkdir()
        self.config_path = self.directory / "intake.json"

    def bootstrap(self, config=None, *extra_args):
        config = legacy_intake() if config is None else config
        self.config_path.write_text(
            json.dumps(config, ensure_ascii=False), encoding="utf-8"
        )
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--project", str(self.project),
             "--config", str(self.config_path), *extra_args],
            capture_output=True, text=True, check=False,
        )

    def test_prototype_generates_product_handoff_without_release_documents(self):
        config = legacy_intake()
        config.update({
            "requested_deliverable": "可交互原型",
            "approved_baseline": "按首版方案制作原型",
            "first_release_scope": ["输入便签", "导出整理结果"],
            "deferred_scope": ["云同步"],
            "open_decisions": ["排序策略仍待体验确认"],
            "prototype_fidelity": "真实导出，演示智能整理",
            "mocked_capabilities": ["智能整理"],
        })
        completed = self.bootstrap(config)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        files = {
            path.relative_to(self.project).as_posix()
            for path in self.project.rglob("*") if path.is_file()
        }
        self.assertEqual(files, {
            "docs/product/FACTORY_INTAKE.json",
            "docs/product/MARKET_EVIDENCE.md",
            "docs/product/PRODUCT_BRIEF.md",
            "docs/product/DIFFERENTIATION.md",
            "docs/product/PROTOTYPE_REVIEW.md",
            "docs/factory/RETROSPECTIVE.json",
            WORKFLOW_STATE.as_posix(),
        })
        self.assertFalse((self.project / "docs/release").exists())
        saved = json.loads(
            (self.project / "docs/product/FACTORY_INTAKE.json").read_text(encoding="utf-8")
        )
        self.assertEqual(saved, config)
        retrospective = json.loads(
            (self.project / "docs/factory/RETROSPECTIVE.json").read_text(encoding="utf-8")
        )
        self.assertEqual(retrospective["status"], "not_evaluated")
        self.assertEqual(retrospective["lessons"], [])

    def test_all_scopes_start_with_valid_unconfirmed_workflow_state(self):
        for scope in SCOPES:
            with self.subTest(scope=scope):
                self.project = self.directory / scope
                self.project.mkdir()
                completed = self.bootstrap(legacy_intake(scope))
                self.assertEqual(completed.returncode, 0, completed.stderr)
                state = json.loads(
                    (self.project / WORKFLOW_STATE).read_text(encoding="utf-8")
                )
                self.assertEqual(state, {
                    "schema_version": 1,
                    "status": "not_started",
                    "current_stage": scope,
                    "delivery_target": "",
                    "artifact_revision": "",
                    "artifact_refs": [],
                    "confirmed_decisions": [],
                    "unresolved_items": [],
                    "next_stage": None,
                    "pending_confirmation": None,
                    "history": [],
                })

    def test_old_intake_without_collaboration_fields_still_renders(self):
        completed = self.bootstrap()
        self.assertEqual(completed.returncode, 0, completed.stderr)
        for name in ("PRODUCT_BRIEF.md", "PROTOTYPE_REVIEW.md"):
            content = (self.project / "docs/product" / name).read_text(encoding="utf-8")
            self.assertNotRegex(content, r"\{\{[A-Z0-9_]+\}\}")
        self.assertEqual(
            json.loads((self.project / "docs/product/FACTORY_INTAKE.json").read_text(encoding="utf-8")),
            legacy_intake(),
        )

    def test_existing_manual_documents_and_intake_are_preserved(self):
        brief = self.project / "docs/product/PRODUCT_BRIEF.md"
        review = self.project / "docs/product/PROTOTYPE_REVIEW.md"
        intake = self.project / "docs/product/FACTORY_INTAKE.json"
        brief.parent.mkdir(parents=True)
        existing = {
            brief: "已确认首版范围，不得替换。\n".encode("utf-8"),
            review: "用户反馈：保留当前布局。\n".encode("utf-8"),
            intake: b'{"custom": true}\n',
        }
        for path, content in existing.items():
            path.write_bytes(content)
        completed = self.bootstrap()
        self.assertEqual(completed.returncode, 0, completed.stderr)
        for path, content in existing.items():
            self.assertEqual(path.read_bytes(), content)
        self.assertTrue((self.project / "docs/product/DIFFERENTIATION.md").exists())

    def test_pending_workflow_state_is_preserved_even_when_forcing_documents(self):
        # Preserve exact bytes as well as meaning, including hand-edited layout.
        existing_state = (
            '{\r\n  "schema_version": 1, "status": "awaiting_confirmation",\r\n'
            '  "current_stage": "product_design", "artifact_revision": "r3",\r\n'
            '  "artifact_refs": ["docs/product/PRODUCT_BRIEF.md"],\r\n'
            '  "confirmed_decisions": ["本地优先"], "unresolved_items": [],\r\n'
            '  "next_stage": "prototype",\r\n'
            '  "pending_confirmation": {"artifact_revision": "r3", '
            '"prompt": "是否确认当前方案？"},\r\n'
            '  "history": [{"event": "artifact_updated", "revision": "r3"}]\r\n'
            '}\r\n'
        ).encode("utf-8")
        for force in (False, True):
            with self.subTest(force=force):
                self.project = self.directory / ("forced" if force else "ordinary")
                self.project.mkdir()
                state_path = self.project / WORKFLOW_STATE
                state_path.parent.mkdir(parents=True)
                state_path.write_bytes(existing_state)
                brief = self.project / "docs/product/PRODUCT_BRIEF.md"
                brief.parent.mkdir(parents=True)
                existing_brief = b"Previously reviewed product plan.\n"
                brief.write_bytes(existing_brief)

                extra_args = ("--force",) if force else ()
                completed = self.bootstrap(legacy_intake(), *extra_args)
                self.assertEqual(completed.returncode, 0, completed.stderr)
                self.assertEqual(state_path.read_bytes(), existing_state)
                self.assertIn(f"SKIP {state_path}", completed.stdout)
                if force:
                    self.assertNotEqual(brief.read_bytes(), existing_brief)
                else:
                    self.assertEqual(brief.read_bytes(), existing_brief)

    def test_force_preserves_noncanonical_legacy_workflow_state(self):
        state_path = self.project / WORKFLOW_STATE
        state_path.parent.mkdir(parents=True)
        existing_state = b'legacy-state\r\npending_confirmation: keep user decision\r\n'
        state_path.write_bytes(existing_state)
        completed = self.bootstrap(legacy_intake(), "--force")
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(state_path.read_bytes(), existing_state)
        self.assertIn(f"SKIP {state_path}", completed.stdout)

    def test_dry_run_leaves_project_empty_for_every_scope(self):
        for scope in SCOPES:
            with self.subTest(scope=scope):
                self.project = self.directory / scope
                self.project.mkdir()
                completed = self.bootstrap(legacy_intake(scope), "--dry-run")
                self.assertEqual(completed.returncode, 0, completed.stderr)
                self.assertEqual(list(self.project.iterdir()), [])
                self.assertIn(WORKFLOW_STATE.as_posix(), completed.stdout)

    def test_force_dry_run_preserves_existing_files_and_creates_nothing(self):
        existing = self.project / "docs/product/PRODUCT_BRIEF.md"
        existing.parent.mkdir(parents=True)
        existing.write_bytes(b"Existing plan.\r\n")
        before = {
            path.relative_to(self.project): path.read_bytes()
            for path in self.project.rglob("*") if path.is_file()
        }
        before_paths = set(self.project.rglob("*"))
        completed = self.bootstrap(legacy_intake(), "--force", "--dry-run")
        self.assertEqual(completed.returncode, 0, completed.stderr)
        after = {
            path.relative_to(self.project): path.read_bytes()
            for path in self.project.rglob("*") if path.is_file()
        }
        self.assertEqual(after, before)
        self.assertEqual(set(self.project.rglob("*")), before_paths)
        self.assertIn(WORKFLOW_STATE.as_posix(), completed.stdout)

    def test_unsupported_scope_is_rejected_without_writes(self):
        completed = self.bootstrap(legacy_intake("publish_everywhere"))
        self.assertEqual(completed.returncode, 2)
        self.assertIn("Unsupported scope", completed.stderr)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_existing_design_and_mvp_scopes_do_not_gain_prototype_report(self):
        for scope, has_functional_review in (("product_design", False), ("mvp", True)):
            with self.subTest(scope=scope):
                self.project = self.directory / scope
                self.project.mkdir()
                completed = self.bootstrap(legacy_intake(scope))
                self.assertEqual(completed.returncode, 0, completed.stderr)
                self.assertTrue((self.project / "docs/product/PRODUCT_BRIEF.md").exists())
                self.assertFalse((self.project / "docs/product/PROTOTYPE_REVIEW.md").exists())
                self.assertEqual(
                    (self.project / "docs/release/FUNCTIONAL_REVIEW.md").exists(),
                    has_functional_review,
                )


if __name__ == "__main__":
    unittest.main()
