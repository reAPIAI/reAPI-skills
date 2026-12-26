---
name: gsap-scrolltrigger-patterns
description: "Implement reliable ScrollTrigger pinning, scrubbed reveals, and responsive teardown without scroll-jank or mobile viewport jumps."
---

# GSAP ScrollTrigger Pin & Scrub Patterns

Implement reliable ScrollTrigger pinning, scrubbed reveals, and responsive teardown without scroll-jank or mobile viewport jumps.

- **Category**: `frontend`
- **Primary Models / Stack**: `GSAP ScrollTrigger`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Building editorial storytelling sections, pinned feature demos, or scroll-linked progress indicators.

## Execution Workflow

1. Register `ScrollTrigger` once on client mount and scope all triggers inside `gsap.context()` / `useGSAP()`.
2. Use `gsap.matchMedia()` to pin only on desktop viewports (`min-width: 1024px`) so mobile touch scrolling stays natural.
3. Call `ScrollTrigger.refresh()` after async fonts or images settle so start/end markers never drift.
4. Prefer `scrub: 0.5` or discrete `once: true` triggers over jittery frame-by-frame DOM writes.

## Reference Pattern

```ts
ScrollTrigger.create({
  trigger: sectionRef.current,
  start: 'top 80%',
  once: true,
  onEnter: () => tl.play(),
});
```

## Verification Checklist

- No stuck pinned sections when resizing browser width.
- Clean teardown on Next.js client-side route navigation.
