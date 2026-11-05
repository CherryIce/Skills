# Workflow and phase gates

Use only the phases needed by the product and current stage. Keep one continuous chat using [continuous-interaction.md](continuous-interaction.md); stage completion enters confirmation, not a terminal response. Do not silently widen discovery into implementation or implementation into submission.

Reuse sufficient existing work: `product_design` produces the plan, `prototype` adds an interactive preview, `mvp` implements the real product loop, and `release_candidate` adds store evidence when that is part of the delivery target. Choose the next useful stage from the product's gaps. After each stage artifact, offer exactly two choices: confirm the current version and enter the named next task, or revise this stage. Confirmation starts that next task directly. Internal checks within a stage do not each need their own prompt.

## Phase 0: Intake and authority

Establish:

- target users, problem, usage frequency, and launch regions;
- platform scope and Flutter baseline;
- monetization, login, backend, user-generated content, permissions, and sensitive data;
- supplied competitor references and rights to supplied assets;
- final delivery target, current stage deliverable, selected prior plan or preview, and forbidden external actions;
- for a prototype, intended fidelity, preview surfaces, and which capabilities may be simulated or remain disconnected.

Classify regulated or high-risk domains early. Financial services, health, children, gambling, crypto, government identity, and safety-critical products require current official policy research and explicit unresolved-risk reporting.

Gate: the proposed product and requested work are legal to assist with, scoped, and do not depend on impersonation, copied assets, or review evasion.

## Phase 1: Workspace and evidence baseline

For an existing repository, inspect the Git root, branch, dirty state, stack/toolchain, lockfiles, targets, tests, current screens, and data flows. For Flutter implementation also inspect Flutter/FVM version, `pubspec.yaml`, platform folders, build flavors, and release configuration. Preserve unrelated changes.

For a greenfield product, record the chosen app identifier placeholders, supported platforms, minimum OS assumptions, persistence approach, navigation, and state-management rationale before scaffolding.

Gate: current capabilities and constraints are documented, and no existing feature will be unknowingly duplicated.

## Phase 2: Category research

Use current, public, permitted sources. Record direct URLs, access dates, exact observations, and inference separately. Analyze multiple products rather than reverse-engineering one product.

Capture:

- audience and primary job;
- core workflow and notable native capabilities;
- business model and account requirements;
- repeated complaints, missing states, trust problems, and accessibility/localization gaps;
- category conventions that are functional rather than brand-specific.

Do not scrape Apple services or copy store assets when their terms or Apple policy prohibit it. Prefer official product pages, public support material, licensed datasets, supplied screenshots, and permitted web research.

Gate: evidence supports a real user problem and exposes at least one plausible opportunity.

## Phase 3: Product thesis and originality

Define one sentence each for the target user, costly problem, product promise, core loop, and durable output. Apply the originality rubric before creating code.

Gate: `passed`, `needs_revision`, or `blocked`. Code may start only after `passed`.

## Phase 4: Product and interaction design

Start with a decision-ready plan: target user and outcome, complete core loop, features grouped into first version/enhancements/later, primary pages and interactions, technical options with dependencies, and observable acceptance criteria. Separate product requirements from implementation suggestions; an early architecture proposal is not a committed backend or platform decision.

Expand only the parts needed by the current deliverable. The PRD describes:

- happy path and failure/recovery paths;
- navigation and screen/state inventory;
- domain model and persistence boundaries;
- permission timing, privacy, account, payment, and deletion behavior;
- accessibility, Dynamic Type, dark mode, localization, empty/loading/error/offline states;
- initial system-following locale/appearance, English fallback, and persistence only after explicit user overrides;
- iOS-style dialog/action-sheet defaults and any justified product-specific exception;
- an original App Icon direction and rights/source record, including platform masks and small-size legibility;
- a native launch screen that is visually continuous with the first app screen and contains no fake progress, advertising, dynamic/localized copy, or artificial delay;
- a short localized onboarding flow after launch, with skip/complete behavior, persisted first-run state, an in-app replay path, and migration behavior for existing users when retrofitting a released product;
- for an iOS target, the app and linked-library encryption inventory, the resulting export-compliance determination, and `ITSAppUsesNonExemptEncryption = false` only when no non-exempt encryption is present;
- analytics only if necessary and disclosed;
- acceptance criteria traceable to the core loop.

Create an original visual direction. Do not reproduce a competitor screenshot or layout pixel-for-pixel.

Before coding, specify the task-first information hierarchy and how long labels, real data volume, empty states, bottom controls, keyboard, and modal content remain readable and reachable. For scrollable pages, design a dynamic trailing content inset that keeps the final content above the system gesture region without partitioning the viewport with fixed blank space. Use [ui-acceptance.md](ui-acceptance.md) to turn the design into observable acceptance cases; a color palette or theme file alone is not a layout design.

Gate: each core claim maps to an interaction, state, data owner, and acceptance criterion; the UI cases cover content density and reachability on the supported form factors, and the icon/launch/onboarding acceptance cases are defined before implementation.

### Plan handoff and production baseline

