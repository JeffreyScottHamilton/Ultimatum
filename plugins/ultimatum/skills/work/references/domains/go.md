# Go

Read when the change is in Go code or a Go build fails.

## House rules

- Accept small interfaces, return concrete types. Define the interface where it is used.
- Wrap errors with what was being done: `fmt.Errorf("read invoice %d: %w", id, err)`. Compare with `errors.Is` and `errors.As`. Handle an error once: log it or return it.
- `context.Context` is the first parameter, never stored in a struct, and is passed to every call that waits.
- Make the zero value useful. Functional options only when there are several real options.
- Packages are named for what they provide; no `util`. Keep private code in `internal/`.

## Concurrency

- Know how each goroutine ends before starting it. Use `errgroup` with a limit for fan-out.
- The sender closes a channel. Select on `ctx.Done()` in every blocking loop.
- A mutex sits next to the data it guards; do not copy it. Map access from two goroutines needs a lock.

## Traps

- A nil pointer in an interface is not a nil interface. `defer` in a loop runs at function end.
- An appended sub-slice can overwrite the original. Loop variable capture changed in Go 1.22: check `go.mod`.
- `http.Client` and `http.Server` without timeouts; response bodies left open.
- `math/rand` for tokens; string-built SQL or shell commands; user paths without `os.Root` or a prefix check.

## Tests

Table tests with `t.Run`, `t.Helper`, `t.Cleanup`, `t.TempDir`; `httptest` for servers; small hand-written fakes; fuzz parsers; benchmarks with `-benchmem` compared by `benchstat`.

## Build-fix order

`go build ./...`, then `go vet ./...`, then `go mod tidy` (read the diff), then linters. Do not add `//nolint` without a reason.

## Checks

`gofmt -l .`, `go vet ./...`, `go test -race ./...`, plus `staticcheck`, `golangci-lint` or `govulncheck` if the repo has them.
