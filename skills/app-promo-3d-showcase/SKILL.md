---
name: app-promo-3d-showcase
description: "Turn real SaaS or mobile app screenshots into a tactile 3D floating-device desk showcase combining HTML/GSAP motion frames, Seedance 2.6 macro cutaways, and studio TTS."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# 3D Device & App Promo Motion Film

Turn real SaaS or mobile app screenshots into a tactile 3D floating-device desk showcase combining HTML/GSAP motion frames, Seedance 2.6 macro cutaways, and studio TTS.

- **Category**: `video`
- **Primary Models / Stack**: `seedance-2-6`, `nano-banana-3`, `speech-2.8-hd`
- **Interface**: `POST /v1/videos/generations`

Live model schema & pricing: `https://reapi.ai/models/seedance-2-6/llms.txt`

## Deliverable & Cost Profile

- **Output**: 30s 1080p60 floating-device showcase video
- **Typical reAPI Cost**: ~$0.40–$0.90 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/app-promo-3d-showcase`

## When to Use

Launching a mobile app, desktop tool, or SaaS feature on Product Hunt, App Store, or landing page hero sections.

## Execution Workflow

1. Capture real high-DPI (`2x`) product screens first — never let a video model hallucinate unreadable app UI text.
2. Compose crisp 3D tilted device frames (`perspective: 1400px; rotateY/rotateX`) in HTML/CSS/GSAP for razor-sharp UI readability, interleaved with tactile studio desk/hardware transition shots generated via `seedance-2-6`.
3. Record crisp 1.05x paced narration with `speech-2.8-hd` using `<#0.3#>` micro-pauses between feature reveals.
4. Render deterministic 1080p60 MP4 + a crisp 1280×720 poster frame.

## Reference Pattern

```css
.device-stage {
  perspective: 1400px;
}
.device-frame {
  transform: rotateY(-14deg) rotateX(8deg) translateZ(0);
  box-shadow: 0 32px 72px -24px rgba(15, 23, 42, 0.28);
}
```

## Verification Checklist

- Every UI label inside device screens is 100% crisp real pixels (zero AI garbled letters).
- Scene cuts match voiceover clause boundaries cleanly.
