---
name: comparison-article-writer
description: "Write objective head-to-head technical comparisons (e.g., Model A vs Model B) grounded in live /model-prices.md rates, hands-on outputs, and honest scenario routing."
---

# Evidence-Based Model & API Comparison Writer

Write objective head-to-head technical comparisons (e.g., Model A vs Model B) grounded in live /model-prices.md rates, hands-on outputs, and honest scenario routing.

- **Category**: `content`
- **Primary Models / Stack**: `claude-opus-5-6`, `gpt-6.3-astra`, `seedance-2-6`, `kling-4-5-preview`
- **Interface**: `GET /model-prices.md`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Authoring 'X vs Y' technical blog posts that must earn Google rankings and AI search citations.

## Execution Workflow

1. Pull live pricing and specs from `https://reapi.ai/model-prices.md` and each model's `/models/<slug>/llms.txt`; record the exact verification date.
2. Open with a 50–70 word **Key Takeaway** verdict naming exactly which model wins which workload.
3. Include a structured comparison table (pricing, speed/latency, capabilities, limits, exact billing unit) and at least one real workload cost calculation.
4. Add an honest 'When to choose A vs B' decision matrix rather than declaring a fake one-sided winner.

## Reference Pattern

```markdown
**Key takeaway (verified Dec 2026):** Pick Model A for X ($Y/unit); pick Model B when Z matters more than unit cost.
```

## Verification Checklist

- Every price and spec traces to live `llms.txt` or primary vendor docs.
- Zero fabricated benchmark numbers or vague hype adjectives.
