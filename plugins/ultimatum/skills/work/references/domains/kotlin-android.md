# Kotlin, Android and Compose

Read when the change is in Kotlin, an Android app, Compose or Compose Multiplatform, Ktor, or Exposed.

## House rules

- `val` over `var`, sealed types for states and results, exhaustive `when` without `else`.
- No `!!`; use `requireNotNull` with a message at boundaries. Platform types from Java are nullable until checked.
- Scope functions stay one level deep.

## Coroutines and Flow

- Every coroutine has an owner scope. No `GlobalScope`; inject dispatchers so tests control them.
- Rethrow `CancellationException`; a broad `catch` or `runCatching` around suspend code swallows it.
- `coroutineScope` when one failure cancels all, `supervisorScope` when siblings should survive.
- Expose read-only `StateFlow`; update with `update {}`. `stateIn(WhileSubscribed(5_000))` for screen state. Model one-off effects deliberately: a `SharedFlow` with no collector drops them.
- Collect in the UI with `collectAsStateWithLifecycle`.

## Android and Compose

- UI, domain and data layers point inward; domain has no Android imports. Small apps do not need a use case per call.
- State down, events up. Pass values and lambdas, not the ViewModel, into leaf composables.
- Side effects go in `LaunchedEffect` or `DisposableEffect` with correct keys, never in composition. Lazy lists have stable keys.
- Never hold an Activity or View in a ViewModel. Survive rotation and process death (`SavedStateHandle`).
- Exported components, deep links and WebView settings are attack surface. Secrets go in the Keystore, not `BuildConfig`.
- Multiplatform: shared logic in `commonMain`; keep `expect`/`actual` small, or inject an interface.

## Server side

- Ktor: thin routes, `StatusPages` for errors, validated bodies, `testApplication` for tests. JWT checks cover issuer, audience and expiry.
- Exposed: every query in a transaction (the suspending form in coroutines), DSL for reports, DAO for simple records, a pool in front, and a migration tool rather than `SchemaUtils` in production.

## Build-fix order

First compiler error, then plugin and Kotlin/Compose version match in the version catalog, then dependency conflicts (`./gradlew dependencies`), then cache. Do not start with a cache wipe.

## Checks

`./gradlew test lint` plus the repo's detekt or ktlint. Use `runTest`, Turbine for flows, and Compose UI tests by semantics.
