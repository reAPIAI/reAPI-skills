---
name: animation-performance-review
description: "Audit CSS/JS animations for layout thrashing, paint storms, excessive `will-change` memory bloat, and INP/CLS regressions."
---

# 60fps Motion & Rendering Performance Audit

Audit CSS/JS animations for layout thrashing, paint storms, excessive `will-change` memory bloat, and INP/CLS regressions.

- **Category**: `frontend`
- **Primary Models / Stack**: `Core Web Vitals`, `CSS / JS`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Pages stutter on laptops/mobile, drain battery, or drop Core Web Vitals (CLS/INP) due to heavy visual effects.

## Execution Workflow

1. Flag any animation touching layout properties (`width`, `height`, `margin`, `padding`, `top`, `left`) or expensive filters (`backdrop-filter` blur on large moving layers).
2. Remove global `will-change: transform` scattered across dozens of static elements (only promote actively animating layers).
3. Pause offscreen canvas/video/SVG loops using `IntersectionObserver`.
4. Verify CLS stays `< 0.05` and INP `< 200ms` after fixes.

## Reference Pattern

```text
Perf Red Flags:
- Animating box-shadow / blur every frame -> pre-render or animate opacity on pseudo-element
- Unthrottled scroll listeners -> passive listener or IntersectionObserver
```

## Verification Checklist

- Zero layout-triggering keyframes remain.
- Idle CPU drops near 0% when animations are offscreen.
