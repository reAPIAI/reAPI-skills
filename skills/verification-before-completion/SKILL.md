---
name: verification-before-completion
description: "Enforce strict pre-done verification: run exact typecheck, unit tests, lint, and live HTTP/UI checks after the final edit before claiming any task complete."
---

# Evidence-Gated Verification Checklist

Enforce strict pre-done verification: run exact typecheck, unit tests, lint, and live HTTP/UI checks after the final edit before claiming any task complete.

- **Category**: `engineering`
- **Primary Models / Stack**: `QA Gate`
- **Interface**: `Local Repo`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Finishing any coding, migration, or configuration task before reporting results to the user.

## Execution Workflow

1. Run verification commands AFTER the very last file edit — never cite test output from before your last tweak.
2. Check all relevant layers: compiler/typecheck (`tsc --noEmit`), unit/integration tests, linter, and live HTTP status / browser render.
3. Report exact commands run, pass/fail counts, and any pre-existing unrelated failures separately.
4. Explicitly state what was NOT tested (e.g., production webhook delivery) rather than implying full coverage.

## Reference Pattern

```text
Done Gate:
[ ] Typecheck clean on changed files
[ ] Automated tests pass after final edit
[ ] Live behavior / HTTP / DOM verified
[ ] Unverified gaps disclosed explicitly
```

## Verification Checklist

- Every 'verified' claim cites actual observed output from this run.
- Zero broken files or temporary debug artifacts left behind.
