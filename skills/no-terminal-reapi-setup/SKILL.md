---
name: no-terminal-reapi-setup
description: "Paste one plain-English prompt into Claude Code, Cursor, Codex, or Antigravity to safely create .env, guard .gitignore, and verify live api.reapi.ai access without touching terminal commands."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Zero-Terminal One-Prompt reAPI Setup

Paste one plain-English prompt into Claude Code, Cursor, Codex, or Antigravity to safely create .env, guard .gitignore, and verify live api.reapi.ai access without touching terminal commands.

- **Category**: `core`
- **Primary Models / Stack**: `134+ live models`, `MCP /api/mcp`
- **Interface**: `https://api.reapi.ai/v1/*`

Live model schema & pricing: `https://reapi.ai/models/claude-opus-5-6/llms.txt`

## Deliverable & Cost Profile

- **Output**: Ready .env + .gitignore + live price sheet
- **Typical reAPI Cost**: $0 setup · pay-as-you-go credits
- **Visual Showcase**: `https://reapi.ai/skills/no-terminal-reapi-setup`

## When to Use

Designers, founders, and makers want to connect their AI coding assistant to api.reapi.ai in 30 seconds without memorizing shell flags or SDK boilerplate.

## Execution Workflow

1. Check whether `.env` and `.gitignore` exist in the current workspace; never overwrite existing keys.
2. Add `.env` and `.env.local` to `.gitignore` first so secrets are never accidentally committed.
3. Create or append `REAPI_API_KEY=PASTE_YOUR_KEY_HERE` and `REAPI_BASE_URL=https://api.reapi.ai` to `.env`, then instruct the user to paste their key from `https://reapi.ai/settings/apikeys` directly into `.env` (never into chat).
4. Fetch `https://reapi.ai/model-prices.md` (zero auth, $0 spend) and summarize 3 recommended models for the user's goal.

## Reference Pattern

```text
Paste into Claude Code / Cursor / Codex:
Set up reAPI (https://api.reapi.ai) for this project: add .env to .gitignore,
create .env with REAPI_API_KEY=PASTE_YOUR_KEY_HERE, and show me live prices
from https://reapi.ai/model-prices.md for Nano Banana 3 and Seedance 2.6.
```

## Verification Checklist

- `.env` is confirmed in `.gitignore` before any key is written.
- No real API key is printed in terminal logs or chat transcripts.
