# Ruby and Rails

Read when the change is in Ruby code or a Rails app.

## House rules

- Follow the repo's RuboCop or Standard. Small methods, guard clauses, keyword arguments for more than two values, `frozen_string_literal` where used.
- Rescue specific errors, never `Exception`. Avoid metaprogramming that a plain method would replace.
- Rails conventions first: plain models and controllers. Add a service object when an action touches several models or an outside system, not by default.

## Data

- `includes` or `preload` against N+1; `strict_loading` where the repo uses it. `find_each` for big sets, `exists?` over loading.
- Back every uniqueness validation and foreign key with a database constraint.
- `with_lock` or a lock column for contested rows. Avoid callbacks that send mail or call services; if one must, use `after_commit`.
- Migrations: add indexes concurrently, split add, backfill and constrain, never use app models in a migration. See `../data-and-infra.md` §1.

## Security

- Strong parameters, without role or owner fields. Load through the owner: `current_user.orders.find(params[:id])`.
- No string interpolation in `where`, `order` or `pluck`. Keep `html_safe` and `raw` away from user text.
- CSRF stays on for cookie sessions. `redirect_to` a user-supplied URL only from an allowed list.
- Secrets in encrypted credentials; filter personal fields from logs. No `Marshal.load`, unsafe YAML, `constantize` or `send` on input.

## Jobs and front end

Jobs take ids, are idempotent, and set retries. Turbo frames and streams before custom JavaScript; Stimulus controllers clean up in `disconnect`. Cache with keys that change with the record.

## Tests

RSpec or Minitest as found. Request tests for behaviour, a few system tests for main flows, policy tests with a second user, minimal factories.

## Checks

`bin/rails test` or `bundle exec rspec`, `bundle exec rubocop`, `brakeman`, `bundle audit`, `bin/rails zeitwerk:check`.
