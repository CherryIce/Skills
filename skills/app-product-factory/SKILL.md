---
name: app-product-factory
description: "Start when the user explicitly invokes $app-product-factory; then continue the same product workflow across replies through planning, interactive prototypes, feedback, and Flutter delivery, using binary stage confirmations. Do not start implicitly for unrelated app work."
---

# App Product Factory

Build an independent product, not a reskinned or duplicate app. Treat competitor products as research evidence for user needs, category conventions, and unmet jobs; never copy their protected assets, branding, text, screenshots, or distinctive implementation.

## Invocation boundary

- An explicit `$app-product-factory` invocation starts the product workflow in the current chat. Keep it active across subsequent confirmations and revisions until final delivery is accepted or the user explicitly pauses or cancels; no repeated invocation is required.
- Retain the product context, selected decisions, current artifact revision, and pending transition across replies. Checkpoint them using [references/continuous-interaction.md](references/continuous-interaction.md) before waiting and after each transition.
- An invocation authorizes analysis and the requested local implementation work. It does not authorize purchases, account changes, certificate creation, production deployment, App Store Connect uploads, or review submission.
- Consequential external actions need authorization for the concrete action and target. A stage confirmation can supply that authorization when its prompt explicitly describes those effects; reuse existing applicable authorization without adding a duplicate approval step.

## Continuous interaction contract

- After every stage artifact or revised version, show the artifact and issue one binary confirmation: **confirm this version and enter the named next stage** or **revise the current stage**. Keep the current chat waiting; do not send a terminal final response at an intermediate stage.
- An unqualified affirmative for the current pending version loads the named next-stage task and references immediately. Any other reply is current-stage revision feedback; update the artifact in place, invalidate the old confirmation, and ask the binary confirmation for the new version. Explicit pause/cancel instructions take precedence.
- Use a supported non-terminal input tool and wait for the user's actual reply. A preselected option, silence, timeout, or generated document is never confirmation. Do not ask the user to restate the task, repeat the skill name, start another chat, or manually trigger the next phase.
- Final delivery has the same binary choice: **accept final delivery** or **revise the product**. End the product workflow only after acceptance. Preserve pending state if the host interrupts execution; resume it in the same chat.

## Defaults

- Use Flutter and Dart for MVP implementation unless the user explicitly chooses another stack. For an interactive prototype, choose the simplest form that can demonstrate the requested interactions on the intended surfaces; neither a Web prototype nor a Flutter rewrite is mandatory.
- Keep platform-specific Swift, Objective-C, Kotlin, or Java code limited to integrations Flutter cannot correctly provide on its own.
- When the request is about Apple review, build a portable Flutter product but evaluate the iOS target and App Store evidence separately.
- Prefer a small complete user workflow over a large collection of disconnected features.
- Every generated `mvp` or `release_candidate` app must include an original product-specific App Icon, a platform-native launch screen, and a localized first-run onboarding flow. Do not ship Flutter's default icon. Keep launch presentation immediate and visually continuous with the first Flutter frame; keep onboarding separate, skippable, persist completion or skip, and provide an in-app replay path.
- When the generated app includes iOS, inspect app and linked-library encryption use. If it uses no encryption or only encryption exempt from export-compliance documentation, declare the Boolean `ITSAppUsesNonExemptEncryption = false` in the effective iOS Info.plist. Never write `false` when non-exempt encryption may be present; keep export compliance blocked for a separate determination instead.
- For generated products, let language and light/dark appearance follow the system until the user explicitly selects an override. Match supported system locales and fall back to English when none match; persist only explicit overrides, and clear them when the user returns to “follow system.”
- Use iOS-style alert, confirmation, and action-sheet presentation by default unless the approved product design explicitly requires another convention.
- Preserve unrelated work and existing project conventions. Inspect the Git root, branch, dirty state, relevant toolchain and lockfiles, targets, and existing product capabilities before editing; inspect Flutter/FVM when the project uses it.

