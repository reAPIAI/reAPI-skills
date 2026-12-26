---
name: postgres-migration-safety
description: "Review SQL migrations for table-locking hazards (`ACCESS EXCLUSIVE`), unsafe `NOT NULL` backfills, missing `CONCURRENTLY`, and rollback safety."
---

# Zero-Downtime Postgres Migration Reviewer

Review SQL migrations for table-locking hazards (`ACCESS EXCLUSIVE`), unsafe `NOT NULL` backfills, missing `CONCURRENTLY`, and rollback safety.

- **Category**: `engineering`
- **Primary Models / Stack**: `PostgreSQL`
- **Interface**: `Local / DB`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Shipping any `ALTER TABLE`, index creation, constraint addition, or column drop on a live Postgres database.

## Execution Workflow

1. Set `SET lock_timeout = '3s';` and `SET statement_timeout = '30s';` so a blocked migration fails safely instead of queueing all production traffic.
2. Use expand-and-contract for breaking changes: add nullable column → backfill in bounded batches → `ADD CONSTRAINT ... NOT VALID` → `VALIDATE CONSTRAINT`.
3. Require `CREATE INDEX CONCURRENTLY` (outside a transaction block) on active tables.
4. Verify backward compatibility with the currently running app version during rolling deploys.

## Reference Pattern

```sql
ALTER TABLE billing_events ADD CONSTRAINT chk_amount_nonneg CHECK (amount >= 0) NOT VALID;
ALTER TABLE billing_events VALIDATE CONSTRAINT chk_amount_nonneg;
```

## Verification Checklist

- Zero long-held `ACCESS EXCLUSIVE` locks on hot tables.
- Safe rollback path documented before execution.
