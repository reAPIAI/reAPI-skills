---
name: reapi-product-spin-video
description: "Turn a single product photo into a clean studio packshot and a 360-degree turntable showcase video using Nano Banana 3 and Kling 4.5 / Seedance 2.6 on https://api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI Product Photo to 360° Spin Video

Convert a raw phone photo or catalog image into a studio-lit packshot and a smooth 5-second turntable showcase clip for e-commerce PDPs, social ads, and launch pages — all through `https://api.reapi.ai`.

## Two-Stage Pipeline

### Stage 1: Clean Studio Packshot (Optional if Source Is Already Clean)

Fetch live schema first: `curl -s https://reapi.ai/models/nano-banana-3/llms.txt`.

Use `POST https://api.reapi.ai/v1/images/generations` with `nano-banana-3` (or `kling-image-4-0` / `gpt-image-2.6-flare-official` when passing a reference image URL — check the model's `llms.txt` for exact reference image field names).

Goal: center the product on a clean cyclorama or travertine plinth, preserve exact brand labels/geometry, remove clutter and harsh shadows.

### Stage 2: Smooth Turntable Orbit Video

Fetch live schema first: `curl -s https://reapi.ai/models/kling-4-5-preview/llms.txt` or `https://reapi.ai/models/seedance-2-6/llms.txt`.

Submit the Stage 1 public HTTPS image URL to `POST https://api.reapi.ai/v1/videos/generations`:

```json
{
  "model": "kling-4-5-preview",
  "prompt": "Smooth, constant-speed 360-degree studio turntable orbit around the centered product on a matte stone pedestal. Soft commercial key light with crisp specular highlights, locked camera elevation, zero warping of labels or geometry, clean minimalist studio backdrop, no text overlays.",
  "image_url": "https://cdn.reapi.ai/path/to/packshot.png",
  "resolution": "1080p",
  "duration": 5,
  "aspect_ratio": "1:1"
}
```

*(Check `kling-4-5-preview/llms.txt` for the exact image-to-video parameter name before submitting, as models update parameter names periodically.)*

### Stage 3: Poll, QA & Optional 4K Upscale

1. Poll `GET https://api.reapi.ai/v1/tasks/<task_id>` until `completed`.
2. Inspect output for label legibility, spin smoothness, and background stability.
3. If the user needs 4K delivery for hero banners, chain `topaz-video-upscaler` (`upscale_factor: "2"`) on `POST https://api.reapi.ai/v1/videos/generations`.

## Cost & Safety Checklist

- Estimate total cost across Stage 1 + Stage 2 (+ optional Stage 3) from each model's `llms.txt` before executing.
- Confirm aspect ratio with the user (`1:1` for Shopify/Amazon, `9:16` for TikTok/Reels, `16:9` for web hero).
- Remind the user to download final assets within 30 days.
