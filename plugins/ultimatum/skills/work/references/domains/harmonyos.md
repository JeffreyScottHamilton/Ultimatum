# HarmonyOS and ArkTS

Read when the project has `.ets` files, `module.json5` or `oh-package.json5`.

ArkTS looks like TypeScript but the compiler rejects many TypeScript habits. Check the project's API level in `build-profile.json5` and the official docs for that level first.

## Pick one state system

New code uses state management V2 (`@ComponentV2`, `@Local`, `@Param`, `@Event`, `@Monitor`, `@Computed`; `@ObservedV2` with `@Trace` for models). In an older V1 app, do not mix the two in one component; propose migration as its own task.

Navigate with `Navigation`, `NavPathStack` and `NavDestination`, not the old router module.

## Language limits that break builds

- No `any` or `unknown`, structural typing, mapped, conditional or intersection types, or `as const`. Declare classes and interfaces.
- No destructuring, `for...in`, `in`, `delete`, `obj["field"]`, `Symbol()`, `globalThis`, `var`, or `#private`.
- Arrow functions instead of function expressions; no nested functions or generators; no `call`, `apply`, `bind`.
- Object literals need a known class or interface type without methods.
- Spread only arrays. State return types explicitly.

## App rules

- Text, colours and sizes come from resources through `$r()`, in every language folder, with dark values.
- `LazyForEach` with stable keys and `@Reusable` rows for long lists.
- Declare each permission in `module.json5` with a reason and ask at the moment of use.
- Store secrets with the system key store, not preferences. Use HTTPS and validate responses.
- Give one-off tasks to `TaskPool`; keep `Worker` for long-lived ones.

## Checks

Build with the project's `hvigorw` task after each step, run its unit and UI tests, and check on a device or emulator. If the SDK is missing, say the build was not run.
