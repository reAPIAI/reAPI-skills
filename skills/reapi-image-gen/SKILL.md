---
name: reapi-image-gen
description: "Generate and edit images via https://api.reapi.ai/v1/images/generations using Nano Banana 3, GPT Image 2.6, Seedream 5.5, FLUX 3.1 Image, and Kling Image 4.0 — choosing the best model by transparency, typography, realism, and cost."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI AI Image Generation Workflow

Generate production imagery, transparent PNG assets, and commercial photography through `https://api.reapi.ai/v1/images/generations`.

## Model Selection Guide

Fetch exact schema & per-image rate before calling: `curl -s https://reapi.ai/models/<slug>/llms.txt`.

| Best For | Wire ID | Spec Slug | Key Strengths |
| --- | --- | --- | --- |
| Transparent PNGs, UI icons, product cutouts | `nano-banana-3` | `nano-banana-3` | 1K/2K/4K, native `background: "transparent"`, $0.022-$0.028/img |
| Complex layout & strict prompt fidelity | `gpt-image-2.6-flare-official` | `gpt-image-2-6` | Exact spatial layout, diagrams, clean text rendering |
| Editorial & commercial photography | `doubao-seedream-5-5` | `seedream-5-5` | Natural light, 2K/4K fashion & editorial aesthetics |
| Photorealistic lighting & architecture | `flux-3.1-image` | `flux-3-1-image` | Fine material realism, wide aspect-ratio matrix |
| High-volume budget generation | `muse-image-2` | `muse-image-2` | Ultra-low per-image cost ($0.005-$0.008/img) |

## Execution Workflow

1. Fetch `https://reapi.ai/models/<slug>/llms.txt` to verify exact field names (`resolution` vs `size` vs `aspect_ratio`) and per-image cost.
2. State the model, image count, and estimated total cost before calling `POST https://api.reapi.ai/v1/images/generations`.
3. Poll `GET https://api.reapi.ai/v1/tasks/<task_id>` every 1–2 seconds until `completed` or `failed`.
4. Download images to the local project and optimize (e.g., WebP for web delivery) — `cdn.reapi.ai` keeps generated files for 30 days.

## Example Request (`nano-banana-3` Transparent PNG)

```bash
curl -sS -X POST https://api.reapi.ai/v1/images/generations \
  -H "Authorization: Bearer $REAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "nano-banana-3",
    "prompt": "Minimalist brushed anodized aluminum developer dock, crisp studio lighting, isolated object",
    "resolution": "2k",
    "background": "transparent",
    "output_format": "png"
  }'
```
