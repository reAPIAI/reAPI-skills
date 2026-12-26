---
name: reapi-ecommerce-packshot
description: "Produce studio e-commerce packshots, transparent PNG product cutouts, and lifestyle scene variations via https://api.reapi.ai/v1/images/generations using Nano Banana 3, Kling Image 4.0, and Seedream 5.5."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI E-Commerce Packshot & Catalog Visuals

Turn product briefs or reference product photos into marketplace-ready white-background packshots, transparent cutouts, and lifestyle hero scenes on `https://api.reapi.ai`.

## Standard 3-Asset Catalog Set

Fetch live specs before calling:
- `https://reapi.ai/models/nano-banana-3/llms.txt`
- `https://reapi.ai/models/kling-image-4-0/llms.txt`
- `https://reapi.ai/models/seedream-5-5/llms.txt`

1. **Asset 1 — Transparent Cutout (`1:1`, 2K PNG)**:
   - Model: `nano-banana-3` with `"background": "transparent"`, `"output_format": "png"`, `"resolution": "2k"`.
   - Use for marketplace overlays, comparison tables, and ad compositing.
2. **Asset 2 — Clean Studio Packshot (`1:1`, 2K)**:
   - Model: `kling-image-4-0` or `doubao-seedream-5-5`.
   - Prompt for soft diffused overhead softbox, subtle natural contact shadow on `#FFFFFF` or warm limestone plinth, sharp material texture, zero extra props.
3. **Asset 3 — Lifestyle In-Context Shot (`4:5` or `16:9`)**:
   - Model: `doubao-seedream-5-5` or `flux-3.1-image`.
   - Place the product in a realistic target environment with authentic scale, natural window lighting, and shallow depth of field.

## Quality & Compliance Checks

- All reference image inputs must be public HTTP(S) URLs (base64 is rejected).
- Report total estimated cost for the 3-asset set before running.
- Inspect every generated image for accurate product proportions, clean edges, and readable packaging details before delivering.
- If the user also wants a 360° turntable clip, hand off the studio packshot URL to the `reapi-product-spin-video` skill.
