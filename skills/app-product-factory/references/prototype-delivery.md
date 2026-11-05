# Interactive prototype delivery

Use for a requested interactive preview or an explicitly requested prototype stage within a larger implementation. A prototype helps the user evaluate a product's direction and interaction flow. Select fidelity from the current request and existing decisions; do not require every product to pass through a Web prototype before implementation.

## Start from the selected plan

Reuse the product brief or existing plan. Record the instruction or plan/version that establishes the baseline, intended users and outcome, first-version scope, deferred items, open decisions, preview surfaces, and observable acceptance criteria. An instruction to build that plan authorizes making it; do not add an entry signoff round. When the current stage is planning, show the plan and await its binary continuation/revision choice using [continuous-interaction.md](continuous-interaction.md).

Choose the simplest appropriate preview form: the existing app, a small Web implementation, Flutter, or another user-selected environment. Keep prior source and unrelated concepts intact. A prototype does not mandate a new backend, database, native project, platform expansion, or public deployment.

## Declare capability fidelity

For every core capability, state its implementation mode and verification separately:

| Implementation mode | Meaning |
| --- | --- |
| `real` | Performs the stated local or remote operation and produces its actual result |
| `demo` | Simulates a result or uses fixed/sample data to exercise the interaction |
| `not_connected` | The intended operation is not implemented or wired up |

Verification is `passed`, `failed`, or `untested`, with the action path, result, evidence, and limitations. An exercised demo can pass its interaction check while real-service success remains untested. Avoid a single “done” status that obscures this distinction.

Use real local operations when they are needed to evaluate the agreed task, such as editing records, parsing a supported file, or downloading an output. If an operation is simulated, label it at its action/result and in the handoff. Do not present fabricated success, downloads, persisted data, or server progress as real. Keep real credentials out of preview bundles and generated artifacts.

## Make one complete task usable

Connect the agreed primary pages from entry and input through processing/review to an output the user can inspect. Match the requested branches; for example, text entry and document import may reach the same review/export flow. Include relevant back, edit, cancel, empty, validation, and recoverable failure states rather than creating disconnected showcase screens.

Inspect the running UI at the intended preview sizes with representative content. Follow [ui-acceptance.md](ui-acceptance.md) for hierarchy, long content, keyboard/overlay behavior, and reachable controls. Native branding, first-run installation, and store evidence are required only when included in this deliverable.

Exercise the task path and inspect the result, not just the final screen. When actual files are produced, open/parse the output or inspect the archive contents as applicable. Record which state and build each screenshot depicts. A successful build alone does not establish usable interaction or valid output.

## Show results and iterate on feedback

Provide an accessible local preview, start instructions, or an authorized hosted preview, plus `docs/product/PROTOTYPE_REVIEW.md` or its existing equivalent. Report separately:

- visual direction and screens inspected;
- working interaction paths and actual outputs checked;
- real-service behavior, simulated/disconnected capabilities, and untested surfaces.

Turn user feedback into a concrete problem or new requirement, intended change, and acceptance check. Complete one coherent revision, inspect the affected path, and show its result. Keep previously selected decisions unless the user changes them; classify new scope explicitly instead of silently folding it into a visual fix.

At the agreed fidelity, checkpoint the selected decisions, preview/source location, capability gaps, feedback still open, and evidence. Offer **confirm this prototype and enter the named implementation task** or **revise the prototype**; stay in the same chat awaiting the reply. An affirmative starts that implementation directly. Other feedback produces a revised prototype and a new confirmation for its revision. If this is the agreed final product, offer final acceptance/revision instead.

Real-service work should use representative input through actual processing and output, including applicable failures/recovery; new platform work needs its own runtime evidence. Neither visual approval nor prototype interaction success proves these later layers.
