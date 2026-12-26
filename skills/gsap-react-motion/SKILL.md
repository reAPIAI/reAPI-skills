---
name: gsap-react-motion
description: "Integrate GSAP safely inside React 19 and Next.js App Router client components with `useGSAP` / `gsap.context`, SSR hydration safety, and StrictMode cleanup."
---

# GSAP in React & Next.js App Router

Integrate GSAP safely inside React 19 and Next.js App Router client components with `useGSAP` / `gsap.context`, SSR hydration safety, and StrictMode cleanup.

- **Category**: `frontend`
- **Primary Models / Stack**: `GSAP`, `React 19`, `Next.js 16`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Using GSAP inside React/Next.js without hydration mismatches, leaked timelines, or StrictMode glitches.

## Execution Workflow

1. Isolate animations inside a `'use client'` leaf component so server components stay zero-JS.
2. Avoid initial `opacity: 0` inline styles that hide SSR HTML from crawlers and AI bots (ensure visible default DOM or `fromTo` applied after hydration).
3. Scope all selectors with a container `ref` inside `gsap.context(() => { ... }, containerRef)` and return `() => ctx.revert()`.
4. Verify React StrictMode double-mount produces identical clean motion.

## Reference Pattern

```tsx
useEffect(() => {
  const ctx = gsap.context(() => {
    gsap.from('.metric-row', { y: 12, duration: 0.4, stagger: 0.05 });
  }, rootRef);
  return () => ctx.revert();
}, []);
```

## Verification Checklist

- Zero hydration warnings in browser console.
- Initial SSR HTML remains readable with JS disabled.
