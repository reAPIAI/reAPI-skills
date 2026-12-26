---
name: reapi-audio-stems-asr
description: "Transcribe long-form audio with MiniMax ASR 1.0 (asr-1.0, $0.187/hr) and separate vocals, clean speech, or split multistem tracks via https://api.reapi.ai/v1/audio/transcriptions and /v1/audio/generations."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI Audio Transcription (ASR) & Stem Processing

Transcribe podcasts, meetings, and video soundtracks or isolate vocals, clean noisy dialogue, and split stems on `https://api.reapi.ai`.

## Available Live Models

Fetch exact live schemas & rates before submitting:

| Task | Wire ID | Endpoint | Spec URL |
| --- | --- | --- | --- |
| Speech-to-text transcription | `asr-1.0` | `POST /v1/audio/transcriptions` | `https://reapi.ai/models/minimax-asr-1-0/llms.txt` |
| Vocal / instrumental remover | `audio-stem-separator` | `POST /v1/audio/generations` | `https://reapi.ai/models/vocal-remover/llms.txt` |
| Speech denoiser / voice cleaner | `audio-voice-clean` | `POST /v1/audio/generations` | `https://reapi.ai/models/voice-cleaner/llms.txt` |
| Multi-stem splitter (drums/bass/vocals/other) | `audio-multistem` | `POST /v1/audio/generations` | `https://reapi.ai/models/multistem-splitter/llms.txt` |
| Music extractor | `audio-music-extractor` | `POST /v1/audio/generations` | `https://reapi.ai/models/music-extractor/llms.txt` |

## Example 1: Long-Form Transcription (`asr-1.0`)

```bash
curl -sS -X POST https://api.reapi.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $REAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "asr-1.0",
    "audio_url": "https://example.com/podcast-episode.mp3"
  }'
```

## Example 2: Vocal / Instrumental Separation (`audio-stem-separator`)

```bash
curl -sS -X POST https://api.reapi.ai/v1/audio/generations \
  -H "Authorization: Bearer $REAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "audio-stem-separator",
    "audio_url": "https://example.com/song.wav",
    "stem": "vocals",
    "encoder_format": "mp3"
  }'
```

## Workflow Guardrails

1. Confirm `audio_url` is a public HTTP(S) URL (no local files or base64).
2. Quote duration-based cost from the model's `llms.txt` before running long files.
3. Poll `GET https://api.reapi.ai/v1/tasks/<task_id>` every 2–3 seconds until `completed` or `failed`.
4. Save resulting transcripts or separated audio stems locally within 30 days.
