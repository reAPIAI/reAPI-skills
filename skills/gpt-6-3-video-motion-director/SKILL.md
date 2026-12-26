---
name: gpt-6-3-video-motion-director
description: "Direct deterministic 60fps motion-graphics films and hybrid AI video pipelines combining GPT-6.3 Astra code choreography, Seedance 2.6 photoreal B-roll, and Suno V6.1 music on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# GPT-6.3 Astra Code-to-Video & Motion Director

Direct deterministic 60fps motion-graphics films and hybrid AI video pipelines combining GPT-6.3 Astra code choreography, Seedance 2.6 photoreal B-roll, and Suno V6.1 music on api.reapi.ai.

- **Category**: `video`
- **Primary Models / Stack**: `gpt-6.3-astra`, `seedance-2-6`, `kling-4-5-preview`, `suno-music (V6_1)`
- **Interface**: `POST /v1/videos/generations`
- **Deliverable**: 60fps scrubbable motion reel + B-roll pipeline ($0 code motion · ~$0.25–$0.84 w/ Seedance)

Live model schema & pricing: `https://reapi.ai/models/gpt-6-3-astra/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md` · Live interactive preview: `https://reapi.ai/skills/gpt-6-3-video-motion-director`

## When to Use

Creating product launch films, developer explainers, and data-driven motion graphics where crisp typography and deterministic timing matter as much as photoreal video clips.

## Execution Workflow

1. Author a timed beat sheet (00:00 Hook → 00:02 Architecture Stack → 00:05 Benchmark Proof → 00:07 Brand Lockup) using `gpt-6.3-astra` with explicit cubic-bezier / exponential easing.
2. Render every frame deterministically from timestamp `t` so browser previews and headless FFmpeg MP4 renders match frame-for-frame at 60fps.
3. Generate photoreal insert shots via `seedance-2-6` or `kling-4-5-preview` (`POST /v1/videos/generations`) and beat-matched instrumental BGM via `suno-music` (`V6_1`).
4. Confirm per-second video cost from `https://reapi.ai/model-prices.md` before submitting paid generation tasks.

## Reference Pattern

```bash
# 1. Script + 60fps motion choreography with GPT-6.3 Astra
python3 scripts/reapi.py chat --model gpt-6.3-astra \
  --prompt "Generate a 4-beat 60fps HTML5 Canvas motion director timeline with scrub bar and Seedance 2.6 shot JSON."

# 2. Render photoreal B-roll beat via Seedance 2.6 on api.reapi.ai
python3 scripts/reapi.py submit videos --wait --json '{
  "model": "seedance-2-6-flash",
  "prompt": "Clean macro tracking shot of anodized aluminum compute modules on warm oak desk, crisp north daylight, no text",
  "size": "16:9", "resolution": "720p", "duration": 5, "generate_audio": false
}'
```

## Verification Checklist

- Timeline scrub bar seeks deterministically to any frame from 00:00.00 to 00:09.00.
- Hybrid Seedance 2.6 / Suno V6.1 budgets are verified via `llms.txt` before execution.
