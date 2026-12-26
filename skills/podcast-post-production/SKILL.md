---
name: podcast-post-production
description: "Denoise speech (`audio-voice-clean`), transcribe episodes (`asr-1.0`, $0.187/hr), and generate timestamped chapters & show notes with Claude Sonnet 5.6 on https://api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Podcast Cleanup, Transcription & Show Notes

Denoise speech (`audio-voice-clean`), transcribe episodes (`asr-1.0`, $0.187/hr), and generate timestamped chapters & show notes with Claude Sonnet 5.6 on https://api.reapi.ai.

- **Category**: `audio`
- **Primary Models / Stack**: `audio-voice-clean`, `asr-1.0`, `claude-sonnet-5-6`
- **Interface**: `POST /v1/audio/transcriptions`

Live model schema & pricing: `https://reapi.ai/models/minimax-asr-1-0/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Turning raw interview or podcast recordings into broadcast-clean audio plus publish-ready transcripts and show notes.

## Execution Workflow

1. If background hum/room echo is present, run `audio-voice-clean` on `POST https://api.reapi.ai/v1/audio/generations` first (check `voice-cleaner/llms.txt` for per-minute rate).
2. Transcribe via `POST https://api.reapi.ai/v1/audio/transcriptions` with `model: "asr-1.0"` and poll `GET /v1/tasks/{id}`.
3. Feed the transcript to `claude-sonnet-5-6` (`POST https://api.reapi.ai/v1/messages`) to extract verbatim quotes, key takeaways, and YouTube/Apple chapter timestamps.
4. Normalize final episode loudness to `-16 LUFS` stereo (or `-19 LUFS` mono) with FFmpeg.

## Reference Pattern

```bash
ffmpeg -i cleaned.mp3 -af "loudnorm=I=-16:TP=-1.5:LRA=11" -b:a 192k master.mp3
```

## Verification Checklist

- Speaker names and technical terms verified against source audio.
- Quoted snippets match the transcript verbatim.
