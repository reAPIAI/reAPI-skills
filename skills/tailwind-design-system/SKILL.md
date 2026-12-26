---
name: tailwind-design-system
description: "Structure semantic CSS custom properties, typography scales, surface elevation, and Tailwind v4 `@theme` tokens with consistent light/dark parity."
---

# Tailwind v4 Design System & Token Architect

Structure semantic CSS custom properties, typography scales, surface elevation, and Tailwind v4 `@theme` tokens with consistent light/dark parity.

- **Category**: `frontend`
- **Primary Models / Stack**: `Tailwind CSS v4`, `CSS Tokens`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Standardizing colors, spacing, radius, and typography across a web app so components stop using ad-hoc hex values.

## Execution Workflow

1. Audit existing CSS variables and raw hex literals across `src/` before creating new tokens.
2. Group tokens semantically (`--background`, `--card`, `--foreground`, `--muted-foreground`, `--border`, `--primary`) rather than naming by raw hue (`--blue-500`).
3. Enforce >= 4.5:1 text contrast (WCAG AA) in both light and dark modes, and use `tabular-nums` for all numeric prices/tables.
4. Replace duplicated utility chains only where a shared primitive genuinely reduces drift.

## Reference Pattern

```css
@theme inline {
  --color-surface: var(--card);
  --color-ink: var(--foreground);
  --color-hairline: var(--border);
}
```

## Verification Checklist

- Light and dark themes both maintain AA contrast.
- Zero conflicting or dead CSS custom properties.
