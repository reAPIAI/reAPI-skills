---
name: reapi-video-upscaler
description: "Upscale 480p/720p/1080p videos by 2x or 4x using Topaz Video Upscaler or Enhance Video 1.0 via https://api.reapi.ai/v1/videos/generations with pre-run cost estimation and safe async polling."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI AI Video Upscaler (Topaz 2x / 4x)

Restore detail, reduce compression artifacts, and upscale clips to 1080p or 4K via `https://api.reapi.ai/v1/videos/generations`.

## Supported Models

Fetch live schema & per-second pricing before running:

- **Topaz Video Upscaler** (`topaz-video-upscaler`): `https://reapi.ai/models/topaz-video-upscaler/llms.txt` — crisp neural detail restoration, `upscale_factor` `"2"` or `"4"`.
- **Enhance Video 1.0** (`enhance-video-1.0`): `https://reapi.ai/models/enhance-video-1-0/llms.txt` — flexible resolution tiers and fast turnaround.

## Execution Steps

1. **Verify source video URL**: must be a public HTTP(S) URL (no local paths or base64). Check duration and source resolution so you can quote exact estimated cost.
2. **Fetch live pricing**: read `https://reapi.ai/models/topaz-video-upscaler/llms.txt` and report estimated USD cost (`duration_seconds * rate`) before submitting.
3. **Submit upscale task**:

```bash
curl -sS -X POST https://api.reapi.ai/v1/videos/generations \
  -H "Authorization: Bearer $REAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "topaz-video-upscaler",
    "video_url": "https://example.com/source-720p.mp4",
    "upscale_factor": "2"
  }'
```

4. **Poll until completion**:

```bash
curl -sS https://api.reapi.ai/v1/tasks/<task_id> \
  -H "Authorization: Bearer $REAPI_API_KEY"
```

5. **Deliver & archive**: return the output `video_urls[0]` and remind the user to download within 30 days. For web-based interactive previews, users can also test at `https://reapi.ai/tools/ai-video-upscaler`.
