# Rust

Read when the change is in Rust code or a Cargo build fails.

## House rules

- Borrow in parameters (`&str`, `&[T]`), own in structs. Clone when it is cheap or makes ownership clear, not to quiet the borrow checker.
- `Result` for expected failure. Typed errors (`thiserror`) in libraries, `anyhow` with context in binaries.
- `unwrap` only in tests; `expect` states why it cannot fail.
- Newtypes for ids and units; enums so wrong states cannot be built; avoid a `_` arm on your own enums.
- Smallest visibility that works.

## Async and threads

- Never hold a `std` lock guard across `.await`. Do blocking work in `spawn_blocking`.
- Bound channels and fan-out. Give outside calls timeouts. A dropped future stops midway: keep writes cancellation-safe.
- `Arc<Mutex<T>>` is not the default; message passing or one owning task is often simpler.

## Unsafe

Each `unsafe` block is small, has a `SAFETY:` comment naming the rule it upholds, and is wrapped in a safe function. Run Miri on it when possible.

## Traps

- Integer overflow wraps in release: use `checked_` or `saturating_` on outside numbers. `as` casts truncate; use `try_from`.
- Slicing a string at a byte that is not a character edge panics.
- Building SQL with `format!`; use bound parameters.

## Build-fix order

First error only, then `cargo check` again. Borrow errors: shorten the borrow, split the struct, then consider ownership. Trait errors: read the unmet bound. Dependency clashes: `cargo tree -d`.

## Checks

`cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test` (add `--all-features` if features exist), and `cargo audit` or `cargo deny` if installed. Property tests for parsers, `insta` or doctests where the repo uses them.
