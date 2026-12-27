# C#, F# and .NET

Read when the change is in C#, F#, ASP.NET Core or EF Core code.

## House rules

- Nullable reference types on; fix the cause rather than adding `!`. Records for values, `sealed` classes by default, `required` or `init` members.
- Async all the way: no `.Result`, `.Wait()` or `async void` outside event handlers. Pass `CancellationToken` through.
- Constructor injection. A singleton must not hold a scoped service. Bind options and validate them at start.
- `IHttpClientFactory` or one long-lived client, not a client per call. `await using` for async disposables.
- Structured logs: message templates, no string interpolation, no personal data.

## ASP.NET Core and EF Core

- Return DTOs, not entities. Authorize by default, opt out with a visible attribute, and check ownership in the query.
- Problem Details for errors; no exception text to clients.
- `AsNoTracking` with a projection for reads. Watch for N+1 and accidental client evaluation. Use a concurrency token on edited rows.
- `FromSql` with interpolation is parameterized; `FromSqlRaw` with a built string is an injection.
- Read each generated migration, and deploy it as a script or bundle rather than at app start.

## F#

- Model the domain with unions and records so invalid states do not compile; match exhaustively without a wildcard on your own unions.
- `Option` and `Result`, not null or exceptions, for expected cases. Use `task {}` when working with .NET async.
- Modules and functions first; classes at the interop edge. File order in the project matters.

## Tests

xUnit (or what the repo uses) with one behaviour per test; `WebApplicationFactory` for HTTP; a real database in a container rather than the in-memory provider; `FakeTimeProvider` for time. In F#, FsCheck or Unquote if present.

## Checks

`dotnet build -warnaserror` if the repo is already clean, `dotnet test`, `dotnet format --verify-no-changes`, `dotnet list package --vulnerable`.
