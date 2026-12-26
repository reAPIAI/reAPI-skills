---
name: plush-mascot-launch-video
description: "Transform any product concept or logo into a charming felt-plush or claymation character cast for viral social launch clips using Nano Banana 3 and Kling 4.5 / Veo 3.1 on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Plush & Clay Mascot Product Launch Video

Transform any product concept or logo into a charming felt-plush or claymation character cast for viral social launch clips using Nano Banana 3 and Kling 4.5 / Veo 3.1 on api.reapi.ai.

- **Category**: `video`
- **Primary Models / Stack**: `nano-banana-3`, `kling-4-5-preview`, `veo3.1-quality`, `suno-music (V6_1)`
- **Interface**: `POST /v1/videos/generations`

Live model schema & pricing: `https://reapi.ai/models/kling-4-5-preview/llms.txt`

## Deliverable & Cost Profile

- **Output**: 10–20s tactile plush mascot teaser (16:9 & 9:16)
- **Typical reAPI Cost**: ~$0.45–$1.05 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/plush-mascot-launch-video`

## When to Use

Launching a developer tool, indie SaaS, or consumer app on X / Product Hunt where playful physical craft beats corporate stock footage.

## Execution Workflow

1. Design 1–3 adorable tactile felt-wool or matte-clay mascot characters in `nano-banana-3` with consistent fabric weave, tiny stitched seams, and warm miniature set lighting.
2. Feed the approved character reference frame into `kling-4-5-preview` or `veo3.1-quality` (`POST /v1/videos/generations`) with clear physical comedy beats (pointing, lifting a glowing keycap, high-fiving).
3. Generate a bouncy 115 BPM marimba/glockenspiel loop via `suno-music` (`instrumental: true`) and mix subtle soft foley.
4. Export both 16:9 (X/YouTube) and 9:16 (Reels/Shorts) deliverables.

## Reference Pattern

```json
{
  "model": "kling-4-5-preview",
  "prompt": "Miniature stop-motion studio scene of two handmade needle-felted wool plush characters happily lifting a translucent cobalt glass cube onto a tiny wooden desk, fuzzy wool fibers catching warm sunlight, shallow 85mm macro lens, playful gentle motion, no text",
  "resolution": "1080p",
  "duration": 5,
  "aspect_ratio": "16:9"
}
```

## Verification Checklist

- Character fabric texture and proportions remain stable between shots.
- Output downloaded within 30 days and inspected for hand/prop artifacts.
