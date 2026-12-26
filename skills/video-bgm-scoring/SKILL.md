---
name: video-bgm-scoring
description: "Generate voiceover-friendly instrumental BGM via Suno V6.1 on api.reapi.ai and apply FFmpeg spectral/sidechain ducking so narration always cuts through."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Scene-Matched Video BGM & Audio Ducking

Generate voiceover-friendly instrumental BGM via Suno V6.1 on api.reapi.ai and apply FFmpeg spectral/sidechain ducking so narration always cuts through.

- **Category**: `audio`
- **Primary Models / Stack**: `suno-music (V6_1)`, `FFmpeg`
- **Interface**: `POST /v1/audio/generations`

Live model schema & pricing: `https://reapi.ai/models/suno-v6-1/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Scoring product demos, YouTube explainers, or reels where music must support energy without competing with spoken narration.

## Execution Workflow

1. Generate instrumental BGM via `POST https://api.reapi.ai/v1/audio/generations` with `model: "suno-music"`, `version: "V6_1"`, `instrumental: true`, avoiding shrill leads in the 1–4 kHz vocal presence band.
2. Audition both returned tracks and pick the steadier rhythmic bed.
3. Use FFmpeg `sidechaincompress` + gentle mid-range EQ carve (`-3 dB` around 2.5 kHz) so music ducks automatically whenever narration speaks.
4. Check final integrated loudness (`-18` to `-16 LUFS` for web/YouTube) and fade out smoothly on the last 1.5s.

## Reference Pattern

```bash
ffmpeg -i vo.mp3 -i bgm.mp3 -filter_complex \
  "[1:a]equalizer=f=2500:t=q:w=1.2:g=-3,volume=0.28[bed];[bed][0:a]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=300[ducked];[0:a][ducked]amix=inputs=2:duration=first" \
  mixed.mp3
```

## Verification Checklist

- Music never masks consonant clarity in spoken narration.
- Clean fade-in/fade-out with zero clipping peaks.
