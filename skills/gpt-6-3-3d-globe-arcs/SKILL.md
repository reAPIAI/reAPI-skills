---
name: gpt-6-3-3d-globe-arcs
description: "Build a 60fps interactive 3D dotted globe with animated great-circle geodesic network arcs, drag-to-orbit rotation, 3 editorial themes, and 1-click PNG / Embed export using GPT-6.3 Astra on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# GPT-6.3 3D Interactive Globe & Live Network Arcs

Build a 60fps interactive 3D dotted globe with animated great-circle geodesic network arcs, drag-to-orbit rotation, 3 editorial themes, and 1-click PNG / Embed export using GPT-6.3 Astra on api.reapi.ai.

- **Category**: `frontend`
- **Primary Models / Stack**: `gpt-6.3-astra`, `HTML5 3D Canvas`
- **Interface**: `POST /v1/chat/completions`
- **Deliverable**: Interactive 3D globe + PNG / Embed export (~$0.04–$0.10 via gpt-6.3-astra)

Live model schema & pricing: `https://reapi.ai/models/gpt-6-3-astra/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md` · Live interactive preview: `https://reapi.ai/skills/gpt-6-3-3d-globe-arcs`

## When to Use

Designing SaaS infrastructure sections, global API latency pages, or developer landing heroes that convert with tactile 3D geospatial motion.

## Execution Workflow

1. Check live `gpt-6.3-astra` pricing at `https://reapi.ai/models/gpt-6-3-astra/llms.txt` (25% below OpenAI official list rates).
2. Generate a Fibonacci-sphere point cloud + great-circle arc interpolation with depth-based occlusion and moving telemetry pulses.
3. Expose drag-to-spin camera controls, theme presets (`Editorial Paper`, `Cobalt Radar`, `Night Ops`), and 1-click PNG / iframe embed export.
4. Verify 60fps frame pacing and crisp DPR scaling with zero external WebGL/Three.js CDN risk.

## Reference Pattern

```bash
python3 scripts/reapi.py chat \
  --model gpt-6.3-astra \
  --prompt "Build a self-contained 60fps 3D Fibonacci-sphere globe with animated geodesic routing arcs across 7 global edge regions, drag-to-spin controls, and PNG export."
```

## Verification Checklist

- Fibonacci sphere dots occlude back-facing points smoothly without z-fighting.
- Download PNG and Copy Embed actions work immediately in browser.
