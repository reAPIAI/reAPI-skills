---
name: landing-page-conversion-ui
description: "Structure high-converting developer product and tool pages: concrete above-the-fold proof, live pricing/curl snippet, honest comparison table, and clear CTA."
---

# Developer Landing Page Information Architecture

Structure high-converting developer product and tool pages: concrete above-the-fold proof, live pricing/curl snippet, honest comparison table, and clear CTA.

- **Category**: `frontend`
- **Primary Models / Stack**: `CRO`, `Developer UX`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Designing a B2D landing page, comparison page, or free developer tool page that must convert technical visitors.

## Execution Workflow

1. Lead above the fold with concrete capability + real number/proof + primary action (no vague marketing buzzwords).
2. Put a copyable working example (`curl`, CLI command, or interactive calculator) in the top two screens.
3. Include an honest trade-off / 'When NOT to use this' section — technical buyers trust transparency over hype.
4. Keep FAQs visible in SSR DOM (`<details>` or non-unmounting panels) so both search engines and AI crawlers index every answer.

## Reference Pattern

```text
B2D Page Spine:
1. Concrete H1 + verified proof line + 1 primary CTA
2. Interactive proof (live table / calculator / copyable curl)
3. Honest trade-offs & comparison matrix
4. Technical FAQ (visible in SSR DOM)
```

## Verification Checklist

- Zero fabricated testimonials, logos, or placeholder numbers.
- All copyable snippets verified against real endpoints.
