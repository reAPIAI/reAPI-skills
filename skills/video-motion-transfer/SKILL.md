---
name: video-motion-transfer
description: "Transfer motion choreography from a reference video onto a target subject image using kling-v3-motion-control on https://api.reapi.ai/v1/videos/generations."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Character & Camera Motion Transfer (Kling)

Transfer motion choreography from a reference video onto a target subject image using kling-v3-motion-control on https://api.reapi.ai/v1/videos/generations.

- **Category**: `video`
- **Primary Models / Stack**: `kling-v3-motion-control`
- **Interface**: `POST /v1/videos/generations`

Live model schema & pricing: `https://reapi.ai/models/kling-motion-control/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Re-targeting real human motion, gesture, or camera movement from a driving clip onto a brand character or studio portrait.

## Execution Workflow

1. Fetch live schema & per-second rate from `https://reapi.ai/models/kling-motion-control/llms.txt` (`std` vs `pro` mode).
2. Verify both `image_url` (clear front/3-quarter subject) and `video_url` (clean driving clip) are public HTTP(S) URLs.
3. Choose `character_orientation` (`image` or `video`) to match framing, confirm estimated cost (`duration * rate`), and submit to `POST https://api.reapi.ai/v1/videos/generations`.
4. Poll `GET https://api.reapi.ai/v1/tasks/{id}` and save the completed MP4 locally within 30 days.

## Reference Pattern

```json
{
  "model": "kling-v3-motion-control",
  "prompt": "Keep the subject consistent and follow the reference motion, clean studio lighting",
  "image_url": "https://example.com/character.webp",
  "video_url": "https://example.com/driving-motion.mp4",
  "character_orientation": "image",
  "mode": "std"
}
```

## Verification Checklist

- Both input URLs return HTTP 200 without auth headers.
- Subject framing matches the driving video's shot scale (full body vs waist-up).
