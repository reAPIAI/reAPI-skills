---
name: codebase-documenter
description: "Write accurate API docs, architecture guides, and runbooks derived strictly from actual source code and live outputs rather than stale comments."
---

# Code-Verified Technical Documentation Writer

Write accurate API docs, architecture guides, and runbooks derived strictly from actual source code and live outputs rather than stale comments.

- **Category**: `engineering`
- **Primary Models / Stack**: `Docs`
- **Interface**: `Local Repo`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Writing developer documentation, onboarding guides, or `/llms.txt` agent-readable specs.

## Execution Workflow

1. Read the real handler/validator source code first; treat existing comments and READMEs as unverified hints.
2. Include copy-pasteable minimal working examples (`curl`, TypeScript, Python), exact parameter types/defaults, and real error responses.
3. Note operational limits explicitly (rate limits, retention windows, billing/refund behavior).
4. Keep prose scannable: tables for parameters, fenced blocks with language tags, and zero fluff.

## Reference Pattern

```text
Doc Accuracy Rule: Every endpoint path, header, default, and error code must trace to a verified code line.
```

## Verification Checklist

- Zero undocumented required fields or stale endpoint paths.
- Examples use placeholder keys (`YOUR_API_KEY`), never real secrets.
