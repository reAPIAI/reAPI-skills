---
name: icon-and-svg-curator
description: "Source crisp vector brand logos (thesvg.org first), audit inline SVGs for viewBox/accessibility hygiene, and eliminate generic AI sparkle placeholder icons."
---

# Brand SVG & Clean Iconography Curator

Source crisp vector brand logos (thesvg.org first), audit inline SVGs for viewBox/accessibility hygiene, and eliminate generic AI sparkle placeholder icons.

- **Category**: `image`
- **Primary Models / Stack**: `SVG`, `thesvg.org`
- **Interface**: `Local Code / Vector`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Adding vendor logos, partner strips, or UI icons to a web app without blurry PNGs or generic cliché icons.

## Execution Workflow

1. Source official brand SVGs from `https://thesvg.org/` first, then vendor press kits — avoid unverified random icon dumps.
2. Normalize every inline SVG: explicit `viewBox`, `aria-hidden="true"` on decorative icons, remove hardcoded pixel `width`/`height` so Tailwind `size-*` controls scaling, and check dark/light contrast (`currentColor` where monochrome).
3. Build a clean typographic monogram badge fallback (1–2 crisp initials) for brands without a vector logo — never fall back to generic sparkles.
4. Verify visual crispness at 14px, 18px, and 24px in both light and dark themes.

## Reference Pattern

```tsx
<svg viewBox="0 0 24 24" className="size-4 shrink-0" aria-hidden="true">
  {/* normalized paths */}
</svg>
```

## Verification Checklist

- Zero generic placeholder sparkle icons remain for real brands.
- Every SVG scales cleanly without clipping or broken aspect ratios.
