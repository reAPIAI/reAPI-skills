---
name: css-layout-architecture
description: "Build resilient CSS Grid, subgrid, sticky-header data tables, and container-query layouts that never break under long text or CJK/German translations."
---

# Modern CSS Grid, Subgrid & Table Layout

Build resilient CSS Grid, subgrid, sticky-header data tables, and container-query layouts that never break under long text or CJK/German translations.

- **Category**: `frontend`
- **Primary Models / Stack**: `CSS Grid`, `Container Queries`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Designing dense data tables, filter toolbars, or multi-language marketing grids.

## Execution Workflow

1. Always put `min-w-0` on flex/grid children that contain `truncate` or `<code>` blocks so long wire IDs never blow out the viewport.
2. Use `overflow-x-auto` wrappers around wide data tables with `tabular-nums` and right-aligned numeric columns.
3. Test layouts against verbose locales (German/Russian) and compact CJK strings (Chinese/Japanese) to catch button wrapping.
4. Avoid fixed pixel heights on text cards — let content flow naturally with balanced padding.

## Reference Pattern

```html
<div class="overflow-x-auto">
  <table class="w-full min-w-[720px] text-left font-mono text-xs tabular-nums">...</table>
</div>
```

## Verification Checklist

- Zero clipped labels or unintended horizontal page scroll at 375px, 768px, and 1440px.
- Numeric columns right-align cleanly with `tabular-nums`.
