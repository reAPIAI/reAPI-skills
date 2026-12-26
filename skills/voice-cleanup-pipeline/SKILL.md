---
name: voice-cleanup-pipeline
description: "Separate vocals (`audio-stem-separator`), clean noisy dialogue (`audio-voice-clean`), split drums/bass/vocals (`audio-multistem`), or extract backing music via api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Vocal Isolation & Multi-Stem Audio Toolkit

Separate vocals (`audio-stem-separator`), clean noisy dialogue (`audio-voice-clean`), split drums/bass/vocals (`audio-multistem`), or extract backing music via api.reapi.ai.

- **Category**: `audio`
- **Primary Models / Stack**: `audio-stem-separator`, `audio-voice-clean`, `audio-multistem`, `audio-music-extractor`
- **Interface**: `POST /v1/audio/generations`

Live model schema & pricing: `https://reapi.ai/models/vocal-remover/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Cleaning interview dialogue, creating karaoke/instrumental stems, or remixing tracks via API.

## Execution Workflow

1. Select the exact tool model and fetch its live per-minute pricing from `https://reapi.ai/models/<slug>/llms.txt` (`vocal-remover`, `voice-cleaner`, `multistem-splitter`, `music-extractor`).
2. Confirm the input `audio_url` is a public HTTP(S) URL and report estimated duration cost to the user.
3. Submit to `POST https://api.reapi.ai/v1/audio/generations` and poll `GET https://api.reapi.ai/v1/tasks/{id}`.
4. Download separated stems promptly (30-day CDN retention) and verify silence/bleed quality.

## Reference Pattern

```json
{
  "model": "audio-stem-separator",
  "audio_url": "https://example.com/track.wav",
  "stem": "vocals",
  "encoder_format": "mp3"
}
```

## Verification Checklist

- Input URL returns HTTP 200 and valid audio headers.
- Per-minute estimated cost confirmed before submitting long recordings.
