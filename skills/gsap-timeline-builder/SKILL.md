---
name: gsap-timeline-builder
description: "Compose multi-phase interactive demos and seekable animations with named GSAP timeline labels, relative offsets, and deterministic scrubbing."
---

# GSAP Master Timeline & Label Sequencer

Compose multi-phase interactive demos and seekable animations with named GSAP timeline labels, relative offsets, and deterministic scrubbing.

- **Category**: `frontend`
- **Primary Models / Stack**: `GSAP Timeline`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Coordinating multi-element sequences (e.g., terminal typing → API response → badge highlight) that must stay synchronized.

## Execution Workflow

1. Replace brittle `setTimeout` chains with one `gsap.timeline({ defaults: { ease: 'power2.out' } })`.
2. Use named phase labels (`tl.addLabel('request')`, `tl.addLabel('response')`) and relative offsets (`'-=0.15'`) so retiming one beat automatically shifts downstream beats.
3. Keep timelines deterministic and seekable (`tl.progress(0.5)`) for easy testing and frame inspection.
4. Expose pause/play/restart controls on looping demos so users are never trapped by nonstop motion.

## Reference Pattern

```ts
const tl = gsap.timeline({ defaults: { duration: 0.45, ease: 'power2.out' } });
tl.addLabel('submit')
  .to('.req-pill', { scale: 1.02 })
  .addLabel('done', '+=0.2')
  .from('.res-card', { y: 10, opacity: 0 }, 'done');
```

## Verification Checklist

- Seeking to any `progress` value renders the exact expected state.
- Looping showcases pause when scrolled offscreen.
