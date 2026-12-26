---
name: glitch-title-motion
description: "Create deterministic CSS/GSAP/Canvas chromatic-aberration and scanline title stings for tech videos and developer reels, rendered cleanly to MP4 or transparent WebM."
---

# Kinetic Glitch & Cyber Title Card Builder

Create deterministic CSS/GSAP/Canvas chromatic-aberration and scanline title stings for tech videos and developer reels, rendered cleanly to MP4 or transparent WebM.

- **Category**: `video`
- **Primary Models / Stack**: `HTML/CSS/GSAP`, `FFmpeg`
- **Interface**: `Local Render`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Producing short 2–5s title stings, chapter dividers, or launch bumper animations for technical videos.

## Execution Workflow

1. Use deterministic keyframe offsets (RGB channel split <= 6px, crisp horizontal slice clips) so every render frame is reproducible.
2. Hold the settled, clean title state for at least 1.2 seconds so viewers can actually read it.
3. Ensure high contrast (WCAG AA+) on the settled frame and avoid strobing flashes (>3 Hz full-screen flashes).
4. Export at 60fps (`yuv420p` for MP4 or `yuva420p` WebM for overlay compositing).

## Reference Pattern

```css
@keyframes rgb-split {
  0%, 100% { text-shadow: 0 0 0 transparent; }
  20% { text-shadow: -3px 0 #2563eb, 3px 0 #10b981; }
  45% { text-shadow: 2px 0 #2563eb, -2px 0 #10b981; }
}
```

## Verification Checklist

- Title remains 100% legible during hold phase.
- No accessibility-hazardous full-screen rapid flashing.
