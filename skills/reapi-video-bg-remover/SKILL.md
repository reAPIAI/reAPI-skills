---
name: reapi-video-bg-remover
description: "Remove video backgrounds to transparent alpha-channel WebM/VP9 or clean solid colors using video-background-remover on https://api.reapi.ai/v1/videos/generations."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI Video Background Remover

Generate transparent alpha-channel video cutouts (`webm_vp9`) or replace studio backgrounds for talking-head overlays, product demos, and motion graphics using `video-background-remover` on `https://api.reapi.ai`.

## Live Spec & Pricing

Always read the live parameter schema and per-second rate first:

```bash
curl -s https://reapi.ai/models/video-background-remover/llms.txt
```

## Example: Transparent Alpha WebM/VP9 Cutout

```bash
curl -sS -X POST https://api.reapi.ai/v1/videos/generations \
  -H "Authorization: Bearer $REAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "video-background-remover",
    "video_url": "https://example.com/talking-head.mp4",
    "background": {
      "type": "transparent",
      "transparent_format": "webm_vp9"
    }
  }'
```

## Workflow Guardrails

1. Confirm `video_url` is a public HTTP(S) URL and check clip duration + resolution tier against `video-background-remover/llms.txt` to report estimated spend before submitting.
2. Poll `GET https://api.reapi.ai/v1/tasks/<task_id>` every 3–5 seconds until `completed` or `failed`.
3. For browser compositing (e.g., `<video>` overlay on landing pages or HyperFrames compositions), prefer `webm_vp9` alpha output and verify transparency in Chromium/FFmpeg (`ffprobe -show_streams`).
4. Save the output promptly (`cdn.reapi.ai` retains generated files for 30 days).
