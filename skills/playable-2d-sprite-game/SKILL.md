---
name: playable-2d-sprite-game
description: "Generate transparent 2D game sprites, tilemaps, and parallax skies via Nano Banana 3, add chiptune/ambient BGM via Suno V6.1, and ship a playable 60fps HTML5 Canvas game in one pass."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Sprite-to-Playable 2D Canvas Game Builder

Generate transparent 2D game sprites, tilemaps, and parallax skies via Nano Banana 3, add chiptune/ambient BGM via Suno V6.1, and ship a playable 60fps HTML5 Canvas game in one pass.

- **Category**: `frontend`
- **Primary Models / Stack**: `nano-banana-3`, `gpt-image-2.6-flare-official`, `suno-music (V6_1)`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/nano-banana-3/llms.txt`

## Deliverable & Cost Profile

- **Output**: Custom sprites + soundtrack + 60fps HTML5 game
- **Typical reAPI Cost**: ~$0.18–$0.35 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/playable-2d-sprite-game`

## When to Use

Creating interactive launch easter eggs, viral X demos, indie game prototypes, or playable product landing-page sections.

## Execution Workflow

1. Generate clean transparent PNG assets on `api.reapi.ai`: 1 hero character sprite sheet (idle/run/jump poses on clean grid), 1 foreground tile/obstacle sheet, and 1 seamless 16:9 painterly parallax background.
2. Slice sprite frames cleanly (verify bounding boxes so feet align on a flat baseline with zero jitter).
3. Implement a crisp fixed-timestep `requestAnimationFrame` HTML5 Canvas engine (keyboard + mobile touch controls, coyote-time jump physics, particle bursts, score/restart loop).
4. Optionally generate a 30-second loopable chiptune/lo-fi soundtrack via `suno-music` (`instrumental: true`) unlocked on first user keypress.

## Reference Pattern

```json
{
  "model": "nano-banana-3",
  "prompt": "Charming hand-painted indie 2D platformer game character sprite: tiny courier fox wearing a cobalt scarf and satchel, crisp side-view silhouette, vibrant studio Ghibli-meets-Hollow-Knight clean edges, isolated on transparent background, no text",
  "resolution": "2k",
  "background": "transparent",
  "output_format": "png"
}
```

## Verification Checklist

- Game runs smoothly at 60fps with zero broken image loads or console errors.
- Playable immediately via Arrow/WASD + Space + Restart button.
