---
name: gsap-core-choreography
description: "Build GPU-composited GSAP entrance, stagger, and state transitions using `transform` and `opacity` only, with proper cleanup and reduced-motion fallbacks."
---

# GSAP Core Motion & Ease Choreography

Build GPU-composited GSAP entrance, stagger, and state transitions using `transform` and `opacity` only, with proper cleanup and reduced-motion fallbacks.

- **Category**: `frontend`
- **Primary Models / Stack**: `GSAP 3`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Adding purposeful, smooth motion to hero sections, interactive cards, or data visual reveals.

## Execution Workflow

1. Animate compositor-only properties (`x`, `y`, `scale`, `rotation`, `opacity`, `clipPath`); never animate `top`, `left`, `width`, or `height`.
2. Keep UI entrance durations snappy (`0.35s–0.65s`, `power3.out` or `expo.out`) with tight staggers (`0.04s–0.08s`).
3. Wrap animations in `gsap.matchMedia()` to respect `(prefers-reduced-motion: reduce)` automatically.
4. Always revert timelines on unmount via `gsap.context()`.

## Reference Pattern

```ts
const mm = gsap.matchMedia();
mm.add('(prefers-reduced-motion: no-preference)', () => {
  gsap.from('.hero-item', { y: 18, opacity: 0, duration: 0.5, stagger: 0.06, ease: 'power3.out' });
});
```

## Verification Checklist

- Zero CLS layout shift caused by animation.
- Reduced-motion users immediately see the final settled state.
