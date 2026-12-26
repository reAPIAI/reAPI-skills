---
name: sql-query-optimizer
description: "Diagnose slow Postgres/MySQL queries with `EXPLAIN (ANALYZE, BUFFERS)`, design composite B-tree/partial indexes, and eliminate sequential scans and lock contention."
---

# SQL Query & EXPLAIN ANALYZE Optimizer

Diagnose slow Postgres/MySQL queries with `EXPLAIN (ANALYZE, BUFFERS)`, design composite B-tree/partial indexes, and eliminate sequential scans and lock contention.

- **Category**: `engineering`
- **Primary Models / Stack**: `PostgreSQL`, `SQL`
- **Interface**: `Local / DB`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Queries exceed latency budgets, CPU spikes on Postgres, or dashboard pagination slows down as tables grow.

## Execution Workflow

1. Run `EXPLAIN (ANALYZE, BUFFERS)` on realistic parameters first — never guess indexes from schema alone.
2. Order composite index columns by equality predicates first, then range/sort columns (`(user_id, created_at DESC)`).
3. Prefer partial indexes (`WHERE status = 'processing'`) and keyset pagination (`WHERE (created_at, id) < ($1, $2)`) over `OFFSET 50000`.
4. Verify the new plan eliminates `Seq Scan` / external disk sorts and measure buffer reads before vs after.

## Reference Pattern

```sql
CREATE INDEX CONCURRENTLY idx_tasks_user_created
  ON tasks (user_id, created_at DESC)
  WHERE deleted_at IS NULL;
```

## Verification Checklist

- Index creation uses `CONCURRENTLY` on live Postgres tables.
- Buffer hits/reads and execution time verified before and after.
