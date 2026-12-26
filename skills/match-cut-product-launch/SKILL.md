---
name: match-cut-product-launch
description: "Direct a tight, high-energy Apple-style match-cut product launch film locking geometric transition shapes across 6–8 rapid beats synced to Suno V6.1 downbeats."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Match-Cut Cinematic Product Launch Film

Direct a tight, high-energy Apple-style match-cut product launch film locking geometric transition shapes across 6–8 rapid beats synced to Suno V6.1 downbeats.

- **Category**: `video`
- **Primary Models / Stack**: `seedance-2-6`, `kling-4-5-preview`, `suno-music (V6_1)`
- **Interface**: `POST /v1/videos/generations`

Live model schema & pricing: `https://reapi.ai/models/seedance-2-6/llms.txt`

## Deliverable & Cost Profile

- **Output**: 15–30s beat-synced match-cut film (1080p60)
- **Typical reAPI Cost**: ~$0.80–$1.80 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/match-cut-product-launch`

## When to Use

Announcing a v2.0 release, hardware launch, or major feature drop where kinetic rhythm and seamless visual transitions create instant prestige.

## Execution Workflow

1. Generate a crisp 120–128 BPM percussive instrumental track via `suno-music` first, then extract exact beat markers (`0.0s, 1.9s, 3.8s...`) so every cut lands on a downbeat.
2. Design a shared geometric anchor across consecutive shots (e.g., circular camera aperture → circular dial → circular floating button → circular badge).
3. Generate each 3–5s clip on `seedance-2-6` or `kling-4-5-preview` with explicit camera direction (`fast dolly-in`, `whip-pan right`, `overhead spin`) matching incoming/outgoing momentum.
4. Trim clips precisely on beat frames in FFmpeg and apply crisp 4-frame speed ramps across cut boundaries.

## Reference Pattern

```bash
# Trim shot precisely to 1.85s beat boundary at 60fps
ffmpeg -i shot02.mp4 -ss 0.40 -t 1.85 -vf "fps=60,scale=1920:1080" -c:v libx264 -crf 18 cut02.mp4
```

## Verification Checklist

- Every visual transition preserves either silhouette geometry or camera motion vector.
- Audio peaks stay under -1 dBTP with clean kick-drum cut alignment.
