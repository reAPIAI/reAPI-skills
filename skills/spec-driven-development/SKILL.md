---
name: spec-driven-development
description: "Write crisp technical specifications (goals, non-goals, data contracts, failure modes, and acceptance tests) before writing multi-file features."
---

# Spec-Driven Engineering & Contract Design

Write crisp technical specifications (goals, non-goals, data contracts, failure modes, and acceptance tests) before writing multi-file features.

- **Category**: `engineering`
- **Primary Models / Stack**: `Architecture`
- **Interface**: `Local Repo`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Starting a non-trivial feature touching database schemas, APIs, billing, or multiple modules.

## Execution Workflow

1. Define 3 sections up front: **Goal** (what changes for users), **Non-Goals** (what stays untouched), and **Invariants** (billing, security, backward compatibility).
2. Specify exact schemas, HTTP status codes, idempotency rules, and failure/rollback behavior.
3. Map every requirement ID to a concrete verifiable test case.
4. Resolve open tradeoffs explicitly before modifying production files.

## Reference Pattern

```markdown
## Invariants
- Existing API keys remain valid without migration.
- Failed async tasks refund reserved credits unless documented otherwise.
```

## Verification Checklist

- Non-goals prevent scope creep during implementation.
- Every requirement has a concrete verification method.
