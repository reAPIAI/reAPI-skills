---
name: gpt-6-3-shader-glass-bg
description: "Generate tactile frosted-glass fluid caustic hero backgrounds with live speed controls, 4 editorial palettes, 1-click CSS gradient copy, and high-res PNG export via GPT-6.3 Astra on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# GPT-6.3 Frosted Glass & Caustic Hero Background Studio

Generate tactile frosted-glass fluid caustic hero backgrounds with live speed controls, 4 editorial palettes, 1-click CSS gradient copy, and high-res PNG export via GPT-6.3 Astra on api.reapi.ai.

- **Category**: `frontend`
- **Primary Models / Stack**: `gpt-6.3-astra`, `HTML5 Canvas / CSS`
- **Interface**: `POST /v1/chat/completions`
- **Deliverable**: Interactive glass background + CSS / PNG export (~$0.03–$0.08 via gpt-6.3-astra)

Live model schema & pricing: `https://reapi.ai/models/gpt-6-3-astra/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md` · Live interactive preview: `https://reapi.ai/skills/gpt-6-3-shader-glass-bg`

## When to Use

Creating luxury agency-grade landing page hero backgrounds without shipping multi-megabyte background MP4 videos or generic purple AI gradients.

## Execution Workflow

1. Prompt `gpt-6.3-astra` via `POST https://api.reapi.ai/v1/chat/completions` for soft multi-pole radial caustic interpolation paired with architectural vertical glass fluting.
2. Add real-time speed control plus 4 tested light/dark editorial palettes (`Warm Paper`, `Cobalt Mist`, `Mint Editorial`, `Deep Ink`).
3. Provide deterministic 1-click `Copy CSS` (clean multi-layer `radial-gradient`) and `Download PNG` export for instant use in Next.js or Figma.
4. Check text readability (WCAG 2.2 AA contrast) inside the frosted glass foreground card across all 4 themes.

## Reference Pattern

```bash
python3 scripts/reapi.py chat \
  --model gpt-6.3-astra \
  --prompt "Create a frosted-glass caustic background generator with 4 palettes, speed slider, 1-click Copy CSS gradient, and PNG export."
```

## Verification Checklist

- Copy CSS outputs valid production multi-stop radial-gradient CSS.
- Download PNG exports clean full-viewport raster background.
