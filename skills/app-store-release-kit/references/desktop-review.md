# Desktop review package

Use this workflow when a user names a project and asks to organize its review materials. Resolve the app's path or `release-kit.yml` identity when its source folder differs from its store name. For example, `apps/example/release-kit.yml` can declare `identity.app_name` as `ExampleApp`.

## Run for one project

In Codex, ask `用 $app-store-release-kit 整理 ExampleApp 审核材料到桌面` and replace `ExampleApp` with the target project.

Run from the target repository root. Pass an app path, or look up a name or package ID under `apps/`. Set `release_kit_skill_root` to the directory containing the loaded `SKILL.md`. The example uses the default Codex install location. Use Python 3.9 or later with Pillow for image checks. Generating Word notes from TXT or Markdown also uses `python-docx`. YAML uses PyYAML when available and Ruby on macOS otherwise.

```sh
release_kit_skill_root="${CODEX_HOME:-$HOME/.codex}/skills/app-store-release-kit"
python3 "$release_kit_skill_root/scripts/package_review_materials.py" ExampleApp
python3 "$release_kit_skill_root/scripts/package_review_materials.py" apps/example \
  --review-notes /absolute/path/review-notes-en.txt \
  --aab /absolute/path/ExampleApp-release.aab \
  --output /absolute/path/new-review-package
```

The default path is `~/Desktop/<app-name>`. If that folder exists, the script uses a new timestamped sibling. An explicit output path must be new. Input and output paths may contain spaces.

## Assemble the materials

1. Reuse the target app's local listing files, platform-specific runtime screenshots, preview specs and QA sheets under `artifacts/`. When listing copy is missing, use the parent skill's listing workflow and the target app's source. When finals are missing and matching real platform captures already exist, use the release-kit preview renderer. Record remaining gaps in the package.
2. The packager uses an explicitly supplied AAB, a matching verified release artifact, or the same app's existing Desktop Android folder. It checks the actual app identity and release evidence. A bundle outside the project's matching verification records goes through local signature validation using JDK tools and `bundletool` on PATH or `BUNDLETOOL_JAR` pointing to a complete JAR. Missing tools leave unverified bundles out of the package. If only a matching signed-build record is available, report which checks relied on that record. Confirm the upload certificate registered in Play Console for those bundles. Select `--aab` when distinct eligible builds remain. The packager uses local inputs and does not run signing, upload or submission workflows.
3. Use Word notes from an explicit user path, `artifacts/release-kit/review-notes-en.docx`, or the matching existing Desktop folder if the document actually identifies the app. The same project path accepts `review-notes-en.txt` or `review-notes-en.md`. Use these names only for copy-ready reviewer text. For a missing note in a Codex run, inspect the app's actual flows and write an English note with an actionable test path, login or demo requirements, and relevant online services. Pass the note with `--review-notes`. Treat internal QA drafts as evidence and leave out credentials, internal paths, and prior review claims.
4. Apply the documents skill when creating or editing a Word note. Render and visually check the final `回复.docx`. Check the contact and links in the Chinese guide against the project manifest. Availability of a URL or a live review flow needs independent evidence.
5. Review `材料核对.md` and the delivered folders. Give the user the actual output path and any missing or unverified items. Keep existing review folders intact. The packaging script does not collect videos. Handle a first-review recording separately as described below.

```text
<app-name>/
├── iOS/
│   ├── app-store-listing/
│   ├── app-store-previews/{final,source,qa}/
│   ├── 回复.docx
│   └── App审核信息填写说明.md
├── Android/
│   ├── <verified-build>.aab
│   └── google-play-listing/{final,source,qa}/
└── 材料核对.md
```

## First iOS review recording

For a first submission, recommend a separate demo. A person should record the
submitted build on a physical iPhone. After a fresh install, start recording
before tapping the app icon, then show the initial prompts, any sign-in steps,
and the normal flow and result of each main feature. Use safe test data. If
the source recording is missing, mark it as `待录制` in the handoff. Never
substitute a simulator capture, automated interaction, or generated footage.

When the user provides the recording and requests conversion, inspect the source
and export a new `iOS/<app>-<version>-<build>-demo.mp4` using H.264 (yuv420p).
Convert existing audio to AAC and leave silent video silent. Preserve orientation,
aspect ratio, timing and the complete sequence. Keep the original untouched.
Decode the whole output to check for errors and report the path, codec, dimensions,
duration and file size. Keep the video separate from the Word notes.
