# Functional review

The Functional Reviewer remains read-only and reviews the approved PRD, implementation, tests, and runtime evidence.

Apply the checklist to the agreed deliverable. For a prototype, review the paths and declared fidelity in [prototype-delivery.md](prototype-delivery.md), separating real/demo/not-connected capabilities from their verification results. Do not require unrequested native branding, installation, remote services, or store evidence to pass an interaction-only preview. Missing an agreed interaction or misrepresenting a demo is still a finding.

## Findings format

Lead with findings ordered by severity:

- `P0 blocker`: data loss, security/privacy breach, crash on core path, or unusable product.
- `P1 high`: broken core workflow, misleading claim, inaccessible required action, or unrecoverable failure.
- `P2 medium`: important edge case, degraded platform behavior, weak localization, or material test gap.
- `P3 low`: polish or maintainability issue with limited user impact.

Each finding includes the affected requirement/flow, evidence, file or screen when available, user impact, and a concrete acceptance test. If no findings exist, say so and list untested evidence layers.

## Review checklist

- Every advertised core task can be started, completed, canceled, retried, and recovered.
- State persists correctly across relaunch, backgrounding, rotation, interruption, and migration where relevant.
- Generated platform targets contain an original non-default App Icon; the installed icon remains legible within platform masks and matches the reviewed product identity.
- Native launch appears before Flutter without fake loading or delay, remains visually continuous with the first frame, and does not act as a second onboarding or advertising screen.
- First-run onboarding is localized, accessible, truthful, concise, and skippable. Skip/completion survives relaunch, returning users reach the product directly, replay is available without resetting completion, and existing-user migration behaves as approved.
- Empty, loading, partial, stale, error, permission-denied, offline, and destructive-action states are understandable.
- Data import/export, backup/restore, deletion, and conflict behavior protect user work where the product promises them.
- Touch targets, contrast, semantics, keyboard/focus, screen readers, text scaling, reduced motion, and orientation are appropriate.
- Core information and actions are visibly readable and reachable with representative data, long user content, small screens, supported languages, large text, keyboard, sheets, and bottom safe areas. Check rendered screens, not only widget structure or theme tokens.
- New modal/route flows survive tap-outside or back dismissal, closing animation, reopening, and state transitions without framework exceptions, disposed resources, or unintended writes.
- Supported languages fit real layouts and do not fall back to internal keys or misleading translations.
- With no saved override, language and appearance follow the current system; unsupported locales fall back to English. Only explicit choices persist, and returning to “follow system” removes the override.
- Scrollable pages use a dynamic trailing inset so the last content/action clears the current bottom system gesture region without a permanent blank partition or double-counted bottom padding.
- Default alert, confirmation, destructive-choice, and action-sheet surfaces use the specified iOS-style hierarchy and retain correct localization, semantics, dismissal, focus, and reopen behavior.
- Permissions are requested just in time, have complete purpose strings, and have usable denial alternatives when possible.
- For iOS, the export-compliance declaration matches the app and linked-library encryption inventory; `ITSAppUsesNonExemptEncryption` is Boolean `false` only when no non-exempt encryption is present, and the effective Archive value is inspected before release.
- Account creation, authentication, logout, deletion, and credential revocation are internally consistent when present.
- Purchases, subscriptions, restore, entitlement loss, cancellation, and offline receipt states are correct when present.
- User-generated content includes the necessary moderation, reporting, blocking, and age controls when present.
- Tests assert meaningful outcomes instead of mirroring implementation details.
- Screenshots and metadata claims are reproducible in the reviewed build.
- A runtime termination is classified from first exception and device/process evidence; do not attribute a shared simulator shutdown or stale generated build path to app logic without proof.

Verdict is `passed`, `needs_revision`, or `blocked`. Passing requires no open P0/P1; it does not establish store approval.
