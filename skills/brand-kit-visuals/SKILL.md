---
name: brand-kit-visuals
description: "Build cohesive visual identity boards, ceramic/glass product hero renders, and art-directed brand imagery using FLUX 3.1, Seedream 5.5, and Nano Banana 3 on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Brand Visual System & Mockup Generator

Build cohesive visual identity boards, ceramic/glass product hero renders, and art-directed brand imagery using FLUX 3.1, Seedream 5.5, and Nano Banana 3 on api.reapi.ai.

- **Category**: `image`
- **Primary Models / Stack**: `flux-3.1-image`, `doubao-seedream-5-5`, `nano-banana-3`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/flux-3-1-image/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Creating a unified visual language for a product launch, model landing page, or brand refresh.

## Execution Workflow

1. Define a strict visual brief first: 1 primary surface color, 1 ink color, 1 accent color, lighting direction, and material language (e.g., warm ceramic + brushed aluminum on matte paper).
2. Generate all assets in the set with the SAME lighting, lens, and palette prompt spine via `POST https://api.reapi.ai/v1/images/generations`.
3. Use `flux-3.1-image` for physical mockups/materials, `doubao-seedream-5-5` for editorial scenes, and `nano-banana-3` for transparent foreground badges.
4. Inspect all generated images side-by-side before shipping; regenerate any outlier that breaks palette harmony.

## Reference Pattern

```json
{
  "model": "flux-3.1-image",
  "prompt": "Minimalist studio still life of translucent frosted glass prism and brushed steel keycap on warm off-white paper surface, soft north-window key light, subtle architectural shadow, no text",
  "aspect_ratio": "16:9"
}
```

## Verification Checklist

- All images in the kit share one cohesive palette and lighting direction.
- Downloaded locally and converted to versioned WebP files.
