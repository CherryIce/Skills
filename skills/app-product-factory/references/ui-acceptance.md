# UI and interaction acceptance

Use for product design, interactive prototypes, Flutter MVP delivery, and UI-focused audits. The goal is a clear, original interface that keeps the product's core task usable under realistic content and device constraints. Do not copy a reference app's distinctive layout or style.

For prototypes, inspect the chosen preview surfaces and declared fidelity using [prototype-delivery.md](prototype-delivery.md). Apply native installation, icon, cold-launch, and onboarding checks only when those experiences are part of the requested deliverable. Keep visual direction, working interactions, and real-service success as separate acceptance conclusions.

## Design before implementation

For each primary screen, state the user's next decision, the one action that matters most, and the information needed to take it. Sketch or describe the screen hierarchy and navigation before building cards and colors. Decide what is always visible, what is progressively disclosed, and how the user reaches later steps without searching through unrelated content. Explain how the visual system—type scale, spacing, contrast, icon meaning, and surface treatment—supports that hierarchy; avoid repeated cards, oversized headers, and decorative density that push the core task out of reach.

Specify a content policy for filenames, translated labels, user-entered text, counts, lists, tables, and errors. Important values should wrap, expand, or open a detail view rather than disappear behind unexplained ellipses. Use representative data and at least one stressful but supported case; do not design only for a short English placeholder or an empty screen.

Unless the PRD explicitly overrides the factory defaults, design the initial experience with no stored language or appearance override: Chinese system locales resolve to the supported Chinese localization, other supported locales resolve to their matching localization, unsupported locales fall back to English, and appearance follows system light/dark changes. Only a user's explicit language or appearance selection is retained; choosing “follow system” clears the retained override. Default alert, confirmation, destructive-choice, and action-sheet surfaces to an iOS/Cupertino visual hierarchy.

## Brand and first-run acceptance

- App Icon: use an original, product-specific symbol and color treatment with documented source/rights. Reject Flutter's default icon, competitor-derived artwork, unreadable fine detail, or a design that fails common platform masks. Inspect the installed result on every generated platform, not only the source image.
- Native launch: verify the cold-launch presentation appears before Flutter, matches the first screen's background and current light/dark appearance where supported, and transitions without a blank flash, duplicate branding screen, fake progress, or intentional delay. Do not put localized or changing copy on the native launch screen.
- Onboarding: present it after launch only for the intended first-run cohort. Keep it concise, localized, accessible, truthful, and skippable; avoid asking for nonessential permissions before context exists. Verify skip and completion survive relaunch, later launches reach the product directly, and Settings/Help can replay onboarding without changing the completed state.
- Existing-user migration: when onboarding is added to a released app, exercise the approved migration with representative existing storage so current users are not unexpectedly trapped in a new first-run flow.

## Rendered-screen acceptance

Inspect the actual running UI, not just source, theme tokens, or a passing widget tree. Choose a small matrix from the supported product surfaces:

- a compact phone and the larger supported form factor, such as tablet when in scope;
- each primary launch language, light/dark appearance, and large text where supported;
- empty, typical, dense/long-content, error, and completed states of the core path;
- bottom navigation/actions, scroll end, keyboard visible, and modal or sheet states when present.
- cold launch, first onboarding page, skip/complete destination, returning-user launch, and replay entry.

For each relevant case, check that the primary task and next action are obvious, required content is readable, controls do not collide or clip, all actions remain reachable by scrolling or navigation, safe areas and keyboard do not cover controls, and the layout remains balanced without excessive blank or repeated chrome. Inspect the visible screen and the scrolled end; the first viewport alone cannot prove reachability. A screenshot supports visual review only for the state and build it depicts.

For a scrollable page, reject a solution that turns the bottom safe area into a permanent blank partition or shortens the whole viewport unnecessarily. The scrollable content should use the available viewport, with a dynamic trailing content inset derived from the current system safe area so the last item or action can scroll completely above the gesture indicator. Check that the design gap and the system inset are not blindly summed, that fixed bottom navigation/actions and keyboard insets are not counted twice, and that changes in orientation or system UI recompute the layout.

Verify preference behavior from a clean install or cleared state: launch under Chinese, English, one other supported locale when present, and an unsupported locale; toggle the OS appearance while still following system; make and relaunch with explicit language/light/dark choices; then return to “follow system” and confirm later OS changes apply. Inspect default dialogs in both languages and appearances for iOS-style hierarchy, localized actions, correct destructive emphasis, accessible focus, cancellation, and reopen behavior.

Record screen, device/size, locale, text scale, appearance, content state, action path, screenshot or observation, and finding. Fix the highest-impact issue, rebuild, and inspect the affected case again. Treat hidden or unreachable core actions, clipped essential data, and repeatable framework exceptions as blockers. Note untested surfaces honestly; do not label them passed from analyzer or screenshots of another state.

## Interaction reliability

For newly introduced sheets, dialogs, menus, navigation branches, and text inputs, test the real transition: open, interact, confirm or cancel, dismiss by barrier/back if supported, wait through the closing animation, and reopen. Verify no uncaught exception, stale state, lost focus, or unintended data change. Resource ownership must outlive the route/widget that consumes the resource. When a user reports a failure, reproduce their exact action sequence and preserve it as a focused regression test.
