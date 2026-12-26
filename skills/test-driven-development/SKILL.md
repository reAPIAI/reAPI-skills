---
name: test-driven-development
description: "Write minimal failing unit/integration tests for contracts and edge cases first, implement the cleanest passing code, and verify zero regressions."
---

# Red-Green-Refactor Test-Driven Workflow

Write minimal failing unit/integration tests for contracts and edge cases first, implement the cleanest passing code, and verify zero regressions.

- **Category**: `engineering`
- **Primary Models / Stack**: `Vitest`, `Pytest`, `Go test`
- **Interface**: `Local Repo`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Implementing business logic, parsers, billing math, auth guards, or bug fixes where silent regressions are costly.

## Execution Workflow

1. List concrete input/output contracts including boundary cases (empty, zero, negative, malformed, duplicate).
2. Write focused failing tests first and run them to confirm they fail for the expected reason (Red).
3. Write the minimum production code needed to make all tests pass (Green) — avoid speculative abstractions.
4. Refactor only while keeping all tests green and diffs tight.

## Reference Pattern

```bash
pnpm exec vitest run src/lib/billing.test.ts
```

## Verification Checklist

- New test actually failed before the fix.
- Zero skipped/disabled assertions or mocked-away logic under test.
