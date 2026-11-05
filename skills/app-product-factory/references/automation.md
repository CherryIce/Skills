# Repeatable automation runbook

These steps were distilled from a successful Flutter MVP run. They automate stable mechanical work while leaving product judgment, source interpretation, functional findings, and current store policy to the responsible reviewers.

Resolve the skill directory from the loaded `SKILL.md`; do not assume the caller's current directory is the skill directory.

## 1. Create and complete intake

Create an editable config outside the product source first:

```bash
python3 scripts/bootstrap_factory_run.py --init-config /absolute/work/path/factory-intake.json
```

Edit that JSON with confirmed requirements and explicitly labeled assumptions. Then render documents into an existing project directory:

```bash
python3 scripts/bootstrap_factory_run.py \
  --project /absolute/path/to/flutter-project \
  --config /absolute/work/path/factory-intake.json
```

The renderer reads `scope` and creates that stage's product/release scaffolds with `not_evaluated` verdicts plus a `not_started` workflow checkpoint. It preserves existing files by default. Use `--dry-run` to preview. Use `--force` only when replacing generated reports is intentional; it still preserves existing `docs/factory/WORKFLOW_STATE.json`. Inspect the diff afterward and never reset pending user decisions as part of document generation.

After each stage artifact, follow [continuous-interaction.md](continuous-interaction.md): checkpoint the version and named next task, offer confirmation/ revision as two choices, and keep the current chat awaiting input. A positive reply immediately loads the next stage; other feedback revises the current stage. Keep the final delivery target and authorization boundaries intact; `mvp` and `audit` enter release preflight only when that is the accepted next task.

For `prototype`, the renderer adds `docs/product/PROTOTYPE_REVIEW.md` and no release reports. Optional intake fields capture the requested deliverable, selected baseline, first-version/deferred scope, open decisions, fidelity, and simulated capabilities; older intake files still render with unprovided values. Complete these records from actual decisions rather than treating the template as approval.

### Prototype branch

After the plan handoff and originality check, use [prototype-delivery.md](prototype-delivery.md). Choose a suitable preview stack, implement and inspect the complete agreed interaction path, fill the prototype capability/feedback record, and checkpoint the pending continuation/revision choice. Run Flutter tooling only if this prototype actually uses Flutter. Skip the native MVP scaffold, release checks, and Store Reviewer unless they belong to the requested deliverable. Real-service integration and platform expansion need to be described in an accepted transition before proceeding.

## 2. Research and originality gate

Researcher completes `MARKET_EVIDENCE.md`. Product Planner completes `PRODUCT_BRIEF.md` and `DIFFERENTIATION.md`. Do not create app code until the originality verdict is `passed` with no hard failure.

If the working directory contains concepts rather than a Flutter app, preserve them as inputs and create the product in a separate, clearly named directory. Do not present concept screens as implemented runtime evidence.

## 3. Scaffold and implement the smallest loop

For a greenfield app, use Flutter's own scaffold with explicit platforms, organization placeholder, and project name derived from intake. Record that a placeholder organization or Bundle ID is a release blocker. Add only dependencies required by the approved core loop.

Implement domain model and repository boundaries before UI breadth. For a newly generated MVP, in the first implementation slice replace Flutter's default icon with original platform icon assets, configure native iOS/Android launch presentation, and add the localized first-run onboarding state machine with skip, completion, relaunch, and replay behavior. Preserve the source asset or reproducible icon input. For an existing product, reuse these capabilities and change them only when required by the task; do not turn a focused feature request into a branding redesign. If iOS is generated, inspect app and dependency encryption use and add Boolean `ITSAppUsesNonExemptEncryption = false` to the effective iOS Info.plist only when no non-exempt encryption is present; otherwise record the release blocker instead of making a false declaration. Exercise cancellation, invalid input, partial state, save failures, recovery, destructive actions, re-evaluation after changes, and bounded resource usage. Run focused tests during each slice.

Before treating a screen as finished, review a rendered state against the PRD's information hierarchy and the cases in `ui-acceptance.md`. Include realistic and stress content, not only the empty/default state. Verify the installed icon, native cold launch, first-run onboarding, returning-user launch, replay path, clean-state system language/appearance behavior, English fallback, explicit-override persistence, scroll-end safe inset, and default iOS-style dialogs where applicable. For new sheets or dialogs, add a widget regression that opens, dismisses during normal interaction, waits for the transition, and reopens without an exception or data change.

## 4. Functional review and revision

Freeze a coherent first implementation and send it to an independent Functional Reviewer. Keep findings open until an acceptance test passes. A previous successful run benefited most from checking:

- stable identities across re-evaluation;
- no silent normalization of user input;
- save-before-commit and failure-safe busy/error state;
- quality/status scores that cannot be gamed by “keep” actions;
- bounded issue/card generation for sparse large inputs;
- historical fixed/ignored items reopening when source values change;
- temporary export cleanup on success, failure, and next launch.

