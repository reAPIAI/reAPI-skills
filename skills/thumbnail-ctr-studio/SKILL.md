---
name: thumbnail-ctr-studio
description: "Design high-contrast 16:9 YouTube thumbnails and blog hero covers combining focused visual metaphors from api.reapi.ai with bold, mobile-legible composition."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# YouTube & Blog High-CTR Cover Studio

Design high-contrast 16:9 YouTube thumbnails and blog hero covers combining focused visual metaphors from api.reapi.ai with bold, mobile-legible composition.

- **Category**: `image`
- **Primary Models / Stack**: `doubao-seedream-5-5`, `gpt-image-2.6-flare-official`, `flux-3.1-image`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/seedream-5-5/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Publishing technical comparison videos, model launch breakdowns, or flagship blog articles.

## Execution Workflow

1. Apply the 3-element rule: ONE focal visual subject, ONE contrast cue (e.g., before/after or split comparison), and <= 4 bold words max (or zero text for editorial blog covers).
2. Generate the clean 16:9 artwork via `doubao-seedream-5-5` or `flux-3.1-image` on `api.reapi.ai`, reserving clean negative space on the left or top-right for headline overlay.
3. Test readability shrunk down to 168px wide (YouTube mobile feed size).
4. Export as `1280x720` WebP/JPG under 200 KB.

## Reference Pattern

```text
Thumbnail Checklist:
- Aspect: 16:9 (1280x720)
- Focal subject fills 45-60% of frame
- Bottom-right corner kept clear of text (YouTube duration badge sits there)
```

## Verification Checklist

- Bottom-right corner clear of critical elements.
- Focal contrast reads instantly at mobile thumbnail size.
