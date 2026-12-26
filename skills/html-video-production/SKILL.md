---
name: html-video-production
description: "Compose deterministic 1080p60 motion-graphic videos from HTML/CSS/GSAP + AI B-roll from api.reapi.ai, synced with MiniMax Speech 2.8 voiceover and Suno V6.1 BGM."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Programmatic HTML & FFmpeg Video Production

Compose deterministic 1080p60 motion-graphic videos from HTML/CSS/GSAP + AI B-roll from api.reapi.ai, synced with MiniMax Speech 2.8 voiceover and Suno V6.1 BGM.

- **Category**: `video`
- **Primary Models / Stack**: `seedance-2-6`, `speech-2.8-hd`, `suno-music (V6_1)`
- **Interface**: `POST /v1/videos/generations`

Live model schema & pricing: `https://reapi.ai/models/seedance-2-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Creating crisp SaaS launch videos, feature explainers, or data-viz reels where UI text must stay razor-sharp.

## Execution Workflow

1. Generate voiceover first (`speech-2.8-hd` via `api.reapi.ai`) and measure exact clip durations with `ffprobe` so every scene locks to real speech timestamps.
2. Generate instrumental BGM (`suno-music`, `version: "V6_1"`, `instrumental: true`) and optional cinematic B-roll (`seedance-2-6`) via `api.reapi.ai`.
3. Animate HTML/SVG scenes deterministically (seekable timeline, zero random `Math.random()` per frame) and render frames cleanly.
4. Mix audio with FFmpeg ducking/loudnorm (`-16` to `-19` LUFS) so music sits cleanly under narration without clipping.

## Reference Pattern

```bash
ffmpeg -i video.mp4 -i vo.mp3 -i bgm.mp3 \
  -filter_complex "[2:a]volume=0.18[m];[1:a][m]amix=inputs=2:duration=first,loudnorm=I=-18:TP=-1.5[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k final.mp4
```

## Verification Checklist

- Voiceover stays clear above BGM across the entire timeline.
- Final MP4 verified with `ffprobe` (1080p, yuv420p, valid audio stream).
