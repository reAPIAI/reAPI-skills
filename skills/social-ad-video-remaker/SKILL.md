---
name: social-ad-video-remaker
description: "Deconstruct a winning ad structure into 3 fresh hook/angle variants and generate vertical 9:16 video assets + voiceovers on https://api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Performance Ad Creative Variant Generator

Deconstruct a winning ad structure into 3 fresh hook/angle variants and generate vertical 9:16 video assets + voiceovers on https://api.reapi.ai.

- **Category**: `video`
- **Primary Models / Stack**: `kling-4-5-preview`, `seedance-2-6-flash`, `speech-2.8-hd`
- **Interface**: `POST /v1/videos/generations`

Live model schema & pricing: `https://reapi.ai/models/kling-4-5-preview/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Iterating paid social creative (Meta, TikTok, YouTube Shorts) to test hooks, visuals, and CTAs quickly.

## Execution Workflow

1. Break the ad into modular blocks: Hook (0–2s) + Proof (2–10s) + Offer/CTA (10–15s) so only one variable changes per variant.
2. Prototype visual hooks cheaply on `seedance-2-6-flash` before rendering winning hooks at 1080p on `kling-4-5-preview` or `seedance-2-6`.
3. Synthesize matching punchy voiceovers on `speech-2.8-hd` and verify captions clear TikTok/Reels safe zones.
4. Confirm total batch spend from `https://reapi.ai/model-prices.md` before submitting.

## Reference Pattern

```markdown
Variant A (Price Hook):  "Paying $20/1M for Claude Opus? Same wire ID, $8."
Variant B (Speed Hook):  "One API key for Claude, GPT, Kling, and Suno."
Variant C (Proof Hook):  Live terminal curl -> 200 OK + invoice diff.
```

## Verification Checklist

- Each variant tests one clear hypothesis (hook, proof, or visual).
- Zero unverified claims or fake UI metrics.
