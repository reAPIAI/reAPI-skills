---
name: product-demo-video
description: "Orchestrate an end-to-end 60–180s SaaS demo video: script, MiniMax Speech 2.8 voiceover, Suno V6.1 BGM, screen captures, and Seedance 2.6 opener via api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# SaaS Product Launch & Demo Video Pipeline

Orchestrate an end-to-end 60–180s SaaS demo video: script, MiniMax Speech 2.8 voiceover, Suno V6.1 BGM, screen captures, and Seedance 2.6 opener via api.reapi.ai.

- **Category**: `video`
- **Primary Models / Stack**: `speech-2.8-hd`, `suno-music (V6_1)`, `seedance-2-6`
- **Interface**: `POST /v1/videos/generations`

Live model schema & pricing: `https://reapi.ai/models/seedance-2-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Shipping a launch video for Product Hunt, YouTube, X, or a homepage hero.

## Execution Workflow

1. Write a tight problem → live UI proof → real numbers → CTA script (130–160 words/min).
2. Generate narration (`speech-2.8-hd`) and instrumental BGM (`suno-music`, `V6_1`, `instrumental: true`) via `api.reapi.ai`.
3. Capture real high-DPI product interactions (never fake mock screenshots when real UI exists) and pair with 1–2 short hero B-roll shots from `seedance-2-6`.
4. Assemble with FFmpeg, burn clean captions (`asr-1.0`), and generate a 1280x720 thumbnail (`nano-banana-3` or `seedream-5-5`).

## Reference Pattern

```text
Pipeline on https://api.reapi.ai:
1. VO:    POST /v1/audio/generations (speech-2.8-hd)
2. BGM:   POST /v1/audio/generations (suno-music, V6_1, instrumental=true)
3. Hero:  POST /v1/videos/generations (seedance-2-6)
4. Thumb: POST /v1/images/generations (doubao-seedream-5-5)
```

## Verification Checklist

- First 5 seconds show the product in action, not a slow logo spin.
- Every claimed metric matches the live product.
