---
name: programmatic-seo-architect
description: "Design data-backed hub/spoke page architectures (pricing tables, model specs, tool directories) with genuine unique data per URL while preventing thin-content penalties."
---

# High-Entropy Programmatic SEO Architect

Design data-backed hub/spoke page architectures (pricing tables, model specs, tool directories) with genuine unique data per URL while preventing thin-content penalties.

- **Category**: `content`
- **Primary Models / Stack**: `Programmatic SEO`
- **Interface**: `Local Architecture`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Scaling structured landing pages (models, skills, integrations, pricing) without triggering Google's thin/scaled-content abuse filters.

## Execution Workflow

1. Pass the uniqueness gate first: every generated URL must carry genuine per-item data (live prices, real parameter schemas, bespoke commands, or verified benchmarks) — never swap 3 words in a generic template.
2. Use clean canonical URLs, segmented XML sitemaps, and strict locale gating (`page-locales`) so untranslated locales 308 redirect instead of publishing duplicate English thin pages.
3. Build clear hub ↔ spoke internal linking (e.g., `/skills` ↔ `/skills/<slug>` ↔ `/models/<slug>` ↔ `/model-prices`).
4. Keep `noindex` on empty filter states, search result queries, and pagination beyond real depth.

## Reference Pattern

```text
Anti-Thin Gate:
- >= 70% unique substantive payload per page
- Real data hydration (live prices / real SKILL.md / real schema)
- No untranslated locale clones
```

## Verification Checklist

- Every indexed URL passes the unique-value test.
- Sitemap includes only canonical HTTP 200 indexable URLs.