## Choose the run scope

Choose the current stage and agreed final delivery target from the request. These scopes select stage work and generated artifacts, not conversation-ending conditions:

- `discovery`: research, opportunity assessment, and differentiation only.
- `product_design`: product brief, prioritized first-version scope, flows, visual direction, technical options, and acceptance criteria, with research proportional to unresolved product questions; then await confirmation to continue or revise.
- `prototype`: implement a runnable, interactive core flow from the selected plan, with explicit real/demo/not-connected capabilities and a usable preview; then await confirmation to continue or revise.
- `mvp`: design and implement the smallest complete Flutter product loop.
- `audit`: independently review an existing product and produce gaps without editing unless fixes were requested.
- `release_candidate`: run the full evidence-based store preflight; do not upload or submit.

Ask a question only when the missing answer would materially change the product, regulated category, data handling, monetization, or external action. Otherwise state a reversible assumption and proceed.

Reuse existing plans and decisions. An instruction such as “build the prototype from the first-version plan” establishes the production baseline and authorizes starting that work without another entry approval. Each stage's output then enters the confirmation loop. Advance only to the task described in the accepted prompt, retaining the agreed product boundary; do not infer new platforms, services, purchases, publishing, or store submission from a generic affirmation. Skip stages that are already satisfied or irrelevant instead of making the user repeat them.

## Required workflow

Read [references/workflow.md](references/workflow.md) for phase gates and iteration rules. Use these routed references when their phase is in scope:

- Read [references/continuous-interaction.md](references/continuous-interaction.md) before starting or resuming the workflow; it defines the input routing, pending confirmation, context recovery, and final acceptance behavior.
- Before approving a concept or proposing extra features, read [references/differentiation.md](references/differentiation.md).
- Before creating or changing Flutter code, or claiming Flutter build/runtime validation, read [references/flutter-delivery.md](references/flutter-delivery.md).
- For `prototype`, read [references/prototype-delivery.md](references/prototype-delivery.md) before making or reviewing the preview, including its plan handoff and fidelity boundary.
- For `product_design`, `prototype`, `mvp`, `release_candidate`, or a UI-focused `audit`, read [references/ui-acceptance.md](references/ui-acceptance.md) before approving layouts or visual quality.
- Before functional review, release-candidate work, or claiming feature completeness, read [references/functional-review.md](references/functional-review.md).
- Before any App Store assessment, read [references/app-store-preflight.md](references/app-store-preflight.md) and verify current official Apple requirements live.
- When producing persistent project documents, read [references/artifacts.md](references/artifacts.md) and adapt its schemas to the repository.
- For `prototype`, `mvp`, or `release_candidate` runs, read [references/automation.md](references/automation.md) and use its scope-appropriate scripts/templates for repeatable mechanical steps.
- Before final acceptance or recording a genuinely blocked attempt, read [references/learning-loop.md](references/learning-loop.md) for its evidence-based retrospective. Intermediate stage completion only checkpoints progress. Compare prior runs only when their record paths are explicitly supplied.

Never implement a concept that fails the originality gate. Return it for product revision with concrete alternative directions instead.

## Script and template boundary

