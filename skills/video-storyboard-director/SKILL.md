---
name: video-storyboard-director
description: "Break a 15–60s video concept into shot-by-shot prompts, camera moves, durations, and per-shot cost estimates ready for Seedance 2.6, Kling 4.5, or Veo 3.1 on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Multi-Shot Video Storyboard & Prompt Director

Break a 15–60s video concept into shot-by-shot prompts, camera moves, durations, and per-shot cost estimates ready for Seedance 2.6, Kling 4.5, or Veo 3.1 on api.reapi.ai.

- **Category**: `video`
- **Primary Models / Stack**: `seedance-2-6`, `kling-4-5-preview`, `veo3.1-quality`
- **Interface**: `POST /v1/videos/generations`

Live model schema & pricing: `https://reapi.ai/models/seedance-2-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Planning a multi-shot commercial, explainer, or trailer before spending credits on video generation.

## Execution Workflow

1. Lock visual continuity anchors first: subject appearance, wardrobe/material palette, time-of-day lighting, lens focal length (e.g., 35mm anamorphic), and aspect ratio.
2. Break the script into 5-second or 8-second atomic shots; each shot specifies ONE clear camera move and ONE primary subject action.
3. Fetch live per-second rates from `https://reapi.ai/models/seedance-2-6/llms.txt` or `kling-4-5-preview/llms.txt` and print a shot-by-shot budget table.
4. Only submit to `POST https://api.reapi.ai/v1/videos/generations` after the user approves the storyboard and total cost; generate hero keyframes first with `nano-banana-3` / `seedream-5-5` for image-to-video consistency.

## Reference Pattern

```markdown
| Shot | Dur | Camera Move | Model | Est. Cost |
| --- | --- | --- | --- | --- |
| 01 Hero Reveal | 5s | Slow dolly-in, 35mm | `seedance-2-6` (720p) | Check llms.txt |
```

## Verification Checklist

- Every shot specifies camera movement, lighting, and `no text, no watermark`.
- Total estimated cost is approved before submitting any video task.
- Consistent color/material vocabulary across all shots.
