---
name: pr-review-and-summary
description: "Perform high-signal PR code reviews focused on correctness, security, data races, and API contracts, or draft concise reviewer-friendly PR descriptions."
---

# Pull Request Code Reviewer & Summary Writer

Perform high-signal PR code reviews focused on correctness, security, data races, and API contracts, or draft concise reviewer-friendly PR descriptions.

- **Category**: `engineering`
- **Primary Models / Stack**: `Code Review`
- **Interface**: `Local Git`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Reviewing a branch before merge or writing a clear PR summary with test evidence.

## Execution Workflow

1. Read the full diff AND surrounding callers/callees — never review hunk lines in isolation.
2. Prioritize findings by severity: P0 (security/data loss/billing bug) → P1 (correctness/crash/broken contract) → P2 (perf/maintainability). Skip bikeshedding.
3. Cite exact file path, line numbers, concrete failure scenario, and minimal fix for every finding.
4. For PR descriptions, include: What changed (3 bullets), Risk/Rollback note, and Exact verification output.

## Reference Pattern

```markdown
### Findings
- **[P1]** `src/api/webhook.ts:48` — Signature comparison uses `===` instead of `timingSafeEqual`.
```

## Verification Checklist

- Every finding verified against actual code, not speculation.
- Distinguishes must-fix bugs from optional follow-ups.
