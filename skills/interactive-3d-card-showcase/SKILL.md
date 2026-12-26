---
name: interactive-3d-card-showcase
description: "Build tactile 3D tilting collector cards, holographic glass specular sheen, and flip-reveal product galleries powered by GPU CSS transforms and studio renders from api.reapi.ai."
---

# 3D Perspective Card & Spatial Web Showcase

Build tactile 3D tilting collector cards, holographic glass specular sheen, and flip-reveal product galleries powered by GPU CSS transforms and studio renders from api.reapi.ai.

- **Category**: `frontend`
- **Primary Models / Stack**: `flux-3.1-image`, `nano-banana-3`, `GSAP`
- **Interface**: `Local Code / React`

Live model schema & pricing: `https://reapi.ai/models/flux-3-1-image/llms.txt`

## Deliverable & Cost Profile

- **Output**: Interactive 3D tilt & sheen React/CSS card deck
- **Typical reAPI Cost**: ~$0.10–$0.20 for custom card renders via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/interactive-3d-card-showcase`

## When to Use

Creating interactive pricing tiers, AI agent showcase decks, collectible membership cards, or flagship feature sections.

## Execution Workflow

1. Generate tactile sculptural artwork for each card via `flux-3.1-image` or `nano-banana-3` with clean edges and consistent studio lighting.
2. Implement pointer-normalized tilt (`rotateX` / `rotateY` capped to ±10deg) driven by CSS custom properties (`--rx`, `--ry`, `--mx`, `--my`) so only compositor layers update at 60fps.
3. Add a subtle radial specular highlight layer (`mix-blend-mode: soft-light`) tied to `--mx/--my` and an optional smooth `rotateY(180deg)` back-face specs reveal.
4. Ensure full keyboard accessibility (`Enter`/`Space` flip) and disable 3D tilt under `prefers-reduced-motion`.

## Reference Pattern

```css
.card-3d {
  transform: perspective(1000px) rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg));
  transform-style: preserve-3d;
  transition: transform 220ms cubic-bezier(0.22, 1, 0.36, 1);
}
```

## Verification Checklist

- 60fps smooth interaction with zero layout thrashing or blurry subpixel text.
- Graceful flat fallback on touch devices and reduced-motion settings.
