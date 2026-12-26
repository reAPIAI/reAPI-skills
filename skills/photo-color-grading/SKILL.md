---
name: photo-color-grading
description: "Match color temperature, tonal curve, and studio polish across mixed product/team photos using image editing on api.reapi.ai plus deterministic ImageMagick LUT passes."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Editorial Photography Retouch & Look Matching

Match color temperature, tonal curve, and studio polish across mixed product/team photos using image editing on api.reapi.ai plus deterministic ImageMagick LUT passes.

- **Category**: `image`
- **Primary Models / Stack**: `gpt-image-2.6-flare-official`, `ImageMagick`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/gpt-image-2-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Combining images from different shoots or models on one page so they look like a single cohesive editorial set.

## Execution Workflow

1. Establish one reference frame (target white balance, shadow lift, highlight roll-off).
2. Use deterministic ImageMagick color/levels adjustments for raw photography when pixel fidelity must stay 100% untouched.
3. Use `api.reapi.ai` image editing only when relighting, background cleanup, or object removal is explicitly needed — and verify identity/product geometry after editing.
4. Inspect the full gallery grid together to verify uniform skin tones, whites, and shadow depth.

## Reference Pattern

```bash
magick in.jpg -auto-gamma -modulate 102,94,100 -strip -quality 84 graded.webp
```

## Verification Checklist

- Product colors and logos remain faithful to the real item.
- Uniform white balance across sibling cards in the same grid.
