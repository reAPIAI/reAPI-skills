---
name: sonnet-5-6-ui-motion-reel
description: "Generate fast, high-conversion SaaS product UI reveal animations, cursor choreography, and live streaming demo stages with Claude Sonnet 5.6 ($0.80/$4.00 per 1M, -60% off list) on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Claude Sonnet 5.6 UI Motion & Product Reveal Reel

Generate fast, high-conversion SaaS product UI reveal animations, cursor choreography, and live streaming demo stages with Claude Sonnet 5.6 ($0.80/$4.00 per 1M, -60% off list) on api.reapi.ai.

- **Category**: `frontend`
- **Primary Models / Stack**: `claude-sonnet-5-6`, `GSAP / CSS Motion`, `HTML5`
- **Interface**: `POST /v1/messages`
- **Deliverable**: Interactive SaaS UI reveal & cursor motion demo (~$0.01–$0.04 via claude-sonnet-5-6 (-60%))

Live model schema & pricing: `https://reapi.ai/models/claude-sonnet-5-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md` · Live interactive preview: `https://reapi.ai/skills/sonnet-5-6-ui-motion-reel`

## When to Use

Designing interactive above-the-fold product previews, changelog reveal reels, and developer landing sections with fast iteration using Claude Sonnet 5.6.

## Execution Workflow

1. Call `claude-sonnet-5-6` via `POST https://api.reapi.ai/v1/messages` ($0.80 input / $4.00 output per 1M tokens — 60% below Anthropic list rates).
2. Choreograph a 3-phase UI reveal: simulated cursor focus → realistic prompt typing → live streaming response with real-time token & USD telemetry.
3. Add playback speed controls (`0.6x / 1x / 1.6x`) and a Replay button so developers and buyers can inspect the interaction at their own pace.
4. Respect `prefers-reduced-motion` and keep zero layout shift (`CLS = 0.00`).

## Reference Pattern

```bash
python3 scripts/reapi.py messages \
  --model claude-sonnet-5-6 \
  --prompt "Create an interactive SaaS product reveal component with animated cursor choreography, streaming code output, and 0.6x/1x/1.6x speed controls."
```

## Verification Checklist

- Simulated cursor, streaming code pane, and token/cost telemetry update smoothly with zero layout shift.
- Replay and speed controls reset cleanly without overlapping timers.
