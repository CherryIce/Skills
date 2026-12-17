"""Isolated checks for the installed skill. No project scripts or signing keys."""
import hashlib
import json
import os
from pathlib import Path
import site
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from review_desktop_bundle import collect_aab
from validate_release_kit import accepted_play_shape


SCRIPT = Path(__file__).resolve().with_name("package_review_materials.py")


class DesktopReviewTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.home = Path(scratch.name).resolve()
        self.repo = self.home / "sample repo"
        self.app = self.repo / "apps" / "project" / "client"
        self.app.mkdir(parents=True)
        (self.app / "pubspec.yaml").write_text("name: client\nversion: 1.0.0+3\n")
        (self.app / "release-kit.yml").write_text(
            "identity:\n  app_name: Sample App\n  android_package: org.example.demo\n"
            "  bundle_id: org.example.ios\n  version: 1.0.0\n"
        )

    def invoke(self, *args, cwd=None, success=True):
        # Preserve Python packages installed with --user while isolating ~/Desktop.
        env = {**os.environ, "HOME": str(self.home), "PYTHONUSERBASE": site.getuserbase()}
        result = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), *args], cwd=cwd or self.repo,
            env=env, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)
        return result

    def test_install_outside_repo_and_keep_previous_output(self):
        listing = self.app / "artifacts/app-store-listing"
        listing.mkdir(parents=True)
        (listing / "description-en.txt").write_text("Example text")
        (listing / "private.txt").write_text("Ignore this file")
        (listing / "demo.mov").write_bytes(b"fixture")
        dest = self.home / "Desktop/Sample App"
        self.invoke("Sample App", cwd=self.app)
        self.assertTrue((dest / "iOS/App审核信息填写说明.md").is_file())
        self.assertEqual((dest / "iOS/app-store-listing/description-en.txt").read_text(), "Example text")
        self.assertFalse(list(dest.rglob("private.txt")) + list(dest.rglob("*.mov")))
        report = (dest / "材料核对.md").read_text()
        self.assertIn("1.0.0+3", report)
        self.assertNotIn(str(self.home), report)
        another = self.invoke("org.example.ios")
        self.assertNotEqual(Path(another.stdout.splitlines()[0]), dest)
        self.invoke("apps/project", "--output", str(dest), success=False)
        self.assertEqual((dest / "材料核对.md").read_text(), report)

    def test_ambiguous_name_requires_path(self):
        other = self.repo / "apps/other"
        other.mkdir()
        (other / "release-kit.yml").write_bytes((self.app / "release-kit.yml").read_bytes())
        self.assertIn("多个匹配", self.invoke("Sample App", success=False).stderr)
        self.assertFalse((self.home / "Desktop").exists())
        self.invoke("apps/project/client")

    def test_no_output_inside_the_app(self):
        dest = self.app / "new"
        result = self.invoke(str(self.app), "--output", str(dest), success=False)
        self.assertIn("项目目录之外", result.stderr)
        self.assertFalse(dest.exists())

    def test_record_match_and_invalid_digests(self):
        release = self.app / "artifacts/android-release-fixture"
        release.mkdir(parents=True)
        aab = release / "demo.aab"
        with ZipFile(aab, "w") as archive:
            for name in ("BundleConfig.pb", "base/manifest/AndroidManifest.xml",
                         "META-INF/MANIFEST.MF", "META-INF/TEST.SF", "META-INF/TEST.RSA"):
                archive.writestr(name, b"fixture")
        record = dict(aab=aab.name, package="org.example.demo", version_name="1.0.0",
                      version_code=3, debuggable=False, test_only=False,
                      certificate_sha256="a" * 64, jarsigner_strict="passed",
                      bundletool_validation="passed")
        for index, digest in enumerate((hashlib.sha256(aab.read_bytes()).hexdigest(), "b" * 64, 10**63)):
            with self.subTest(index=index), patch("review_desktop_verify._bundletool", side_effect=ValueError):
                (release / "verification.json").write_text(json.dumps(dict(record, sha256=digest)))
                copied, notes = collect_aab(self.app, self.home / str(index), record["package"], None, "1.0.0+3")
                if index == 0:
                    self.assertEqual(copied.read_bytes(), aab.read_bytes())
                    self.assertIn("未重新验签", " ".join(notes))
                else:
                    self.assertIsNone(copied)

    def test_screenshot_bounds(self):
        for shape in ((320, 736), (2300, 1000), (1080, 2400)):
            self.assertTrue(accepted_play_shape(shape))
        for shape in ((319, 640), (2301, 1000), (1900, 3841)):
            self.assertFalse(accepted_play_shape(shape))


if __name__ == "__main__":
    unittest.main()
