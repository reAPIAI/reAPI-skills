---
name: systematic-debugging
description: "Diagnose production and test failures by reproducing first, isolating one variable at a time, reading actual code/logs over comments, and adding a regression test."
---

# Root-Cause First Systematic Debugging

Diagnose production and test failures by reproducing first, isolating one variable at a time, reading actual code/logs over comments, and adding a regression test.

- **Category**: `engineering`
- **Primary Models / Stack**: `Engineering`
- **Interface**: `Local Repo`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Investigating a bug, flaky test, 500 error, or unexpected runtime behavior.

## Execution Workflow

1. Reproduce the failure deterministically first and capture the exact error message, stack trace, HTTP status, and payload.
2. Trust runtime output > code implementation > types > comments/docs. Never assume a comment describes what code actually does.
3. Form one falsifiable hypothesis, inspect the exact call path, and verify root cause before editing any file.
4. Apply the smallest surgical fix, write a regression test that fails without the fix and passes with it, and re-run the suite.

## Reference Pattern

```text
Evidence Hierarchy:
Live Output / Logs > Actual Code > Type Definitions > Comments / Docs
```

## Verification Checklist

- Root cause explained with exact file path and line numbers.
- Regression test added and verified passing.
