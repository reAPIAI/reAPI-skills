---
name: design-engineering-polish
description: "Audit spacing rhythm, optical alignment, focus rings, hover states, and visual density to eliminate generic AI-template aesthetics."
---

# Interface Craft & Micro-Interaction Polish

Audit spacing rhythm, optical alignment, focus rings, hover states, and visual density to eliminate generic AI-template aesthetics.

- **Category**: `frontend`
- **Primary Models / Stack**: `React`, `CSS`, `Tailwind`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

An interface works functionally but looks generic, cramped, overly card-heavy, or pushes key data below the fold.

## Execution Workflow

1. Measure real rendered layout in a browser first (viewport height, table/primary content Y offset, horizontal overflow, broken icons).
2. Eliminate redundant card-inside-card chrome: prefer unified divided hairline strips over 4 hollow KPI boxes.
3. Tighten typographic hierarchy (1 clear focal heading, tabular monospace numbers, muted secondary metadata) and align baselines cleanly.
4. Verify keyboard `:focus-visible`, hover transitions (`150–200ms ease-out`), and mobile wrapping at 375px and 1440px.

## Reference Pattern

```text
Craft Checklist:
1. Primary value sits above the fold on 1440x900 and 1280x800
2. Hairline dividers > heavy drop shadows
3. Zero generic placeholder icons or fake metrics
```

## Verification Checklist

- Visual polish verified on a live rendered screenshot.
- Zero horizontal scrollbars or clipped labels at mobile width.
