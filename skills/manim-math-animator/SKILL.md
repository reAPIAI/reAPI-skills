---
name: manim-math-animator
description: "Author clean Manim Python scenes for algorithms, system diagrams, pricing charts, and math explainers, optionally paired with MiniMax Speech 2.8 narration on api.reapi.ai."
---

# Manim Technical & Data Explainer Animator

Author clean Manim Python scenes for algorithms, system diagrams, pricing charts, and math explainers, optionally paired with MiniMax Speech 2.8 narration on api.reapi.ai.

- **Category**: `video`
- **Primary Models / Stack**: `Manim CE`, `speech-2.8-hd`
- **Interface**: `Local Python + /v1/audio/generations`

Live model schema & pricing: `https://reapi.ai/models/minimax-speech-2-8/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Explaining architectures, benchmarks, algorithms, or mathematical concepts with crisp vector animations.

## Execution Workflow

1. Structure one concept per `Scene` subclass; define a shared color palette and font constants at the top of the file.
2. Keep on-screen labels concise (<= 6 words per node) and animate transitions sequentially (`FadeIn`, `Transform`, `Create`) with explicit `self.wait(...)` beats.
3. Render a fast low-res preview (`manim -ql scene.py MyScene`) first to inspect layout bounds and collisions before rendering 1080p60 (`-qh`).
4. Optional: synthesize voiceover with `speech-2.8-hd` on `https://api.reapi.ai/v1/audio/generations` and mux with FFmpeg.

## Reference Pattern

```bash
manim -ql scene.py CacheBreakEvenScene   # fast draft
manim -qh scene.py CacheBreakEvenScene   # 1080p60 final
```

## Verification Checklist

- Zero overlapping text labels or off-frame clipped equations.
- Scene pacing matches narration beats without dead air.
