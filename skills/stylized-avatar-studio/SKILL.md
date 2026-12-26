---
name: stylized-avatar-studio
description: "Generate cohesive sets of 6–12 stylized avatars, dot-matrix / ceramic / risograph portraits, or brand mascots with locked lighting, framing, and transparent PNGs on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Consistent Stylized Avatar & Character Pack

Generate cohesive sets of 6–12 stylized avatars, dot-matrix / ceramic / risograph portraits, or brand mascots with locked lighting, framing, and transparent PNGs on api.reapi.ai.

- **Category**: `image`
- **Primary Models / Stack**: `nano-banana-3`, `gpt-image-2.6-flare-official`, `doubao-seedream-5-5`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/nano-banana-3/llms.txt`

## Deliverable & Cost Profile

- **Output**: Cohesive 6–12 character avatar set (1:1 PNG/WebP)
- **Typical reAPI Cost**: ~$0.15–$0.40 per 6-pack via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/stylized-avatar-studio`

## When to Use

Populating author bios, AI agent personas, team pages, or community badges with a distinctive unified aesthetic instead of mismatched stock photos.

## Execution Workflow

1. Lock a reusable style spine (camera crop, head-to-frame ratio 65%, lighting direction, surface shader — e.g. matte bisque ceramic, tactile dot-matrix print, or soft gouache).
2. Generate a 1:1 seed avatar first (`nano-banana-3` or `gpt-image-2.6-flare-official`), inspect proportions, and reuse the exact prompt spine (or reference image URL) for every subsequent persona.
3. Request `background: "transparent"` when placing avatars inside custom colored UI circles.
4. Batch-compress final avatars to `256x256` and `512x512` WebP (<15 KB each).

## Reference Pattern

```json
{
  "model": "nano-banana-3",
  "prompt": "Minimalist tactile matte-porcelain stylized bust portrait of a friendly creative technologist wearing round frosted-glass spectacles, soft pastel studio key light, centered 1:1 composition, cohesive designer toy aesthetic, clean warm cream backdrop, no text",
  "resolution": "1k",
  "output_format": "png"
}
```

## Verification Checklist

- Eye level and head scale match across all avatars in the set.
- Crisp legibility down to `32x32` circular avatar badges.
