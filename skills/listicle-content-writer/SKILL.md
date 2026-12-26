---
name: listicle-content-writer
description: "Write verifiable 'Top / Best N' technical roundups with explicit ranking criteria, live pricing tables, and per-pick pros, cons, and best-fit workloads."
---

# Curated Technical Roundup & Ranking Writer

Write verifiable 'Top / Best N' technical roundups with explicit ranking criteria, live pricing tables, and per-pick pros, cons, and best-fit workloads.

- **Category**: `content`
- **Primary Models / Stack**: `Editorial`, `GEO`
- **Interface**: `GET /model-prices.md`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Publishing roundup guides ('Best AI Video APIs', 'Cheapest Coding LLMs') that compete in SERP and AI Overviews.

## Execution Workflow

1. State your exact evaluation criteria and date up front (pricing source, resolution/token tier, test prompt).
2. Place a scannable summary matrix right below the intro (Pick, Best For, Live Price, Key Trade-off).
3. Give each item concrete strengths, one honest limitation, and a real invocation or cost example — ban generic filler paragraphs.
4. Vary section cadence so entries read like a real engineer's notebook rather than a copy-pasted template.

## Reference Pattern

```markdown
| Rank / Pick | Best For | Live reAPI Rate | Key Trade-off |
| --- | --- | --- | --- |
```

## Verification Checklist

- All prices normalized to comparable units (per 1M tokens or per 5s clip).
- Every pick includes at least one concrete limitation.
