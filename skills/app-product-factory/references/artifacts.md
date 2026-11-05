# Persistent artifacts

Reuse existing repository documentation conventions. When none exist, place product-factory documents under `docs/product/` and release evidence under `docs/release/`. Create only the files needed by the selected run scope.

## Product intake

Record target user, problem, context, frequency, launch region, business model, platforms, required permissions, data sensitivity, account/backend needs, supplied references, constraints, assumptions, final delivery target, and current stage deliverable.

Record `delivery_target`, `requested_deliverable` (current stage), `approved_baseline` (selected plan/version or the instruction authorizing making), `first_release_scope`, `deferred_scope`, and `open_decisions` when applicable. For prototypes, also record `prototype_fidelity` and `mocked_capabilities`; leave them unprovided or not applicable in other scopes. These fields are optional for older intake files and never establish user authorization by themselves.

## Continuous workflow checkpoint

Use `docs/factory/WORKFLOW_STATE.json` and [continuous-interaction.md](continuous-interaction.md) to retain the delivery target, stage, artifact revision/locations, prior decisions, open work, next task, pending binary confirmation, and transition history. Bootstrap creates only a `not_started` scaffold for every scope and preserves existing state even under `--force`. The Coordinator updates it atomically from actual user input before waiting and after feedback or transitions. Stage completion becomes `awaiting_confirmation`, not `completed`; final acceptance completes the workflow. If project writes are unavailable, retain the same compact state in the active chat.

## Market evidence

Use a source table with URL, publisher, access date, direct observation, inferred implication, and confidence. Follow it with a competitor matrix and repeated user-pain themes. Keep facts and inference distinct.

## Product brief and PRD

Include product thesis, non-goals, core loop, screen/state inventory, domain model, privacy/payment/account choices, functional requirements, acceptance criteria, originality decisions, and deferred risks.

Lead with a short proposal that the user can decide on: feature priorities, first-version boundary, interactions, technical options/dependencies, and acceptance. Once making is authorized, retain the selected baseline, explicit decisions and assumptions, current deliverable, and deferred work. Keep architecture suggestions distinct from settled requirements. Use the same brief for handoff instead of duplicating the plan in separate signoff documents.

## Prototype review and feedback

For `prototype`, use `docs/product/PROTOTYPE_REVIEW.md` or the repository's equivalent. Include preview/start instructions, the selected baseline and fidelity, complete task paths, and a capability table. For each capability, record implementation mode (`real`, `demo`, `not_connected`) separately from verification (`passed`, `failed`, `untested`), evidence, and limits. A real capability can remain untested; an exercised demo is still a demo.

Record visual, interaction, and real-service conclusions independently. Keep feedback beside the preview or in the existing backlog: source feedback, defect/new requirement, affected path, intended change, acceptance check, result/evidence, and unresolved work. Carry selected decisions and capability gaps into an authorized MVP rather than assuming prototype acceptance covers real services or new platforms. No store-preflight documents are needed for this scope.

## Differentiation report

Include hard-failure scan, scored dimensions with evidence, verdict, competitor-independent rationale, and at most three revision directions when weak.

## Evidence register

For every claim, record evidence type, command/device/build, date, result, limitations, and artifact location. Never label unperformed evidence as passing.

## Review reports

Functional and Store Reviewer reports contain findings first, severity, evidence, acceptance tests, untested layers, and verdict. Store findings also cite current official requirements.

## Gap backlog

Each item contains source finding, user value, policy/differentiation effect, scope, dependencies, acceptance criteria, validation layer, estimated cost, and priority. Select coherent slices, not isolated feature-count additions.

## Release-candidate report

Record branch and SHA, dirty state, Flutter/Xcode versions, flavor and entry point, checks run, simulator/device coverage, archive identifiers and contents, public URLs, metadata status, upload/TestFlight/App Review state, and unresolved external actions.

## Factory retrospective

For a writable run, retain stage observations in the current artifacts/checkpoint and prepare `docs/factory/RETROSPECTIVE.json` for final delivery or a genuinely blocked attempt. Keep the run outcome separate from product/release verdicts and pending user confirmation. Link each lesson to a direct observation, affected phase, root-cause confidence, and an observable regression check. Follow [learning-loop.md](learning-loop.md); this project-local record is not automatically shared across projects or promoted into Skill instructions.