Produce the requested plan and present its binary confirmation in the same chat. The affirmative option names the next task, such as making the first-version prototype; the other option revises the current plan. Await the reply without starting unconfirmed work or ending the workflow. When making is confirmed, record the selected plan/version or user instruction, deliverable and platforms, first-version scope, deferred items, open decisions, and acceptance criteria. Keep this in the product brief and workflow checkpoint rather than creating an extra approval form.

An explicit instruction to make the selected plan is sufficient to start that stage. Do not repeat an entry approval already supplied by the preceding confirmation. Preserve decisions already made. Treat non-confirming replies as current-stage feedback, revise the artifact, and present the updated version's confirmation; a reply that adds changes cannot also approve advancing past those changes.

For prototype work, record intended fidelity and real/demo/not-connected boundaries. Native icon, launch, onboarding, archive, and store checks apply when those deliverables are in scope; do not make them prerequisites for an interaction-only preview.

### Interactive prototype when requested

Follow [prototype-delivery.md](prototype-delivery.md). Connect the primary pages into at least one complete task from input through the agreed output, including relevant edit, back, cancel, and failure states. Provide a working preview and a capability/verification record. Judge it against the selected fidelity; a prototype can include real local actions and simulated services.

Gate: the requested interactions have rendered evidence, the user can access the preview, and each core capability's fidelity and verification result are explicit. Checkpoint the current version and await its binary confirmation; name the actual next implementation task in the affirmative option. Inaccessible runtime evidence remains untested, and confirming the transition does not establish real business acceptance.

## Phase 5: Flutter MVP

Carry forward the selected plan, prototype decisions, and unresolved gaps. Confirm the intended targets from existing instructions before adding a platform or choosing a new backend. Implement vertical slices, starting with the smallest end-to-end loop. Keep generated/demo content clearly separated from release content. After each slice, run the narrowest useful validation before broadening.

When replacing a simulated capability with a real service, verify its constraints and run representative input through processing, recovery where applicable, and the actual saved/exported result. Distinguish adapter tests, live-service success, and complete product-path evidence. Report unavailable credentials, quotas, or environment limits at their actual layer; preserve completed local work and continue independent tasks.

For each new navigation or overlay pattern, exercise the user action sequence through completion, cancel, dismiss, and re-entry. Run automated tests for meaningful transitions and inspect the actual rendered result; analyzer/build success cannot close layout or lifecycle findings.

Gate: the core loop builds, launches, persists or transmits data as designed, has meaningful automated coverage, and has a recorded UI/runtime inspection for its primary screens. The generated app also has non-default platform App Icon assets, native launch configuration, and a working first-run onboarding path whose skip/complete state survives relaunch. If a required platform, device, or state cannot be inspected, mark that evidence layer untested rather than passing it.

## Phase 6: Independent reviews

Use Functional Reviewer for the implemented deliverable, judging a prototype against its declared fidelity. Add Store Reviewer only for `release_candidate` or an explicitly requested store assessment, after functional review. Reviewers report findings with severity, evidence, affected flows/files, and an acceptance test for the fix. They do not edit.

Gate: no unresolved blocker or high-severity finding, including clipped/unreachable core actions or repeatable interaction exceptions. Medium findings must be accepted explicitly or placed in the revision plan.

## Phase 7: Gap iteration

Convert reviewer findings and user feedback into a ranked backlog. Distinguish a defect against agreed acceptance from a new requirement. For each revision, capture the affected path, intended visible behavior, smallest change, and acceptance check. Avoid feature-count inflation. Implement one coherent slice, repeat the affected checks, and show the resulting preview or output with remaining limits. Keep the selected baseline current when new requirements are authorized.

Gate: the revision has observable acceptance criteria and does not introduce a new policy, privacy, payment, or platform dependency without review.

## Phase 8: Release-candidate evidence

Verify production identifiers and original App Icon assets, native launch configuration, onboarding behavior, the iOS export-compliance determination and final Archive declaration, signing assumptions, privacy manifests and declarations, public privacy/support URLs, metadata, screenshots, reviewer access, backend availability, on-device behavior, archive contents, and any IAP products.

Gate: “release candidate” only. Uploading, submitting, pricing, agreements, certificates, and production mutations require explicit user confirmation.

## Phase 9: Final delivery and retrospective

At intermediate stages, save outcomes and decisions in the workflow checkpoint and relevant artifacts, then continue the confirmation loop. Once the final delivery target and applicable checks are satisfied, prepare the final product, entry points, evidence, limitations, and retrospective. Offer **accept final delivery** or **revise the product** and keep awaiting input. Only acceptance changes workflow status to `completed` and permits the final response. Explicit pause/cancel instructions remain available at every point.

When project writes are in scope, complete `docs/factory/RETROSPECTIVE.json` using [learning-loop.md](learning-loop.md); otherwise keep the same concise facts in the chat. A genuinely blocked attempt may have a completed retrospective while workflow/product status remains blocked; saving a retrospective does not itself close a pending stage.

Gate: lessons refer to reproducible observations and evidence, not unsupported guesses. Any proposed Skill change remains a candidate until separately reviewed and tested; never edit or publish the Skill as a side effect of building an app.
