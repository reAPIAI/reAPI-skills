---
name: design-tokens-extractor
description: "Identify repeated UI patterns across pages, extract minimal composable primitives, and document shared color/type/spacing tokens in DESIGN.md."
---

# Design Token & Reusable Component Extractor

Identify repeated UI patterns across pages, extract minimal composable primitives, and document shared color/type/spacing tokens in DESIGN.md.

- **Category**: `frontend`
- **Primary Models / Stack**: `Design Systems`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Three or more pages duplicate the same styling patterns and start drifting visually.

## Execution Workflow

1. Audit at least 3 real call sites before abstracting — do not create speculative primitives for single-use code.
2. Keep extracted component APIs narrow (3–5 clear props) and preserve native HTML attributes/accessibility.
3. Document canonical palette, typography, border radius, and shadow tokens in `DESIGN.md` sourced directly from CSS.
4. Verify zero visual regressions on every migrated call site.

## Reference Pattern

```text
Rule of Three: abstract when 3+ call sites share identical structure & semantics.
```

## Verification Checklist

- Every extracted primitive is actively used by multiple pages.
- No over-abstracted prop soup introduced.
