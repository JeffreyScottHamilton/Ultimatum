# Back-end and API design

Read when designing an endpoint, service boundary, integration, email sending, cache, feed or a very fast path. Structure checks: `../architecture.md`.

## API shape

- Nouns and plural paths, correct status codes, one error format with a stable code, a message and field details.
- Cursor paging for data that changes; cap the page size. Money as integer minor units or decimal strings.
- Idempotency keys for creates that can be retried. `ETag` or a version for concurrent edits.
- Adding an optional field is safe; removing, renaming or tightening is not. Announce, run both, measure use, then remove.

## Contract first

When two sides are built in parallel, agree on the contract file (OpenAPI, schema or types) first. Generate types from it, mock from it, and test the real server against it. A change to the contract is its own reviewed step.

## Errors

- Separate expected (invalid, not found, conflict), temporary (timeout, busy) and bugs. Only temporary ones are retried, with backoff, jitter, a limit and an idempotent target.
- Every outside call has a timeout. A circuit breaker helps only when there is a real fallback.
- Never swallow: a default value returned after a failure must be logged and visible. Look for empty catches, `|| []`, and logs that continue as if fine.

## Ports and adapters

Worth it when rules are rich and outside systems change. Core rules know nothing about HTTP or tables; ports are named by need; one place wires them. For simple create-read-update pages it is overhead.

## New connector

Copy the shape of the best existing connector in the repo: config, sign-in, client, paging, rate limits, error mapping, tests with recorded answers, docs. Do not invent a second pattern.

## Email

Use the provider's sandbox in every non-production environment. Set SPF, DKIM and DMARC; separate transactional from marketing streams; handle bounces and complaints from signed webhooks; include unsubscribe for marketing. Sending to real people needs the user's yes.

## Cache by content

Key by the hash of the input plus the version of the code and options. Write to a temporary file and rename. A corrupt entry counts as a miss. Moves and renames then cost nothing.

## Feeds and recommendations

Fetch candidates, add data, filter, score, pick, then side effects. Filters for safety and permission run before scoring and again after. Log what was shown and why, and keep a simple fallback list.

## Very low latency

Set the goal at p99 or p99.9 under real load. Trace one request and list time per hop; remove hops and waiting before tuning code. Bound queues, avoid allocation on the hot path, and measure with a load generator that keeps its schedule, so stalls are counted.
