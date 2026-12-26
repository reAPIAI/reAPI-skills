---
name: og-card-generator
description: "Design crisp 1200x630 OpenGraph and Twitter/X cards combining clean editorial typography with custom backgrounds generated via api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# OpenGraph & Social Share Card Studio

Design crisp 1200x630 OpenGraph and Twitter/X cards combining clean editorial typography with custom backgrounds generated via api.reapi.ai.

- **Category**: `image`
- **Primary Models / Stack**: `doubao-seedream-5-5`, `gpt-image-2.6-flare-official`, `nano-banana-3`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/seedream-5-5/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Creating high-CTR social preview images for blog posts, documentation, model pages, or launch announcements.

## Execution Workflow

1. Keep canvas strictly `1200x630` (1.91:1) with a 64px safe inset so X, LinkedIn, Slack, and Discord crops never clip titles.
2. Generate a clean, text-free background visual via `doubao-seedream-5-5` or `nano-banana-3` on `api.reapi.ai`, then render crisp headline/brand typography deterministically via HTML/SVG/Satori or ImageMagick.
3. Limit text to 1 bold headline (<= 8 words), 1 eyebrow badge, and the brand mark — avoid paragraph walls.
4. Verify rendered readability at 300px thumbnail width.

## Reference Pattern

```text
Safe OG Layout (1200x630):
- Padding: 64px all sides
- Eyebrow: 18px monospace uppercase
- Headline: 56px serif/sans bold (max 2-3 lines)
- Footer: Brand logo + domain + live stat pill
```

## Verification Checklist

- Text contrast passes >= 4.5:1 against the background.
- No garbled AI-rendered letters; typography is vector-rendered or inspected at 100% zoom.
