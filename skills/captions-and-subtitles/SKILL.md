---
name: captions-and-subtitles
description: "Transcribe video/audio via MiniMax ASR 1.0 on https://api.reapi.ai/v1/audio/transcriptions, generate clean SRT/ASS files, and burn readable captions with FFmpeg."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Word-Synced Subtitles & SRT Pipeline

Transcribe video/audio via MiniMax ASR 1.0 on https://api.reapi.ai/v1/audio/transcriptions, generate clean SRT/ASS files, and burn readable captions with FFmpeg.

- **Category**: `video`
- **Primary Models / Stack**: `asr-1.0`
- **Interface**: `POST /v1/audio/transcriptions`

Live model schema & pricing: `https://reapi.ai/models/minimax-asr-1-0/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Adding verbatim subtitles or stylized burned-in captions to talking-head clips, demos, or social shorts.

## Execution Workflow

1. Extract audio if needed or pass a public HTTPS audio URL to `POST https://api.reapi.ai/v1/audio/transcriptions` with `model: "asr-1.0"` ($0.187/hr).
2. Poll `GET https://api.reapi.ai/v1/tasks/{id}`, proofread proper nouns/brand terms, and wrap lines at <= 42 characters (16:9) or <= 22 characters (9:16).
3. Export clean `.srt` / `.ass` with safe margins (bottom >= 10% for 16:9, >= 18% for 9:16 to clear platform UI chrome).
4. Burn captions cleanly with FFmpeg (`subtitles=` or `ass=`) and inspect 2 sample frames to confirm legibility and zero overlap.

## Reference Pattern

```bash
ffmpeg -i input.mp4 -vf "subtitles=captions.srt:force_style='FontName=Inter,FontSize=22,Outline=2,MarginV=48'" \
  -c:a copy captioned.mp4
```

## Verification Checklist

- Brand names, model IDs, and technical terms are spelled accurately.
- Captions never collide with lower-third graphics or TikTok/Shorts overlays.
