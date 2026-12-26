---
name: release-readiness-audit
description: "Run a structured pre-launch checklist across env vars, DB migrations, SEO/robots/headers, error monitoring, rate limits, and rollback plan."
---

# Pre-Deploy Release Readiness Auditor

Run a structured pre-launch checklist across env vars, DB migrations, SEO/robots/headers, error monitoring, rate limits, and rollback plan.

- **Category**: `engineering`
- **Primary Models / Stack**: `Release QA`
- **Interface**: `Local Repo`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Shipping a significant release, public launch, or infrastructure change to production.

## Execution Workflow

1. Verify build, typecheck, and automated tests pass cleanly on the exact commit to be deployed.
2. Check environment variables, feature flags, and DB migration ordering so zero-downtime deploy succeeds.
3. Audit public SEO/security headers (`robots.txt`, `canonical`, `X-Robots-Tag`, no `NOARCHIVE`/`NOCACHE` on public content, no leaked staging domains).
4. Confirm rollback command and post-deploy smoke checks (HTTP 200 on core routes + 0 console/5xx errors).

## Reference Pattern

```text
Release Gate:
1. Build & tests green  2. Env & migrations verified
3. Smoke URLs + headers checked  4. Rollback path ready
```

## Verification Checklist

- No debug flags or test credentials enabled.
- Post-deploy smoke check URLs explicitly listed.
