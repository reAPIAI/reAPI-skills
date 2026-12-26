---
name: gpt-6-3-3d-product-stage
description: "Generate interactive 3D product configurators with exploded-view CAD assembly sliders, camera pitch controls, and live enclosure finish switching using GPT-6.3 Astra on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# GPT-6.3 3D Hardware & Product Configurator

Generate interactive 3D product configurators with exploded-view CAD assembly sliders, camera pitch controls, and live enclosure finish switching using GPT-6.3 Astra on api.reapi.ai.

- **Category**: `frontend`
- **Primary Models / Stack**: `gpt-6.3-astra`, `nano-banana-3`, `HTML5 3D Canvas`
- **Interface**: `POST /v1/chat/completions`
- **Deliverable**: Interactive 3D exploded-view product stage (~$0.05–$0.14 via gpt-6.3-astra)

Live model schema & pricing: `https://reapi.ai/models/gpt-6-3-astra/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md` · Live interactive preview: `https://reapi.ai/skills/gpt-6-3-3d-product-stage`

## When to Use

Launching physical hardware, developer devices, or flagship SaaS hero sections that convert better with hands-on 3D inspection instead of static mockups.

## Execution Workflow

1. Define the physical assembly stack (base chassis, internal core, accent ring, optical glass cap) with explicit layer heights and callout labels.
2. Call `gpt-6.3-astra` via `POST https://api.reapi.ai/v1/chat/completions` (`reasoning_effort: high`) to implement deterministic perspective ellipse geometry, exploded-view interpolation, and synchronized specular lighting.
3. Bind finish presets (`Ceramic`, `Cobalt`, `Titanium`, `Obsidian`) and smooth drag-to-orbit yaw so visitors can inspect every material angle.
4. Optional: pair with `nano-banana-3` (`POST /v1/images/generations`) for hero packaging photography sharing the exact enclosure palette.

## Reference Pattern

```bash
python3 scripts/reapi.py chat \
  --model gpt-6.3-astra \
  --prompt "Build an interactive 3D exploded-view hardware configurator with 4 CAD layers, pitch slider, and 4 anodized finish swatches."
```

## Verification Checklist

- Exploded-view slider cleanly interpolates all 4 layers with callout lines and alignment axis.
- Works responsively on desktop and mobile viewports with zero horizontal overflow.
