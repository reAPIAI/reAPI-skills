---
name: retro-cinema-music-video
description: "Produce a stylized 35mm / Hong Kong cinema-inspired music video end to end: generate the track on Suno V6.1, align word timestamps with MiniMax ASR 1.0, and pair with atmospheric Veo 3.1 / Seedance 2.6 scenes."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Retro 35mm Film & Lyric Music Video

Produce a stylized 35mm / Hong Kong cinema-inspired music video end to end: generate the track on Suno V6.1, align word timestamps with MiniMax ASR 1.0, and pair with atmospheric Veo 3.1 / Seedance 2.6 scenes.

- **Category**: `video`
- **Primary Models / Stack**: `suno-music (V6_1)`, `asr-1.0`, `veo3.1-quality`, `seedance-2-6`
- **Interface**: `POST /v1/audio/generations`

Live model schema & pricing: `https://reapi.ai/models/suno-v6-1/llms.txt`

## Deliverable & Cost Profile

- **Output**: 30–60s 35mm film-grade MV + synced lyrics
- **Typical reAPI Cost**: ~$0.70–$1.50 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/retro-cinema-music-video`

## When to Use

Creating atmospheric music videos, artistic brand teasers, or nostalgic visual essays with authentic film color and synced lyrics.

## Execution Workflow

1. Generate the song on `suno-music` (`V6_1`) with evocative vintage instrumentation (`warm Fender Rhodes, analog chorus guitar, vinyl crackle, 98 BPM`).
2. Transcribe the generated song via `asr-1.0` (`POST /v1/audio/transcriptions`, $0.187/hr) to obtain exact lyric timestamps.
3. Generate 4–6 matching 35mm anamorphic night/rain vignettes via `veo3.1-quality` or `seedance-2-6` specifying warm tungsten/emerald halation and subtle 35mm film grain.
4. Burn clean cinema-style dual-line lyric subtitles with FFmpeg `subtitles` filter and subtle vintage vignette.

## Reference Pattern

```json
{
  "model": "suno-music",
  "version": "V6_1",
  "custom_mode": false,
  "instrumental": false,
  "prompt": "Nostalgic late-night 1980s East Asian city-pop ballad, lush analog synth pads, warm electric bass, gentle brushed snare, dreamy reverb vocals, 96 BPM"
}
```

## Verification Checklist

- Lyric timestamps verified against the vocal track before final burn-in.
- Consistent 2.39:1 or 16:9 framing and color LUT across all generated scenes.
