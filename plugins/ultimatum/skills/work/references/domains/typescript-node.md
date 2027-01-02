# TypeScript and Node back ends

Read when the change is in TypeScript library or server code, NestJS, Prisma, Bun, Vite, or Next.js tooling. React itself: `../react.md`. Type habits: `../craft/mattpocock/typescript-habits.md`.

## House rules

- Validate outside data once at the edge (the schema library the repo has) and infer the type from the schema.
- `unknown` over `any`; narrow instead of casting. Model states as a tagged union and make the `switch` exhaustive.
- Every promise is awaited, returned or explicitly handled. Independent work runs with `Promise.all`; use `allSettled` when partial failure is fine.
- Pass an `AbortSignal` or timeout to every network call. Never use `forEach` with an async callback.
- Throw `Error` objects with a `cause`; one error handler maps them to responses without leaking internals.

## Server shape

- Route parses and authorizes, service decides, repository talks to storage. Skip a layer that would only forward calls.
- Rate limit by verified identity, or by the address the trusted proxy sets, never a raw `X-Forwarded-For`.
- In-memory caches, limits and queues reset per process. On serverless or several instances use a shared store.
- Shut down cleanly: stop accepting, finish in-flight work, close pools.

## NestJS

- Global `ValidationPipe` with `whitelist`, `forbidNonWhitelisted` and `transform`. DTOs are classes, not interfaces.
- Authentication in a guard, roles in a second guard, ownership in the service.
- Validate configuration at boot. Circular modules mean a missing third module; `forwardRef` is the last resort.

## Prisma

- One client per process; in dev, keep it on `globalThis` so hot reload does not exhaust connections. Serverless needs a pooler.
- `select` what you need. Interactive transactions stay short and hold no network calls.
- `migrate dev` is for local use; deployed environments run `migrate deploy`. Never `db push` or `migrate reset` on shared data.
- `updateMany` returns a count, not rows. Raw SQL only through the tagged template.

## Bun, Vite, Next.js

- Use the package manager whose lockfile is committed. Bun: check native modules and the host's support before switching.
- Vite does not type-check: run `tsc --noEmit` separately. Only `VITE_` variables reach the browser, and everything there is public. A `define` value is inlined text.
- Next.js 16 names its request interceptor `proxy.ts` (earlier versions: `middleware.ts`). Read the installed version's docs before renaming anything. It is not the only authorization check; repeat the check beside the data.

## Build-fix order

Lockfile install, then the first type error in the lowest-level file, then module resolution (`type`, `exports`, `moduleResolution`), then bundler. Never silence with `@ts-ignore` or a loosened `tsconfig`.

## Checks

`tsc --noEmit`, the repo's linter, its test runner, and a production build. Review extra: `eval`, `innerHTML`, prototype-polluting merges, user input in `child_process` or `fs` paths.
