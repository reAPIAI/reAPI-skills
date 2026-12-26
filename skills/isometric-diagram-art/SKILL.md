---
name: isometric-diagram-art
description: "Generate clean isometric architecture tiles, modular hardware dioramas, and transparent illustration cards via Nano Banana 3 and FLUX 3.1 on https://api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Isometric Technical & Product Diorama Art

Generate clean isometric architecture tiles, modular hardware dioramas, and transparent illustration cards via Nano Banana 3 and FLUX 3.1 on https://api.reapi.ai.

- **Category**: `image`
- **Primary Models / Stack**: `nano-banana-3`, `flux-3.1-image`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/nano-banana-3/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Illustrating developer infrastructure, cloud pipelines, or feature cards with tactile editorial graphics.

## Execution Workflow

1. Lock a consistent 30-degree orthographic isometric camera angle and matte architectural material finish.
2. Use `nano-banana-3` with `background: "transparent"` and `output_format: "png"` so the diorama sits natively on any page surface.
3. Keep text OUT of the generated illustration; overlay crisp HTML/SVG labels in code if text annotations are required.
4. Confirm per-image cost from `nano-banana-3/llms.txt` before submitting.

## Reference Pattern

```json
{
  "model": "nano-banana-3",
  "prompt": "Clean orthographic 30-degree isometric modular glass-and-ceramic server hub connected by four subtle cobalt light conduits, matte architectural studio lighting, isolated object, no text",
  "resolution": "2k",
  "background": "transparent",
  "output_format": "png"
}
```

## Verification Checklist

- Transparent alpha edges inspected on both light and dark surfaces.
- Zero illegible AI-generated text inside the artwork.
