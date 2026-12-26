---
name: reapi-video-gen
description: "Generate cinematic text-to-video, image-to-video, and motion-controlled video clips via https://api.reapi.ai/v1/videos/generations using Seedance 2.6, Kling 4.5 Preview, Veo 3.1, and Kling Motion Control with live cost checks and safe task polling."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI AI Video Generation Workflow

Turn a brief, storyboard, or reference image into production video clips on `https://api.reapi.ai/v1/videos/generations`.

## Model Selection Matrix

Check current per-second pricing and exact parameters first: `curl -s https://reapi.ai/models/<slug>/llms.txt`.

| Use Case | Wire ID | Spec Slug | Why Pick It |
| --- | --- | --- | --- |
| Cinematic T2V/I2V + synced audio | `seedance-2-6` | `seedance-2-6` | Strong camera motion, 720p/1080p, native audio (`generate_audio: true`) |
| 1080p commercial & fluid motion | `kling-4-5-preview` | `kling-4-5-preview` | Crisp subject motion, multi-beat prompt adherence |
| Photorealistic cinema & foley | `veo3.1-quality` | `veo3-1` | Natural lighting, realistic textures and sound design |
| Transfer motion from reference clip | `kling-v3-motion-control` | `kling-motion-control` | Preserves subject from `image_url` while following `video_url` choreography |
| Fast / low-cost iteration drafts | `seedance-2-6-flash` | `seedance-2-6-flash` | Lower per-second rate for prompt prototyping before hero render |

## Required Workflow

1. **Fetch the live schema**: read `https://reapi.ai/models/<slug>/llms.txt` to confirm valid `duration`, `resolution`, `aspect_ratio`/`size`, and per-second rate.
2. **Confirm spend with the user**: multiply billed seconds by the live per-second rate (`1 credit = $0.001`) and state the total before calling the API.
3. **Validate media URLs**: any `image_url` or `video_url` must be a public HTTP(S) URL (base64 and `data:` URIs are rejected).
4. **Submit & poll asynchronously**:
   - `POST https://api.reapi.ai/v1/videos/generations` with `Authorization: Bearer $REAPI_API_KEY`
   - Poll `GET https://api.reapi.ai/v1/tasks/<task_id>` every 3–5 seconds until `status` is `completed` or `failed`.
   - On failure, inspect `usage.credits` (`0` = automatic full refund).
   - Never resubmit blindly on timeout — keep polling the returned `task_id`.
5. **Download promptly**: output URLs on `cdn.reapi.ai` are retained for 30 days.

## Example Request (`seedance-2-6`)

```bash
curl -sS -X POST https://api.reapi.ai/v1/videos/generations \
  -H "Authorization: Bearer $REAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2-6",
    "prompt": "Slow 35mm tracking shot through a sunlit Kyoto alley after rain, reflections rippling in stone puddles, soft distant wind chimes, natural film grain, no text",
    "size": "16:9",
    "resolution": "720p",
    "duration": 5,
    "generate_audio": true
  }'
```

## Prompt Craft Checklist

- Specify **camera movement** (dolly-in, orbital pan, handheld tracking, locked tripod) instead of generic adjectives.
- Describe **subject action + lighting + lens/stock** in one continuous shot, or explicit timestamps (`0-3s`, `3-5s`) for multi-beat clips.
- End with `no text, no watermark, no logos` unless typography is intentional.
