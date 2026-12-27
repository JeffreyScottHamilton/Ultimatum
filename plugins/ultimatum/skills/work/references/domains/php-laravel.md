# PHP and Laravel

Read when the change is in PHP code or a Laravel app.

## House rules

- `declare(strict_types=1)` where the repo uses it, typed properties and returns, `readonly` value objects, enums, `match`, `===`.
- Follow the project's Pint or PHP-CS-Fixer rules.
- `env()` only inside `config/`; cached config makes it null elsewhere.

## Laravel

- Thin controllers: a Form Request validates and authorizes, an action or service does the work, an API Resource shapes the output.
- Policies for ownership, with scoped route binding so `/teams/1/posts/9` cannot reach another team's post.
- Pass `$request->validated()`, never `all()`. Keep `$fillable` tight and roles out of it.
- Eager-load; turn on `Model::preventLazyLoading()` outside production. `chunkById` or `lazy` for big sets.
- `DB::transaction` for multi-step writes; dispatch jobs `afterCommit`. Jobs are idempotent, with tries, backoff, timeout and a failed handler.
- `{!! !!}` only for sanitized HTML. No raw SQL with input. Store uploads outside `public`, check the real type, generate the name.
- Rate limit sign-in and costly routes. `APP_DEBUG=false`, secure cookies and HTTPS in production.
- Packages: check maintenance, supported Laravel versions, licence and what the service provider does before proposing one; installing is the user's yes.

## Tests

Pest or PHPUnit as found. Feature tests per route: success, guest, wrong user, invalid input. Factories with states, `RefreshDatabase`, and fakes for HTTP, queue, mail and events. Use the production database engine when SQL differs.

## Build-fix order

PHP version and extensions, `composer install` from the lock file, `composer dump-autoload`, `php artisan optimize:clear`, then the first stack frame in your code.

## Checks

`vendor/bin/pint --test`, `phpstan` or Larastan at the repo's level, `php artisan test`, `composer audit`, `php artisan migrate --pretend`, `php artisan route:list` for new routes.
