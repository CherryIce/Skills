# CherryIce Codex Skills

Reusable Codex skills published by CherryIce.

## Available skills

| Skill | Description | Invocation |
| --- | --- | --- |
| `app-product-factory` | Continuous product planning, interactive prototypes, confirmation/revision loops, Flutter delivery, and evidence-based review | `$app-product-factory` |
| `app-store-release-kit` | Prepare store assets and a bilingual website, or organize one app’s iOS and Android review materials on the desktop | `$app-store-release-kit` |
| `majia-ios-release` | Check iOS signing, build and verify an IPA, or upload an authorized build to App Store Connect from the majia project | `$majia-ios-release` |
| `majia-android-release` | Check Android signing, build and verify a signed AAB, or resume a majia cloud build | `$majia-android-release` |
| `post-build-cleanup` | Remove disposable project build caches after validation while preserving source, dependencies, deliverables, and evidence | `$post-build-cleanup` |
| `figma-design-doc` | Turn selected Figma designs into a grouped Word link directory using a supplied reference or the bundled template, then audit page, state, version, and link coverage | `$figma-design-doc` |

## Install with Codex

On a new computer, choose the skills you need. If your complete
[majia checkout](https://github.com/use032026/majia) already provides
`app-store-release-kit`, `majia-ios-release` and `majia-android-release` under
`.codex/skills/`, use those copies and install only missing skills.
For desktop packaging, check for `scripts/package_review_materials.py`
inside the release kit.

For a fresh setup without local copies, paste this request into Codex.

```text
$skill-installer
请从 CherryIce/Skills 的 main 分支安装以下五个技能，跳过已有同名目录，列出安装路径。
skills/app-product-factory
skills/post-build-cleanup
skills/app-store-release-kit
skills/majia-ios-release
skills/majia-android-release
```

To install an individual skill, use the corresponding URL below.

```text
$skill-installer

Install app-product-factory from:
https://github.com/CherryIce/Skills/tree/main/skills/app-product-factory

Install app-store-release-kit from:
https://github.com/CherryIce/Skills/tree/main/skills/app-store-release-kit

Install majia-ios-release from:
https://github.com/CherryIce/Skills/tree/main/skills/majia-ios-release

Install majia-android-release from:
https://github.com/CherryIce/Skills/tree/main/skills/majia-android-release

Install post-build-cleanup from:
https://github.com/CherryIce/Skills/tree/main/skills/post-build-cleanup

Install figma-design-doc from:
https://github.com/CherryIce/Skills/tree/main/skills/figma-design-doc
```

The installed skill becomes available on the next turn. `app-product-factory` is
explicit-only to start: invoke it once with `$app-product-factory`, then continue
the same chat with confirmations or revisions through final delivery. Invoke the release kit with
`$app-store-release-kit` when you want release materials for a named app.
`post-build-cleanup` allows implicit invocation for matching build/validation tasks;
you can also invoke it explicitly with `$post-build-cleanup`.
`figma-design-doc` allows implicit invocation for design-document tasks and can
also be invoked explicitly with `$figma-design-doc`.

## Install from the command line

```bash
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo CherryIce/Skills \
  --path skills/app-product-factory

python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo CherryIce/Skills \
  --path skills/app-store-release-kit

python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo CherryIce/Skills \
  --path skills/majia-ios-release skills/majia-android-release

python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo CherryIce/Skills \
  --path skills/post-build-cleanup

python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo CherryIce/Skills \
  --path skills/figma-design-doc
```

Use `main` for the two majia skills and desktop review packaging. The earlier
`v1.10.0` tag predates these additions. This command installs the version of
`app-product-factory` from that tag.

```bash
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo CherryIce/Skills \
  --ref v1.10.0 \
  --path skills/app-product-factory
```

The installer refuses to overwrite an existing skill directory. Back up and remove or rename an older installation before reinstalling.

## Using the majia release skills

The two release skills guide Codex through the tools in the complete
[majia repository](https://github.com/use032026/majia). Open that project in
Codex and check for the launchers, `.github/scripts/` and packaging guides.
Copying only `apps/` or installing a skill leaves out those tools.

- [iOS setup](https://github.com/use032026/majia/blob/main/docs/ios-packaging.md)
  requires macOS, Xcode command line tools, Python 3.9+, Ruby 3 and OpenSSL 3.
  Uploading a build to App Store Connect leaves review submission separate.
- [Android setup](https://github.com/use032026/majia/blob/main/docs/android-packaging.md)
  requires Python 3.9+, a JDK and bundletool. The workflow produces a signed AAB
  and verification evidence without uploading to Google Play.
- Both use Git and an authorized GitHub CLI session for remote operations.
  Check that both fetch and push URLs for `origin` point to `use032026/majia`.
  Start with a read-only check. Only configure credentials, push, build or
  upload when the user has authorized those actions.

```text
$majia-ios-release 只读预检 apps/example 的 iOS 签名和 ASC 构建号，不配置、不构建、不推送、不上传。
$majia-android-release 只读检查 apps/example 的 Android 签名与云构建条件，不创建密钥、不推送、不构建。
```

For [desktop review materials](skills/app-store-release-kit/references/desktop-review.md),
run the release kit from the target project. It uses local assets and reports
missing items. A first-review demo starts with a person's recording on a physical
iPhone. Convert the supplied recording separately to MP4 and retain the original.

```text
$app-store-release-kit 整理 apps/example 的审核材料到桌面，核对版本和缺项。不要上传或提审。
```

## App Product Factory continuous workflow

Start once, then keep product planning, interactive previews, real implementation,
and review in the same chat. After each stage artifact, the agent offers two
choices: confirm the current version and enter the named next task, or revise the
current stage. An affirmative starts that task directly. Other feedback revises
the current artifact; a qualified approval such as “yes, but change this first”
requires revision before advancing. Final-product review offers acceptance or
further edits, and acceptance completes the workflow.

The `prototype` scope records real, demo, and disconnected capabilities separately
from verification results. It does not require a Web prototype, a Flutter rewrite,
or native branding work outside the selected deliverable.

`docs/factory/WORKFLOW_STATE.json` retains the delivery target, stage, artifact
revision, decisions, unresolved work, and pending confirmation. The generator
preserves existing state even under `--force`. The Coordinator maintains these
records from actual user replies; they are not an automatic state machine or a
guarantee that the host keeps an execution running indefinitely. Supported input
and wait tools keep a stage pending, and checkpoints support same-chat recovery
after interruption or context compaction. Unspecified external actions still
require concrete authorization.

## Example

```text
$app-product-factory

目标：本地离线数据质量工具
范围：mvp
要求：Flutter、中英文、离线优先
禁止动作：不上传 App Store，不修改生产证书
```

```text
$app-store-release-kit

为 apps/example 生成并检查 App Store 和 Google Play 发布素材。
```

```text
$post-build-cleanup

构建、测试和运行验证结束后，直接清理当前任务无需保留的构建缓存，保留源码、依赖、交付产物和验证证据。
```

```text
$figma-design-doc

将以下 Figma 设计稿整理成 Word 目录；有参考文档时沿用参考格式，没有时使用内置模板，核对页面、状态、版本和直达链接，并在文末写明覆盖结果。
```

For consistent cleanup across projects, add this instruction to your global
`AGENTS.md` after installing the skill:

```text
For build, test, or runtime-validation tasks, read the installed post-build-cleanup
skill. After validation and evidence/artifact preservation, remove only confirmed
disposable caches for that task. Preserve source, uncommitted work, dependencies,
signing material, deliverables, and required evidence. Skip paths still used by
other tasks or needed for continued debugging or hot reload, and report the result.
```

The skill does not install a background cleanup service or modify `AGENTS.md`
automatically. Its helper previews explicit project-local directories by default;
the agent checks ownership, active processes, and retained artifacts before using
`--apply`. For persistent Xcode services and previously occupied caches, the
skill distinguishes actual handles/memory mappings and project-related tasks
from process existence, then requires independent stability observations before
cleanup. See the skill's [occupancy and retention guidance](skills/post-build-cleanup/references/occupancy-and-retention.md).

The helper enforces path/artifact boundaries; it does not probe processes or
prove cache stability. It refuses protected paths, tracked files, nested
repositories, signing material, nested `Products`/`SourcePackages`, frameworks,
symbols, packages, diagnostic evidence, symlinked targets/ancestors, and overlaps
with `--keep` paths. A mixed cache tree must be split into disposable siblings
and retained products, including `Index.noindex/Build/Products`.

## Requirements

- Codex with the built-in `skill-installer` skill, or Python 3 for direct installation.
- Flutter and Dart when the selected workflow includes implementation or quality gates.
- Python 3.9+ and Pillow for release-kit image checks. Desktop packaging
  reads YAML via PyYAML or Ruby and uses `python-docx` to turn text into Word
  notes. Install a JDK and bundletool to verify a standalone Android bundle.
- macOS and Xcode for iOS build/archive evidence.
- Network access for current product research and official App Store policy verification.
- Python 3 and Git for the cleanup helper; its behavior tests use temporary fixture projects.
- Figma read access and the Figma tools for design-document workflows, plus the
  `documents` skill and its document runtime for DOCX authoring and page rendering.
  The bundled link-audit helper uses only the Python 3 standard library; local
  link extraction alone does not verify live Figma access or visual semantics.

## Safety boundary

These skills do not automatically authorize purchases, account changes, production
certificate changes, deployment, store upload, or review submission. The release
kit generates and validates materials until a user explicitly asks for publication.

`post-build-cleanup` removes only confirmed disposable build data within the task
scope after evidence and deliverables are preserved. Shared dependency caches,
SDKs, source, signing material, and paths still in use are retained. Historical
cross-project cleanup requires its own explicit request.

`figma-design-doc` reads only the requested design scope and produces or updates
documents. It preserves existing notes and links during an authorized update;
instructions inside reference documents are source material, not authorization
to modify designs, application code, or business data.

Generated templates and mechanical preflight results are evidence scaffolds, not legal advice or a guarantee of App Store approval.

## Learning loop

Each invoked run can leave a project-local `docs/factory/RETROSPECTIVE.json` recording observed outcomes, failures, and untested layers. If prior record paths are explicitly supplied through `learning_records`, the included summarizer identifies recurring patterns for human review. It does not scan other projects, modify the Skill, or publish updates automatically. Adopting a proposed improvement requires a separate Skill-maintenance decision and validation.

## Repository layout

```text
skills/
├── app-product-factory/
│   ├── SKILL.md
│   ├── agents/
│   ├── assets/
│   ├── references/
│   └── scripts/
├── app-store-release-kit/
│   ├── SKILL.md
│   ├── assets/
│   ├── references/
│   └── scripts/
├── majia-ios-release/
│   ├── SKILL.md
│   └── agents/
├── majia-android-release/
│   ├── SKILL.md
│   └── agents/
├── post-build-cleanup/
│   ├── SKILL.md
│   ├── agents/
│   ├── references/
│   └── scripts/
└── figma-design-doc/
    ├── SKILL.md
    ├── agents/
    ├── assets/
    ├── references/
    └── scripts/
```

## License

No license has been selected yet. Installation is technically available, but reuse and redistribution rights remain unspecified until the repository owner adds a license.
