---
name: ui-mockup-prototyper
description: "Generate section-by-section UI design references and device mockups via GPT Image 2.6 and Seedream 5.5 on https://api.reapi.ai before writing frontend code."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# High-Fidelity Web & App UI Concept Generator

Generate section-by-section UI design references and device mockups via GPT Image 2.6 and Seedream 5.5 on https://api.reapi.ai before writing frontend code.

- **Category**: `image`
- **Primary Models / Stack**: `gpt-image-2.6-flare-official`, `doubao-seedream-5-5`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/gpt-image-2-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Exploring visual directions for a new landing page, dashboard, or mobile screen before coding.

## Execution Workflow

1. Generate ONE focused horizontal frame per section (hero, workbench, feature grid, mobile flow) rather than cramming a whole long page into one unreadable image.
2. Specify exact surface hex tones, typography pairing (e.g., editorial serif headline + monospace numbers), and layout asymmetry.
3. Submit via `POST https://api.reapi.ai/v1/images/generations` using `gpt-image-2.6-flare-official` (best UI layout adherence) after confirming cost.
4. Translate approved concepts into real semantic HTML/Tailwind components with real data — never screenshot text into production.

## Reference Pattern

```json
{
  "model": "gpt-image-2.6-flare-official",
  "prompt": "Clean editorial light-mode developer API pricing workbench UI on warm off-white #FAF9F5 paper surface, crisp hairline borders, serif heading, monospace tabular price columns, emerald discount badges, desktop 16:9 viewport",
  "size": "16:9"
}
```

## Verification Checklist

- One clear section per generated comp for readability.
- Consistent color palette across all generated screens.
