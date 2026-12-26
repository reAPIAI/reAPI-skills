---
name: paper-cutout-story-video
description: "Turn a short story, feature pitch, or brand origin into a tactile multi-layer craft-paper stop-motion video with synced voiceover and indie acoustic BGM on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Paper-Cutout Stop-Motion Story Video

Turn a short story, feature pitch, or brand origin into a tactile multi-layer craft-paper stop-motion video with synced voiceover and indie acoustic BGM on api.reapi.ai.

- **Category**: `video`
- **Primary Models / Stack**: `nano-banana-3`, `seedance-2-6`, `speech-2.8-hd`, `suno-music (V6_1)`
- **Interface**: `POST /v1/videos/generations`

Live model schema & pricing: `https://reapi.ai/models/seedance-2-6/llms.txt`

## Deliverable & Cost Profile

- **Output**: 15–30s layered craft-paper story reel (MP4)
- **Typical reAPI Cost**: ~$0.55–$1.20 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/paper-cutout-story-video`

## When to Use

Creating warm, thumb-stopping launch stories, explainers, and social reels that stand out immediately from glossy generic AI footage.

## Execution Workflow

1. Break the narrative into 4–5 distinct beats (3–5 seconds each) with one physical craft-paper metaphor per beat (layered cardstock hills, sliding tab arrows, folded origami icons).
2. Generate coherent hero keyframes via `nano-banana-3` (`POST /v1/images/generations`) locking warm textured craft paper, visible cut edges, shallow tabletop macro depth, and soft directional studio shadows.
3. Animate each keyframe into tactile stop-motion movement using `seedance-2-6` or `kling-4-5-preview` (`POST /v1/videos/generations`) specifying subtle 12fps paper-craft parallax and locked camera motion.
4. Synthesize warm narration (`speech-2.8-hd`) + gentle acoustic pluck BGM (`suno-music`, `instrumental: true`) and assemble with FFmpeg cross-dissolves + ducked audio.

## Reference Pattern

```json
{
  "model": "seedance-2-6",
  "prompt": "Tactile handcrafted layered cardstock diorama on warm cream studio table, gently animated in crisp stop-motion style, tiny cobalt paper boat gliding across stacked ivory paper waves, soft north-window shadow depth, zero glossy CGI, no text",
  "size": "16:9",
  "resolution": "720p",
  "duration": 5,
  "generate_audio": false
}
```

## Verification Checklist

- Consistent cardstock texture, lighting angle, and palette across all shots.
- Per-shot USD spend confirmed from `llms.txt` before submitting video tasks.
