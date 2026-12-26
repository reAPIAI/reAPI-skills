---
name: editorial-og-card-art
description: "Create warm, friendly flat-editorial and geometric-pastel OpenGraph share cards (1200x630) with custom api.reapi.ai spot illustrations that make X/Slack/Discord links stand out."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Illustrated Editorial OpenGraph Card

Create warm, friendly flat-editorial and geometric-pastel OpenGraph share cards (1200x630) with custom api.reapi.ai spot illustrations that make X/Slack/Discord links stand out.

- **Category**: `image`
- **Primary Models / Stack**: `nano-banana-3`, `doubao-seedream-5-5`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/nano-banana-3/llms.txt`

## Deliverable & Cost Profile

- **Output**: 1200x630 illustrated social preview cards
- **Typical reAPI Cost**: ~$0.04–$0.08 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/editorial-og-card-art`

## When to Use

Launching blog posts, changelogs, open-source tools, or landing pages that get shared heavily on X, Hacker News, Slack, and Discord.

## Execution Workflow

1. Choose a cohesive editorial palette (warm cream `#FAF6EE`, soft tangerine `#F59E56`, sage `#7CA982`, deep ink `#1E242B`) with friendly geometric organic shapes.
2. Generate a bespoke text-free right-aligned editorial spot illustration via `nano-banana-3` or `doubao-seedream-5-5` on `api.reapi.ai`.
3. Composite crisp vector headline + domain footer on the left 55% inside a strict `1200x630` canvas with 64px padding.
4. Verify crop safety across Twitter `summary_large_image` (2:1) and Slack/iMessage (1.91:1).

## Reference Pattern

```json
{
  "model": "nano-banana-3",
  "prompt": "Warm friendly flat-editorial vector-style illustration on soft cream paper background (#FAF6EE): playful geometric sunrise arch, minimalist smiling ceramic sun character, soft terracotta and sage organic leaves, gentle risograph paper grain, centered right, generous clean cream left margin, no text",
  "resolution": "2k",
  "output_format": "png"
}
```

## Verification Checklist

- 1200x630 exact output under 120 KB WebP/PNG.
- Clean safe margins survive both 1.91:1 and 2:1 social card crops.
