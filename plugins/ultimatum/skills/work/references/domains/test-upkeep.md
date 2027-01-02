# Tests that keep their value

Read when tests are flaky, missing, weak or hard to trust, or when a bug keeps coming back. Writing tests first: `../tdd.md`. Browser runs: `../browser-verification.md`.

## What to cover

By risk, not by a percentage: money, permissions, data loss, the main user path, edges, and every fixed bug. If the repo sets a coverage limit, meet it. A changed line that no test would notice is the real gap.

## Does the test prove anything?

Break the code on purpose: the test must fail. Weak signs are assertions on mocks, copied logic, snapshots nobody reads, and `expect` inside a branch that may not run. Check exact results, not only "no error".

## Bugs that return

Write the failing test first, named after the behaviour. Look for the same mistake in sibling paths: the other endpoint, the mock and the real version, the error path, the undo. When the same agent writes code and tests, derive the cases from the requirement, not from the code.

## Click by click

For "the button does nothing": list each control, what it calls, and what each call reads, writes and clears, in order. Look for a later step undoing an earlier one, a race, a stale value, a lost error, or an effect that resets state.

## Browser tests

Few, for paths that must work. Find elements by role and label. Wait for a condition, not a time. Own data per test, sign in through saved state, outside services stubbed. Keep a trace on failure.

## Flaky tests

Repeat it (`--repeat-each`, `-count`) to get a rate, then find the cause: time, order, shared data, network, animation. Quarantine only with an owner, an issue and a date. A retry hides, it does not fix.

## Keep a map

On larger projects, list the rule, its test and its state (covered, partly, missing). Remove tests that check nothing or repeat others, one at a time, with the reason.
