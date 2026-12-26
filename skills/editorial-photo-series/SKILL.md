---
name: editorial-photo-series
description: "Art-direct a cohesive 4–8 frame editorial photography series (locked 35mm/85mm lens, natural light temperature, wardrobe, and color grade) using FLUX 3.1 Image and Seedream 5.5 on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Cohesive Film-Stock Editorial Photo Series

Art-direct a cohesive 4–8 frame editorial photography series (locked 35mm/85mm lens, natural light temperature, wardrobe, and color grade) using FLUX 3.1 Image and Seedream 5.5 on api.reapi.ai.

- **Category**: `image`
- **Primary Models / Stack**: `flux-3.1-image`, `doubao-seedream-5-5`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/flux-3-1-image/llms.txt`

## Deliverable & Cost Profile

- **Output**: 4–8 matched medium-format editorial photos
- **Typical reAPI Cost**: ~$0.16–$0.40 per 4-shot series via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/editorial-photo-series`

## When to Use

Building lifestyle landing pages, case studies, or brand lookbooks where mismatched AI stock photos destroy credibility.

## Execution Workflow

1. Write a strict cinematographer's Bible first: camera body/lens (`Leica M6, 50mm f/2`), film stock (`Kodak Portra 400`), time of day (`9am window light`), and 3-color wardrobe/prop palette.
2. Generate the hero wide establishing shot first on `flux-3.1-image`, then pass its CDN URL in `image_urls` as a visual consistency anchor for medium, close-up, and architectural detail shots.
3. Vary shot scale cleanly (wide → medium → macro texture → environmental portrait) so the gallery breathes like a real magazine shoot.
4. Convert finals to responsive `1600w` and `800w` WebP with zero synthetic HDR sheen.

## Reference Pattern

```json
{
  "model": "flux-3.1-image",
  "prompt": "Kinfolk editorial film photograph on Kodak Portra 400, 50mm f/2 natural morning window light streaming across a sunlit linen-draped studio table with matte stoneware vessels, fresh olive branch, and tactile paper notebook, authentic subtle film grain, zero glossy artificial HDR, no text",
  "mode": "quality",
  "resolution": "2MP",
  "aspect_ratio": "16:9"
}
```

## Verification Checklist

- All 4–8 images share identical white balance, contrast curve, and grain texture.
- Zero plastic skin or distorted background hands/props.
