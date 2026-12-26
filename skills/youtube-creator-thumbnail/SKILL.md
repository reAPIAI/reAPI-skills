---
name: youtube-creator-thumbnail
description: "Craft thumb-stopping 16:9 tech & creator YouTube thumbnails following the 3-element focal rule, strong figure-ground separation, and 160px mobile legibility checks on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# High-Contrast Creator YouTube Thumbnail

Craft thumb-stopping 16:9 tech & creator YouTube thumbnails following the 3-element focal rule, strong figure-ground separation, and 160px mobile legibility checks on api.reapi.ai.

- **Category**: `image`
- **Primary Models / Stack**: `doubao-seedream-5-5`, `flux-3.1-image`, `gpt-image-2.6-flare-official`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/flux-3-1-image/llms.txt`

## Deliverable & Cost Profile

- **Output**: 1280x720 high-contrast YouTube cover (WebP/PNG)
- **Typical reAPI Cost**: ~$0.04–$0.12 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/youtube-creator-thumbnail`

## When to Use

Publishing YouTube tutorials, AI benchmark breakdowns, or SaaS founder videos where CTR determines 80% of impressions.

## Execution Workflow

1. Pick ONE unmistakable visual hook (dramatic before/after split, oversized physical hardware prop, or stark color-temperature contrast) — never cram 5 tiny icons.
2. Generate the clean 16:9 hero scene on `flux-3.1-image` or `doubao-seedream-5-5` reserving clean high-contrast negative space for 2–3 bold headline words.
3. Render typography and arrows deterministically in HTML/SVG/ImageMagick so letters stay razor-sharp with zero AI spelling glitches.
4. Preview at `168x94` pixels (mobile YouTube feed) and verify the bottom-right duration badge never hides key visual proof.

## Reference Pattern

```json
{
  "model": "flux-3.1-image",
  "prompt": "Editorial studio tech-review hero shot: split composition comparing a matte obsidian ceramic cube on the left bathed in cool cobalt rim light against a luminous crystal prism on the right glowing warm golden amber, ultra-crisp 85mm shallow depth of field, clean uncluttered upper-left negative space, no text",
  "aspect_ratio": "16:9",
  "mode": "quality"
}
```

## Verification Checklist

- Readable at 168px mobile feed thumbnail width.
- Bottom-right corner free of text or crucial subject details.
