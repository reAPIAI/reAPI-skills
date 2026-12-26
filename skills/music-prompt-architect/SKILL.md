---
name: music-prompt-architect
description: "Craft structured genre, instrumentation, BPM, vocal timbre, and `[Verse]/[Chorus]` lyric prompts tailored for Suno V6.1 and Mureka V9 on https://api.reapi.ai/v1/audio/generations."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Suno V6.1 & Mureka V9 Music Prompt Architect

Craft structured genre, instrumentation, BPM, vocal timbre, and `[Verse]/[Chorus]` lyric prompts tailored for Suno V6.1 and Mureka V9 on https://api.reapi.ai/v1/audio/generations.

- **Category**: `audio`
- **Primary Models / Stack**: `suno-music (V6_1)`, `mureka-v9-song`
- **Interface**: `POST /v1/audio/generations`

Live model schema & pricing: `https://reapi.ai/models/suno-v6-1/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Translating vague moods ('make something cool') into repeatable, studio-sounding music prompts before paying for audio generations.

## Execution Workflow

1. Specify five concrete musical axes: Genre/Subgenre + Tempo (exact BPM) + Core Instruments (3–4 max) + Vocal Texture (or `instrumental: true`) + Mix Character (`dry crisp snare`, `warm analog tape`).
2. For custom lyrics, use clean structural tags (`[Intro]`, `[Verse 1]`, `[Pre-Chorus]`, `[Chorus]`, `[Bridge]`, `[Outro]`) and keep syllable counts balanced per line.
3. Avoid artist names or copyrighted song titles — describe sonic traits instead.
4. Confirm live cost on `suno-v6-1/llms.txt` ($0.06–$0.12 for 2 tracks) or `mureka-v9-song/llms.txt` ($0.05/song) before submitting.

## Reference Pattern

```json
{
  "model": "suno-music",
  "version": "V6_1",
  "custom_mode": false,
  "instrumental": false,
  "prompt": "Modern indie-funk groove at 112 bpm, tight muted strat guitar, warm Moog bass, crisp dry live drums, soulful female lead vocal, clean studio mix"
}
```

## Verification Checklist

- No copyrighted artist names in prompt tags.
- Instrumental flag explicitly set for background tracks.
