# Flutter and Dart

Read when the change is in Dart code or a Flutter app.

## House rules

- Follow the state library already in the app. Do not add a second one.
- Immutable state with explicit loading, data, empty and error cases. A sealed class beats three booleans.
- Avoid `!`; use a pattern match or an early return. `late` only when initialization is certain.
- After an `await`, check `context.mounted` before using `context`.
- `const` constructors wherever possible; split big `build` methods into widgets, not helper functions.

## Traps

- Futures, streams or controllers created inside `build`. Create them in state, dispose of them there.
- `ListView(children: ...)` for long lists; use `.builder` with item keys.
- `setState` high in the tree for a small change.
- Ignored futures: await them or mark with `unawaited` and handle errors.
- Heavy JSON or image work on the UI isolate; move it with `Isolate.run`.
- Plain `SharedPreferences` for tokens; use secure storage.

## Structure

Feature folders with data, logic and UI. Repositories hide the API and return domain types. Router guards help navigation; the server still authorizes.

## Look and access

Colours and text styles from the theme, no fixed text heights, semantics labels, 48 dp targets, and a check at large text, small phone and tablet widths, light and dark.

## Build-fix order

`flutter pub get`, then analyzer errors, then generated files (`dart run build_runner build`), then platform folders (Gradle, CocoaPods). `flutter clean` is late, not first.

## Checks

`dart format --set-exit-if-changed .`, `flutter analyze`, `flutter test`; golden tests on one fixed platform; an integration test for the main flow.