These are examples of state-machine and data-safety questions, not universal requirements for every app. Translate them to the current product's invariants.

## 5. Freeze code and run quality gates

After Functional Reviewer has no open P0/P1, run the safe baseline:

```bash
python3 scripts/flutter_quality_gate.py --project /absolute/path/to/flutter-project
```

For a locally requested Android debug build and macOS unsigned iOS archive:

```bash
python3 scripts/flutter_quality_gate.py \
  --project /absolute/path/to/flutter-project \
  --all-local
```

For a flavored project or non-default entry point, supply the values found during project inspection:

```bash
python3 scripts/flutter_quality_gate.py \
  --project /absolute/path/to/flutter-project \
  --all-local \
  --flavor production \
  --target lib/main_production.dart
```

The script runs a non-mutating format check, `flutter analyze --no-pub`, `flutter test --no-pub`, and requested builds. It records timestamped JSON, Markdown, and full logs under `docs/release/evidence/automation/`. It never runs dependency upgrades, production signing, upload, or submission. An explicitly requested Android debug build may create or use the conventional local debug keystore; report that local side effect and never treat it as release-signing evidence.

If a step fails, fix only the relevant scope and run a new timestamped gate. Do not rewrite prior evidence.

## 6. Runtime evidence

Launch the frozen build on the smallest relevant simulator/device matrix. At minimum, inspect the installed App Icon, cold launch before Flutter, clean-install onboarding, skip/completion followed by relaunch, onboarding replay, phone and tablet layouts when both are supported, primary language variants, dark mode, large text, empty/data/error states, and the full core loop. Inspect dense/long content, keyboard and overlay dismissal, scroll reachability, and bottom safe areas where present. For platform integrations, add physical-device evidence when simulator behavior is insufficient.

Capture screenshots only after the intended state is visible and the last relevant UI change is built. Record device ID, OS, build mode, app version, action path, result, timestamp, and limitations. A simulator capture is runtime evidence, not automatically valid App Store marketing material. If another task uses the device, isolate the destination or mark runtime evidence unavailable rather than risking a misleading termination.

For `mvp` or `audit`, update the evidence register and gap backlog, then offer the named next stage or final delivery acceptance according to the delivery target; keep the chat pending. Continue to release preflight only when `release_candidate` is the accepted next stage.

## 7. Mechanical release preflight (`release_candidate` only)

Run after the final local archive and screenshots exist:

```bash
python3 scripts/flutter_release_preflight.py \
  --project /absolute/path/to/flutter-project \
  --expected-bundle-id com.yourcompany.yourproduct \
  --privacy-url https://your-domain.example/privacy \
  --support-url https://your-domain.example/support \
  --screenshot /absolute/path/to/screenshot.png \
  --artifact /absolute/path/to/other-file
```

Replace every placeholder argument before running. The preflight checks local source traceability, selected source and Archive identity/version alignment, source and Archive export-compliance declarations, prototype wording, 1024px icon/alpha, signature/provisioning presence, privacy manifests, embedded frameworks, screenshot PNG properties, explicit artifact presence, and artifact SHA-256 values. A `false` declaration proves only the configured value, not that the legal classification is correct. The script does not infer that a provisioning profile is App Store distribution. Missing signature evidence or URLs correctly keeps it blocked. A syntactically valid URL is still unverified until Store Reviewer opens it.

## 8. Store review and final reports

Store Reviewer reads the latest mechanical reports, final code/release evidence, and current official Apple sources. Complete `APP_STORE_PREFLIGHT.md`, `EVIDENCE_REGISTER.md`, `GAP_BACKLOG.md`, privacy-policy draft, and review-notes draft without overstating evidence.

Record the verdict as `candidate`, `high_risk`, or `blocked`, then preserve the same-chat decision loop. Upload, signing-account changes, App Store Connect changes, pricing, agreements, and review submission require concrete authorization; describe any such next action and target in its confirmation instead of adding a redundant approval afterward.

## 9. Retrospective and optional cross-run comparison

At intermediate stages, update `docs/factory/WORKFLOW_STATE.json` and the current artifacts rather than closing the run. Prepare `docs/factory/RETROSPECTIVE.json` with actual outcomes, limits, and evidence-backed lessons for final delivery or a genuinely blocked attempt; see [learning-loop.md](learning-loop.md). Final acceptance closes the product workflow. If the intake explicitly lists prior `learning_records`, compare only those paths with the current completed retrospective:

```bash
python3 scripts/summarize_factory_lessons.py \
  /absolute/path/to/prior/docs/factory/RETROSPECTIVE.json \
  /absolute/path/to/current/docs/factory/RETROSPECTIVE.json
```

The summary flags patterns for human review, not automatic Skill edits. Do not copy private project reports to the public Skill repository, and do not update, push, tag, or publish the Skill as a side effect of an app run.
