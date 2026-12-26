---
name: editorial-pitch-deck
description: "Author a sharp 10–12 slide founder pitch deck in crisp 16:9 HTML/CSS with verified market/unit-economics tables, bold marker-highlight callouts, and bespoke api.reapi.ai visuals."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Visual-First Investor & Product Pitch Deck

Author a sharp 10–12 slide founder pitch deck in crisp 16:9 HTML/CSS with verified market/unit-economics tables, bold marker-highlight callouts, and bespoke api.reapi.ai visuals.

- **Category**: `content`
- **Primary Models / Stack**: `claude-opus-5-6`, `nano-banana-3`, `flux-3.1-image`
- **Interface**: `POST /v1/messages`

Live model schema & pricing: `https://reapi.ai/models/claude-opus-5-6/llms.txt`

## Deliverable & Cost Profile

- **Output**: 10–12 slide visual HTML pitch deck + PDF export
- **Typical reAPI Cost**: ~$0.15–$0.35 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/editorial-pitch-deck`

## When to Use

Founders preparing fundraising decks, customer executive briefings, or conference keynotes that need crisp clarity without PowerPoint bloat.

## Execution Workflow

1. Structure 10–12 crisp slides: Cover → Sharp Problem → Why Now → Product Proof → Business Model & Unit Economics → Traction → Moat → Competitive Matrix → Roadmap → Team → The Ask.
2. Stress-test every claim and financial figure with `claude-opus-5-6` so assumptions are explicit and defensible.
3. Design clean high-contrast slides (e.g., archival white `#FAF9F5`, deep ink `#111315`, vivid mint highlighter `#A7F3D0` emphasis bands) with bespoke 16:9 visuals from `flux-3.1-image` / `nano-banana-3`.
4. Verify every slide exports cleanly to a crisp 16:9 PDF via browser Print-to-PDF with zero clipped margins.

## Reference Pattern

```text
10-Slide Founder Arc:
01 Thesis Cover      06 Verified Traction
02 Costly Problem    07 Technical Moat
03 Why Now           08 Honest Landscape Matrix
04 Live Product      09 12-Month Milestones
05 Unit Economics    10 Team & Use of Funds
```

## Verification Checklist

- Every financial/traction figure states its date and source (zero invented TAM fluff).
- 16:9 viewport fit verified across all slides + clean PDF print export.
