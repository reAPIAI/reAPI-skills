---
name: implementation-plan-writer
description: "Convert an approved spec or user goal into an ordered, low-risk sequence of atomic implementation steps with per-step verification commands."
---

# Step-by-Step Implementation Plan Builder

Convert an approved spec or user goal into an ordered, low-risk sequence of atomic implementation steps with per-step verification commands.

- **Category**: `engineering`
- **Primary Models / Stack**: `Planning`
- **Interface**: `Local Repo`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Coordinating changes across schema, backend, frontend, and tests so every intermediate step stays verifiable.

## Execution Workflow

1. Inspect all affected files first so the plan cites real paths and symbols instead of guesses.
2. Order steps from lowest-risk foundation upward: data/types → backend/route → UI → wiring/SEO → verification.
3. Attach a concrete `verify:` check to every single step.
4. Note rollback boundaries and files that must NOT be modified.

## Reference Pattern

```text
1. Add schema & unit tests -> verify: vitest passes
2. Wire API route -> verify: curl returns 200/400 as specified
3. Connect UI leaf -> verify: tsc 0 errors + browser render
```

## Verification Checklist

- All file paths verified in the current repository.
- Each step is independently verifiable.