- Use `scripts/bootstrap_factory_run.py` to initialize the selected scope's honest `not_evaluated` documents and `docs/factory/WORKFLOW_STATE.json` from `assets/templates/`; never treat generated scaffolds as evidence or confirmation. Existing workflow state survives document re-rendering, including `--force`.
- After a Flutter implementation/revision loop is frozen, use `scripts/flutter_quality_gate.py` for non-mutating format checks, analyzer, tests, and only the locally requested builds. For other prototype stacks, use their relevant checks and inspect the actual interaction path.
- A passing quality-gate script is not UI or runtime acceptance. Before calling an MVP complete, inspect the installed App Icon, cold launch, first-run onboarding, returning-user launch, and the app's core path on rendered targets, including content stress, overlays, and safe areas; record any untested platform/device/locale/state explicitly.
- Only for `release_candidate`, before Store Reviewer writes the final assessment, use `scripts/flutter_release_preflight.py` to record mechanical release blockers, hashes, archive contents, privacy manifests, identifiers, export-compliance declarations, icon, and screenshot properties.
- Do not use `--force` to replace existing project reports unless their replacement is intentional and reviewed.
- Script results inform reviewers but never decide originality, legal compliance, live URL content, device behavior, or store approval.
- A completed run may create a project-local `docs/factory/RETROSPECTIVE.json`. `scripts/summarize_factory_lessons.py` summarizes only explicitly supplied records; it never edits the skill, scans other projects, or publishes anything.

## Roles and independence

Keep the Coordinator responsible for scope, gates, evidence, and the final verdict. Use these logical roles:

1. Researcher: collects sources and category evidence; does not design or code.
2. Product Planner: defines audience, problem, core loop, differentiation, and acceptance criteria.
3. Designer: defines navigation, states, accessibility, localization, and original visual direction.
4. Executor: implements the selected prototype or Flutter MVP slices within the established baseline.
5. Functional Reviewer: reviews behavior and evidence without editing.
6. Store Reviewer: reviews policy, metadata, privacy, payments, and submission evidence without editing.

For complex invocations, use parallel subagents for independent read-heavy research and review when the environment permits skill-directed delegation. Avoid parallel writes to the same files. Wait for all required reviews, then have the Coordinator resolve conflicts and decide `passed`, `needs_revision`, or `blocked`.

## Evidence rules

Maintain an evidence register that separates:

- static source inspection;
- analyzer and unit/widget tests;
- simulator or emulator runtime;
- physical-device behavior;
- signed Release/Archive contents;
- upload acceptance and store processing;
- App Review decision.

Never use one layer as proof of another. A green local audit means “candidate for the next gate,” not “guaranteed approval.” Every product or store claim must be supported by current code, runtime evidence, an official source, or be labeled an assumption.

For a prototype, record implementation fidelity separately from verification: a real local export may be tested while translation is still simulated. Visual acceptance, interaction acceptance, and successful real-service processing are separate conclusions.

## Revision strategy

When a review fails, rank gaps by:

1. policy or safety risk;
2. broken core workflow;
3. user value;
4. meaningful differentiation;
5. accessibility, privacy, reliability, and evidence quality;
6. implementation cost.

Prefer deepening the product loop—capture, plan, act, verify, recover, and export—over decorative accounts, feeds, ads, subscriptions, or superficial AI features. Implement one coherent revision slice, re-run the narrowest relevant checks, and repeat the failed reviews.

Apply the same loop to user feedback: identify a defect versus a new requirement, define the change and observable acceptance, implement it, verify it, and show the result. Retain earlier decisions; update the baseline when scope changes rather than silently broadening the run.

## Final delivery

During intermediate stages, put relevant results in the stage artifact and use only the binary continuation/revision prompt as the handoff; keep awaiting input. At final-product review, offer acceptance/revision. After acceptance, report the relevant items below and close the workflow:

- requested deliverable, selected baseline, completed scope, and a plan/preview/artifact entry point;
- for prototypes, real/demo/not-connected capabilities, inspected paths, and feedback resolved or deferred;
- product thesis and target user;
- sources inspected and important uncertainties;
- differentiation verdict and why;
- artifacts and code changed;
- functional-review verdict;
- UI/interaction-acceptance verdict and the screens, states, and devices actually inspected;
- store-readiness verdict by guideline/risk;
- validation performed by evidence layer;
- remaining gaps and the next highest-value revision;
- retrospective location and any evidence-backed Skill improvement candidate (or `none`); do not present a candidate as an adopted rule;
- external actions that still require explicit user confirmation.
