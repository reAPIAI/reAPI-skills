---
name: interactive-character-stage
description: "Build a lively interactive web character stage with layered transparent character art, multi-expression states, pointer-tracking parallax, and MiniMax Speech 2.8 voice lines on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Interactive Character Stage & Expression Rig

Build a lively interactive web character stage with layered transparent character art, multi-expression states, pointer-tracking parallax, and MiniMax Speech 2.8 voice lines on api.reapi.ai.

- **Category**: `frontend`
- **Primary Models / Stack**: `nano-banana-3`, `speech-2.8-hd`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/nano-banana-3/llms.txt`

## Deliverable & Cost Profile

- **Output**: 4-expression pointer-tracking web stage + TTS
- **Typical reAPI Cost**: ~$0.16–$0.30 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/interactive-character-stage`

## When to Use

Creating memorable AI companion demos, interactive onboarding guides, VTuber/mascot web stages, or playful product hero widgets.

## Execution Workflow

1. Generate a base character portrait (`background: "transparent"`) on `nano-banana-3`, then generate 3 expression variants (`happy`, `thinking`, `celebrating`) anchored to the exact same framing and outfit.
2. Layer background backdrop, mid-ground character rig, and foreground floating badges with smooth `lerp` pointer-tracking parallax and subtle idle breathing sine-wave motion.
3. Synthesize 2–3 short reactive voice lines using `speech-2.8-hd` triggered cleanly on expression buttons or interaction.
4. Respect `prefers-reduced-motion` by disabling parallax sway when reduced motion is requested.

## Reference Pattern

```ts
// Smooth 60fps pointer parallax lerp (respects reduced motion)
currentX += (targetX - currentX) * 0.08;
currentY += (targetY - currentY) * 0.08;
rigEl.style.transform = `translate3d(${currentX * 14}px, ${currentY * 8}px, 0)`;
```

## Verification Checklist

- Zero layout shift when swapping between expression states.
- Audio playback gated on explicit user click to satisfy browser autoplay rules.
