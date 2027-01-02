# Swift and Apple platforms

Read when the change is in Swift, SwiftUI, Swift concurrency, on-device models, or Apple icons and glass effects. Store shipping: the `app-store` workflow.

## House rules

- Structs and enums first; a class only for identity or shared life. `let` before `var`.
- No force unwrap or `try!` outside tests. Typed errors at module edges.
- Small protocols at real seams (network, clock, storage), with a live default argument and a test double. No protocol for a type with one use.

## Concurrency

- Keep UI state on `@MainActor`; put shared mutable state in an actor.
- An actor can be re-entered at each `await`: re-check state after it.
- Prefer `async let` and task groups to loose `Task {}`. Store a loose task and cancel it; check `Task.isCancelled` in long loops.
- Swift 6.2 with the approachable settings keeps async functions on the caller's actor. Mark CPU-heavy work `@concurrent`, only after profiling. Check which language mode and flags the target uses before relying on this.
- A data-race error is a real design problem. `@unchecked Sendable` and `nonisolated(unsafe)` need a written reason.

## SwiftUI

- `@State` for values the view owns, `@Observable` models for shared state, `@Bindable` for editing them, `@Environment` for app-wide services.
- No work in `body`: no sorting, formatting or fetching. Use `.task(id:)`, which cancels itself.
- Stable `Identifiable` ids; lazy stacks for long lists; type-safe routes with `NavigationStack`.
- Support Dynamic Type, VoiceOver labels and dark mode in every preview set.

## Persistence

An actor-backed store loads once, writes atomically, and has one owner per file. Test with a temporary folder. Use the Keychain for secrets.

## On-device models (Foundation Models)

- Check availability and handle every unavailable reason with a non-AI path.
- Context is small and includes instructions, prompt and answer. Split long input. One request at a time per session.
- Ask for typed output with `@Generable` instead of parsing text; treat the result as untrusted input.

## Liquid Glass

Keep glass for controls and bars that float above content. Group neighbours in one `GlassEffectContainer`, apply the effect after layout modifiers, and test contrast with reduced transparency, dark and tinted modes. Gate by OS version.

## Icons

Draw at 1024 px, no text or transparency for the iOS app icon, and check it at the smallest size. Asset steps: the website skill's `identity` references.

## Build-fix order

Clean read of the first error, then package resolution, then target membership, then signing. Checks: `swift build`, `swift test`, or `xcodebuild test` with a named simulator, plus the repo's SwiftLint. Needs a Mac; say so if there is none.
