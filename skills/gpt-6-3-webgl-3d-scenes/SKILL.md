---
name: gpt-6-3-webgl-3d-scenes
description: "Use GPT-6.3 Astra on api.reapi.ai to generate interactive 3D procedural meshes, Phong/Fresnel lighting, orbit cameras, and WebGL/Canvas product stages with zero heavy CDN dependencies."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# GPT-6.3 Astra Interactive 3D & WebGL Scene Builder

Use GPT-6.3 Astra on api.reapi.ai to generate interactive 3D procedural meshes, Phong/Fresnel lighting, orbit cameras, and WebGL/Canvas product stages with zero heavy CDN dependencies.

- **Category**: `frontend`
- **Primary Models / Stack**: `gpt-6.3-astra`, `WebGL / HTML5 3D Canvas`
- **Interface**: `POST /v1/chat/completions`
- **Deliverable**: Interactive 60fps 3D mesh & shader stage (HTML) (~$0.04–$0.12 via gpt-6.3-astra)

Live model schema & pricing: `https://reapi.ai/models/gpt-6-3-astra/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md` · Live interactive preview: `https://reapi.ai/skills/gpt-6-3-webgl-3d-scenes`

## When to Use

Building interactive 3D hero scenes, procedural geometry showcases, or hardware/product visualizations powered by GPT-6.3 Astra's strong spatial math and shader reasoning.

## Execution Workflow

1. Fetch live rates and parameters from `https://reapi.ai/models/gpt-6-3-astra/llms.txt` before running multi-iteration generation (25% below OpenAI list rates on `api.reapi.ai`).
2. Specify exact geometry math (parametric torus knot, geodesic subdivision, or extruded CAD layers), camera projection FOV, z-sorting / backface culling, and dual directional + Fresnel rim lighting.
3. Keep interactive scenes self-contained with DPR-aware canvas scaling, pointer-drag orbit controls, and clean material presets so pages load under 50 KB with zero third-party CDN failure.
4. Verify frame rate (60fps), mobile touch drag (`touch-action: none`), and zero compositor freezes across Chromium and Safari.

## Reference Pattern

```bash
curl -sS https://api.reapi.ai/v1/chat/completions \
  -H "Authorization: Bearer $REAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-6.3-astra",
    "reasoning_effort": "high",
    "messages": [
      {"role": "system", "content": "Output a single self-contained HTML5 3D interactive scene with Phong + Fresnel lighting and drag-to-orbit camera."},
      {"role": "user", "content": "Create a 3D procedural torus knot stage with Cobalt Glass, Warm Ceramic, and Blueprint Wire material toggles."}
    ]
  }'
```

## Verification Checklist

- Canvas renders cleanly at 2x Retina DPR with zero clipping or external CDN breakage.
- Pointer drag smoothly orbits the 3D scene and material/shape toggles respond immediately.
