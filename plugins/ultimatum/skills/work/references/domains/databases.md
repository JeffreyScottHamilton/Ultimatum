# Databases by engine

Read when the work depends on one engine: Postgres, MySQL, Redis or ClickHouse, or on moving a lot of data. Safe migrations, query plans and row-level security: `../data-and-infra.md`, which wins on any overlap.

## Postgres

- Types: `bigint` identity or time-ordered UUID keys, `text`, `timestamptz`, `numeric` for money.
- Indexes: B-tree by default; GIN for `jsonb`, arrays and text search; BRIN for huge time-ordered tables; partial for a hot subset; covering with `INCLUDE`.
- Queues: `FOR UPDATE SKIP LOCKED` with a short transaction. Upsert with `ON CONFLICT`.
- Many clients need a pooler; transaction pooling breaks session features such as session locks.
- Watch long idle transactions: they stop vacuum.

## MySQL and MariaDB

- InnoDB with `utf8mb4`. The primary key is the table order, so keep it short and rising.
- Schema changes commit by themselves; ask for `ALGORITHM=INPLACE` or `INSTANT` and stop if the server refuses.
- Implicit conversion (a string compared with a number) skips the index. Deadlocks are normal: keep lock order fixed and retry the whole transaction.
- MySQL and MariaDB differ in JSON, `RETURNING` and online changes. Check which one is running.

## Redis

- Decide whether it is a cache (may lose data) or a store (needs persistence and backup).
- Every cache key has a prefix, an owner and an expiry with some jitter. Prevent stampedes with a short lock or early refresh.
- `SCAN`, never `KEYS`, in production. Pub/Sub loses messages for absent readers; use Streams for work that matters.
- A lock needs a random token, an expiry and a compare-then-delete script; it protects efficiency, not correctness. Add a version check at the database.
- Set a memory limit and an eviction policy on purpose.

## ClickHouse

- `ORDER BY` follows the usual filters, low-variety columns first; it is the main index. Partition by month, not by a high-variety value.
- Insert in batches of thousands, or use async inserts. Avoid frequent `UPDATE` and `DELETE`.
- `ReplacingMergeTree` removes duplicates only at merge time: query with `FINAL` or an aggregate when exactness matters.
- Materialized views run on insert and see only new rows.

## Moving data faster

1. Measure rows per second at source, transform and sink; fix the slowest only.
2. Bigger batches, bulk load commands, then more workers up to the sink's limit.
3. Keep a cursor per batch, so a restart repeats nothing or safely overwrites.
4. Compare counts and a checksum or sums per key range at the end. Report before and after speed.
