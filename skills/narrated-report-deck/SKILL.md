---
name: narrated-report-deck
description: "Transform a memo, quarterly report, or research paper into a keyboard-navigable 16:9 HTML slide deck with custom api.reapi.ai editorial illustrations and optional MiniMax Speech 2.8 narration."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Narrated HTML Slide Deck & Auto-Voiceover

Transform a memo, quarterly report, or research paper into a keyboard-navigable 16:9 HTML slide deck with custom api.reapi.ai editorial illustrations and optional MiniMax Speech 2.8 narration.

- **Category**: `content`
- **Primary Models / Stack**: `claude-sonnet-5-6`, `nano-banana-3`, `speech-2.8-hd`
- **Interface**: `POST /v1/messages`

Live model schema & pricing: `https://reapi.ai/models/minimax-speech-2-8/llms.txt`

## Deliverable & Cost Profile

- **Output**: Interactive 16:9 HTML slide deck + TTS audio + PDF
- **Typical reAPI Cost**: ~$0.12–$0.30 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/narrated-report-deck`

## When to Use

Sharing quarterly reviews, board updates, or technical research asynchronously where readers can either click through slides or press Play to listen.

## Execution Workflow

1. Distill the source report via `claude-sonnet-5-6` into 8–12 slides following the **one-claim-per-slide** rule (1 sharp takeaway headline + 1 visual chart/table/diagram + <= 35 body words).
2. Generate 2–4 bespoke editorial spot illustrations via `nano-banana-3` matching the deck's archival paper or dark obsidian theme.
3. Build a single self-contained 16:9 HTML deck with arrow-key navigation, slide progress bar, presenter notes (`N` key), and print-to-PDF `@page` CSS.
4. Optionally synthesize per-slide narration MP3s with `speech-2.8-hd` and wire a Play/Pause audio bar so stakeholders can watch hands-free.

## Reference Pattern

```css
@media print {
  .slide { page-break-after: always; width: 100vw; height: 100vh; }
}
```

## Verification Checklist

- Every slide fits cleanly inside 16:9 (`1280x720`) with zero vertical scrollbars.
- Keyboard arrows, progress counter, and PDF print export all verified.
