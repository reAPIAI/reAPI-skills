---
name: editorial-saas-landing-kit
description: "Build distinctive, museum-grade SaaS landing pages (Mint Noir dark editorial or Warm Archival Paper light editorial) paired with custom art-directed api.reapi.ai hero visuals."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Editorial Noir & Warm-Paper SaaS Site Kit

Build distinctive, museum-grade SaaS landing pages (Mint Noir dark editorial or Warm Archival Paper light editorial) paired with custom art-directed api.reapi.ai hero visuals.

- **Category**: `frontend`
- **Primary Models / Stack**: `claude-sonnet-5-6`, `flux-3.1-image`, `nano-banana-3`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/flux-3-1-image/llms.txt`

## Deliverable & Cost Profile

- **Output**: Production HTML/Next.js landing page + custom visuals
- **Typical reAPI Cost**: ~$0.12–$0.28 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/editorial-saas-landing-kit`

## When to Use

Launching a startup, developer product, or micro-SaaS that needs agency-grade visual authority on day one.

## Execution Workflow

1. Commit to ONE disciplined aesthetic polarity: either **Mint Noir** (deep ink `#0B0F0E`, crisp mint accent `#34D399`, hairline borders) OR **Warm Paper** (`#FAF9F5`, charcoal `#141413`, cobalt/terracotta accent) — never generic purple-indigo SaaS slop.
2. Generate 1 bespoke 16:9 hero artwork and 2–3 section visuals via `flux-3.1-image` or `nano-banana-3` matched to the exact background hex.
3. Pair an expressive display face with crisp tabular monospace metrics and generous section rhythm; show live interactive proof above the fold.
4. Verify desktop (`1440px`) and mobile (`375px`) screenshots with zero horizontal overflow and >= 4.5:1 text contrast.

## Reference Pattern

```css
/* Mint Noir Editorial Tokens */
:root {
  --surface: #0b0f0e;
  --panel: #121816;
  --ink: #f3f7f5;
  --accent: #34d399;
  --hairline: rgba(243, 247, 245, 0.12);
}
```

## Verification Checklist

- Zero cliché neon blobs, nested card-in-card boxes, or fake testimonial quotes.
- Hero headline, value prop, primary CTA, and visual proof fit cleanly above the 1280x800 fold.
