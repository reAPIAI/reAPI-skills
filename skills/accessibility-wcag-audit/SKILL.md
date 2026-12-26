---
name: accessibility-wcag-audit
description: "Audit interactive web pages for keyboard navigation, semantic landmarks, ARIA roles, contrast ratios, reduced motion, and screen-reader labels."
---

# WCAG 2.2 AA Accessibility Auditor

Audit interactive web pages for keyboard navigation, semantic landmarks, ARIA roles, contrast ratios, reduced motion, and screen-reader labels.

- **Category**: `frontend`
- **Primary Models / Stack**: `WCAG 2.2 AA`, `ARIA`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Hardening a marketing page, form, modal, or data table for accessibility compliance and keyboard usability.

## Execution Workflow

1. Verify semantic HTML structure first: single `<h1>`, sequential headings, `<button>` for actions and `<a>` for navigation (never clickable `<div>`).
2. Test full keyboard-only traversal (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`) through menus, tabs (`role="tablist"`), filters, and dialogs.
3. Check color contrast (>= 4.5:1 body text, >= 3:1 large text & UI controls) and visible `:focus-visible` outlines.
4. Honor `@media (prefers-reduced-motion: reduce)` and confirm every icon-only button has an explicit `aria-label`.

## Reference Pattern

```tsx
<button type="button" aria-label="Close modal" className="focus-visible:outline-2 focus-visible:outline-offset-2">
  <XIcon aria-hidden="true" className="size-4" />
</button>
```

## Verification Checklist

- Zero Critical/Serious axe violations.
- Every interactive control is reachable and operable without a mouse.
