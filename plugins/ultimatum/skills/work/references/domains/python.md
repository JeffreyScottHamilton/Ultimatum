# Python, FastAPI and Django

Read when the change is in Python code, a FastAPI or Django app, a Celery worker, or a Python installer.

## House rules

- Follow the repo's formatter, type checker and Python floor (`pyproject.toml`). Do not add type hints or a linter the project does not use.
- Type public functions. Prefer `X | None`, dataclasses or Pydantic models over loose dicts at boundaries.
- Catch the narrowest exception, keep the cause (`raise NewError(...) from err`), never a bare `except:`.
- Use `with` for files, locks and connections; `pathlib` for paths; `logging` with lazy arguments, not `print`.
- Threads or async for waiting, processes for CPU. Never call blocking I/O inside `async def`; push it to a thread or use an async client.

## Traps

- Mutable default arguments; closures capturing a loop variable; `is` used to compare values.
- `subprocess` with `shell=True`, `yaml.load`, `pickle` or `eval` on outside input. Use an argument list, `safe_load`, JSON.
- SQL built with f-strings, even in raw ORM calls. Bind parameters.
- Naive datetimes. Store UTC-aware values, convert at the edge.

## FastAPI

- Split request, update and response models; set `response_model` so internal fields cannot leak.
- Database session, current user and settings come through `Depends`; override them in tests with `app.dependency_overrides` and clear afterwards.
- One session per request, closed in a `finally` or `yield` dependency. Create clients in the lifespan handler, not per call.
- Check ownership in the query, not only that the token is valid. List allowed CORS origins; a wildcard with credentials is a bug.
- Async tests: `httpx.AsyncClient` with `ASGITransport`.

## Django

- Custom user model before the first migration. Split settings by environment; production fails to start without its secret key.
- Fix N+1 with `select_related` (single) and `prefetch_related` (many); prove it with `assertNumQueries`.
- `transaction.atomic` around multi-step writes; `F()` or `select_for_update` for counters. Queue tasks with `transaction.on_commit`.
- DRF: set default permissions to authenticated, scope `get_queryset` to the user, list serializer fields explicitly.
- Safe migrations: `makemigrations --check`, read `sqlmigrate`, add nullable first, backfill in batches, then constrain. See `../data-and-infra.md` §1.
- Before release: `python manage.py check --deploy`.

## Celery

- Pass ids, not objects. Make tasks idempotent; `acks_late` only when they are.
- Set time limits, bounded retries with backoff and jitter, and a place where dead tasks are visible.
- `task_always_eager` hides serialization and timing bugs; keep one test against a real worker.

## Build-fix order

1. Which interpreter: `python -c "import sys; print(sys.executable)"`. 2. Lockfile install. 3. Import errors, top of the traceback first. 4. Types. 5. Tests. One cause at a time.

## Checks

`ruff check`, `ruff format --check`, `mypy` or `pyright`, `pytest -q` (use what the repo configures); `pip-audit` if installed. Use fixtures and `parametrize`, patch where a name is looked up, and use `autospec`.

## Installers

Freeze from a clean virtual environment, test on a machine without Python, sign the executable, keep user data outside the install folder, and make uninstall leave that data unless the user chooses otherwise. Signing certificates and paid build services are the user's decision.
