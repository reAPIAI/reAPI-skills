---
name: cinematic-light-leak
description: "Apply subtle editorial color grades, film grain, and warm light-leak transitions with FFmpeg or CSS overlays to elevate AI-generated clips from api.reapi.ai."
---

# Editorial Film Grade & Light-Leak Transitions

Apply subtle editorial color grades, film grain, and warm light-leak transitions with FFmpeg or CSS overlays to elevate AI-generated clips from api.reapi.ai.

- **Category**: `video`
- **Primary Models / Stack**: `FFmpeg`, `seedance-2-6`, `kling-4-5-preview`
- **Interface**: `Local FFmpeg`

Live model schema & pricing: `https://reapi.ai/models/seedance-2-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Stitching multiple AI video clips (`seedance-2-6`, `kling-4-5-preview`, `veo3.1-quality`) so cuts feel cohesive rather than jarring.

## Execution Workflow

1. Normalize all input clips to matching resolution, frame rate (24/30/60fps), and pixel format (`yuv420p`) before filtering.
2. Apply restrained contrast/warmth curves and fine grain (`noise=alls=4:allf=t`) rather than heavy artificial presets.
3. Use short `xfade` transitions (`fade`, `smoothleft`, `dissolve`, 0.35s–0.6s) and matching audio `acrossfade`.
4. Inspect transition frames to confirm zero audio pops or frame-rate stutter.

## Reference Pattern

```bash
ffmpeg -i clip1.mp4 -i clip2.mp4 \
  -filter_complex "[0:v][1:v]xfade=transition=dissolve:duration=0.45:offset=4.55[v];[0:a][1:a]acrossfade=d=0.45[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 18 -pix_fmt yuv420p stitched.mp4
```

## Verification Checklist

- Input clips share identical fps, SAR, and resolution before `xfade`.
- Output plays cleanly in QuickTime, Chrome, and YouTube.
