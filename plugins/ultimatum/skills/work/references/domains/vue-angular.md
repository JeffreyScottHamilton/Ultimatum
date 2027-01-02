# Vue, Nuxt and Angular

Read when the change is in a `.vue` file, a Nuxt app, or an Angular project. Looks, motion and accessibility stay with `../ui.md` and `../design/`.

## Vue 3

- `<script setup>` with typed `defineProps` and `defineEmits`. Never mutate a prop; use `defineModel` or emit.
- `ref` by default. Destructuring a `reactive` object drops reactivity: use `toRefs` or `storeToRefs`.
- Derived values are `computed` and pure. A `watch` is for side effects, and cleans up timers and requests.
- `v-for` has a stable key, not the index, and never shares an element with `v-if`.
- `v-html` only with sanitized content. Check protocols on bound `href` values.
- A composable starts with `use`, runs synchronously in setup, and returns refs. Module-level state is shared by every user during server rendering.
- Pinia for state several distant components need; local state stays local.

## Nuxt 4

- `useFetch` or `useAsyncData` for page data so the server result is reused; bare `$fetch` in setup runs twice. `$fetch` is right inside event handlers.
- Keys are unique and stable. Trim payloads with `pick` or `transform`.
- Hydration mismatches come from time, random values, locale or browser-only APIs. Move them to `onMounted` or `<ClientOnly>`.
- Secrets sit in private `runtimeConfig`; anything under `public` ships to the browser. Validate input in every server route.
- Choose render mode per route with `routeRules`.

## Angular

- Read the installed major version first and follow its idioms; generate files with the project's own CLI.
- Standalone components, `inject()`, `input()`/`output()`, built-in `@if` and `@for` with `track`.
- `signal` for state, `computed` for derived values. `effect` is for syncing with something outside Angular, not for copying signals.
- One subscription owner: the `async` pipe or `takeUntilDestroyed`.
- `OnPush` needs new references. Lazy-load routes. Guards improve navigation; the server still authorizes.
- Never bypass the sanitizer for user content.

## Moving a design to Vue

Work from the exported design or screenshots the user supplies: list tokens, map each piece to an existing component, build static, then add data. Tools that upload designs to an outside service need the user's yes.

## Checks

`vue-tsc --noEmit` or `ng build`, the repo's linter, component tests that click and read what the user sees (Testing Library, Vue Test Utils, Angular harnesses), then a real browser pass: `../browser-verification.md`.
