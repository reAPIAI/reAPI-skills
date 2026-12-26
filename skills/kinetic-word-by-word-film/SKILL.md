---
name: kinetic-word-by-word-film
description: "Build high-retention spoken-word kinetic typography videos synced to exact MiniMax Speech 2.8 + ASR 1.0 word timings, rendered deterministically at 1080p60 with editorial paper motion."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Kinetic Word-by-Word Typography Film

Build high-retention spoken-word kinetic typography videos synced to exact MiniMax Speech 2.8 + ASR 1.0 word timings, rendered deterministically at 1080p60 with editorial paper motion.

- **Category**: `video`
- **Primary Models / Stack**: `speech-2.8-hd`, `asr-1.0`, `suno-music (V6_1)`
- **Interface**: `POST /v1/audio/generations`

Live model schema & pricing: `https://reapi.ai/models/minimax-speech-2-8/llms.txt`

## Deliverable & Cost Profile

- **Output**: 30–60s word-synced typography reel (<$0.15)
- **Typical reAPI Cost**: ~$0.08–$0.18 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/kinetic-word-by-word-film`

## When to Use

Publishing manifestos, founder announcements, or punchy technical explainers on X/LinkedIn where every word lands with visual impact at ultra-low cost (<$0.15).

## Execution Workflow

1. Edit script down to crisp 4–8 word rhythmic clauses; insert `<#0.35#>` dramatic pauses before key numbers or contrasts.
2. Synthesize studio narration via `speech-2.8-hd` and extract exact millisecond word boundaries with `asr-1.0` (`POST /v1/audio/transcriptions`).
3. Drive deterministic HTML/GSAP typography choreography (scale snaps, optical mask wipes, subtle editorial ink highlights) directly from the word timestamp JSON.
4. Mix subtle percussive `suno-music` bed ducked -18 dB beneath speech and render to 1080p60 MP4.

## Reference Pattern

```json
{
  "model": "speech-2.8-hd",
  "text": "One API key. <#0.35#> One prepaid balance. <#0.4#> One hundred thirty-four live models — at up to sixty percent below official list price.",
  "voice_id": "English_expressive_narrator",
  "speed": 1.05
}
```

## Verification Checklist

- Every word reveal stays within ±40ms of spoken audio onset.
- Safe 10% margins preserved for both 16:9 desktop and 1:1 / 9:16 social feeds.
