---
name: reapi-humanizer-polish
description: "Rewrite stiff AI-sounding drafts into natural, direct human prose using the reAPI Humanizer endpoint (POST https://api.reapi.ai/v1/humanize) plus editorial de-cliché rules."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# AI Draft Humanizer & Anti-Slop Polisher

Rewrite stiff AI-sounding drafts into natural, direct human prose using the reAPI Humanizer endpoint (POST https://api.reapi.ai/v1/humanize) plus editorial de-cliché rules.

- **Category**: `content`
- **Primary Models / Stack**: `humanize`
- **Interface**: `POST /v1/humanize`

Live model schema & pricing: `https://reapi.ai/models/humanize/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Editing blog posts, landing pages, or emails that read overly promotional, repetitive, or unmistakably AI-generated.

## Execution Workflow

1. Strip telltale AI crutches first: 'delve', 'tapestry', 'game-changer', 'in today's fast-paced world', excessive em-dashes, and artificial rule-of-three padding.
2. Replace vague abstractions with concrete numbers, dates, commands, and specific trade-offs.
3. When the user wants API-driven rewriting, fetch live cost from `https://reapi.ai/models/humanize/llms.txt` ($0.894/1,000 words), confirm spend, submit to `POST https://api.reapi.ai/v1/humanize`, and poll `GET /v1/tasks/{id}`.
4. Verify every technical term, code block, URL, and figure remained intact after polishing.

## Reference Pattern

```json
{
  "model": "humanize",
  "content": "Paste your draft paragraph here (at least 50 characters required for validation).",
  "readability": "University",
  "purpose": "General Writing"
}
```

## Verification Checklist

- Zero factual numbers, model names, or URLs altered during rewrite.
- Sentence rhythm varies naturally without buzzword filler.
