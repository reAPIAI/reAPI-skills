---
name: sticker-pop-social-reel
description: "Create energetic 9:16 vertical social reels where glossy die-cut transparent PNG stickers pop onto real product screen recordings with spring physics and upbeat Suno hooks."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Sticker-Pop Vertical Social Promo Reel

Create energetic 9:16 vertical social reels where glossy die-cut transparent PNG stickers pop onto real product screen recordings with spring physics and upbeat Suno hooks.

- **Category**: `video`
- **Primary Models / Stack**: `nano-banana-3`, `gpt-image-2.6-flare-official`, `suno-music (V6_1)`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/nano-banana-3/llms.txt`

## Deliverable & Cost Profile

- **Output**: Die-cut PNG sticker pack + 15s vertical reel
- **Typical reAPI Cost**: ~$0.25–$0.50 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/sticker-pop-social-reel`

## When to Use

Promoting mobile apps, indie tools, or e-commerce drops on TikTok, Instagram Reels, and YouTube Shorts with playful tactile energy.

## Execution Workflow

1. Generate 5–8 cohesive die-cut vinyl stickers with crisp white border edges and `background: "transparent"` via `nano-banana-3` or `gpt-image-2.6-flare-official` on `api.reapi.ai`.
2. Layer the stickers over clean 9:16 app screen captures using spring overshoot animations (`back.out(1.7)`) and subtle drop shadows.
3. Generate a snappy 15-second upbeat pop/electronic hook on `suno-music` and sync each sticker pop to snare hits.
4. Keep top 15% and bottom 22% clear of TikTok/Reels UI overlays.

## Reference Pattern

```json
{
  "model": "nano-banana-3",
  "prompt": "Playful glossy die-cut vinyl sticker with crisp thick white peel border depicting a cute retro translucent blue handheld camera, clean studio vector-meets-3D illustration, isolated on transparent background, no text",
  "resolution": "2k",
  "background": "transparent",
  "output_format": "png"
}
```

## Verification Checklist

- All stickers have clean alpha transparency with zero jagged halo pixels.
- 9:16 safe zones respected so captions and stickers never sit behind platform buttons.
