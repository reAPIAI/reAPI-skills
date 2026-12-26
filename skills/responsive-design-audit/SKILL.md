---
name: responsive-design-audit
description: "Systematically test and fix mobile (375px), tablet (768px), laptop (1280px), and desktop (1440px) breakpoints for tap targets, overflow, and fold density."
---

# Multi-Viewport Responsive QA Sweep

Systematically test and fix mobile (375px), tablet (768px), laptop (1280px), and desktop (1440px) breakpoints for tap targets, overflow, and fold density.

- **Category**: `frontend`
- **Primary Models / Stack**: `Responsive Web`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Verifying a newly built or redesigned page across phone, tablet, and desktop screens.

## Execution Workflow

1. Check `document.documentElement.scrollWidth <= window.innerWidth` across 375px, 768px, 1280px, and 1440px.
2. Verify mobile interactive controls meet >= 40px tap target usability and filter strips wrap or scroll cleanly.
3. Check above-the-fold density on a standard 1280x800 laptop screen so primary data or CTA is immediately visible.
4. Confirm sticky bars never obscure anchor jump targets (`scroll-margin-top`).

## Reference Pattern

```js
// Quick browser console check for horizontal overflow offenders
[...document.querySelectorAll('*')].filter(el => el.getBoundingClientRect().right > window.innerWidth)
```

## Verification Checklist

- Zero unintended horizontal overflow across all four tested widths.
- Primary CTA and data visible without excessive scrolling.
