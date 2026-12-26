---
name: reapi-claude-router
description: "Configure Claude Code, Anthropic SDK, OpenAI SDK, or Cursor to call Claude Opus 5.6, Sonnet 5.6, Haiku 5.5, and Fable 5.2 via https://api.reapi.ai/v1/messages at 60% below Anthropic official list prices with prompt caching preserved."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI Claude Native Router

Route Claude 5.6, 5.5, and Fable workloads through `https://api.reapi.ai` using the native Anthropic Messages contract (`/v1/messages`) or OpenAI Chat Completions (`/v1/chat/completions`) at 60% below Anthropic list rates.

## Verified Live Rates & Wire IDs

Always confirm current pricing before estimating spend: `curl -s https://reapi.ai/models/claude-opus-5-6/llms.txt`.

| Model | Wire ID | Native Endpoint | Highlights |
| --- | --- | --- | --- |
| Claude Opus 5.6 | `claude-opus-5-6` | `POST https://api.reapi.ai/v1/messages` | Deep architecture, refactoring, hard bugs |
| Claude Sonnet 5.6 | `claude-sonnet-5-6` | `POST https://api.reapi.ai/v1/messages` | Daily engineering, PR reviews, agent loops |
| Claude Haiku 5.5 | `claude-haiku-5-5` | `POST https://api.reapi.ai/v1/messages` | Fast classification, extraction, sub-tasks |
| Claude Fable 5.2 | `claude-fable-5-2` | `POST https://api.reapi.ai/v1/messages` | Long-form writing & high-context reasoning |

## Setup Recipes

### 1. Claude Code CLI (Environment Variables)

```bash
export ANTHROPIC_BASE_URL="https://api.reapi.ai"
export ANTHROPIC_API_KEY="$REAPI_API_KEY"
```

Do **not** append `/v1` to `ANTHROPIC_BASE_URL` — Anthropic SDKs and Claude Code append `/v1/messages` automatically.

### 2. Official Anthropic Python / TypeScript SDK

```python
import os
import anthropic

client = anthropic.Anthropic(
    base_url="https://api.reapi.ai",
    api_key=os.environ["REAPI_API_KEY"],
    max_retries=0,
)

msg = client.messages.create(
    model="claude-sonnet-5-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Review this migration for table locks."}],
)
print(msg.content[0].text)
```

### 3. OpenAI-Compatible Clients (Cursor, Cline, OpenAI SDK)

- Base URL: `https://api.reapi.ai/v1`
- API Key: `$REAPI_API_KEY`
- Model ID: `claude-sonnet-5-6` or `claude-opus-5-6`

### 4. Raw `curl` Smoke Test

```bash
curl -sS --no-buffer https://api.reapi.ai/v1/messages \
  -H "x-api-key: $REAPI_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-haiku-5-5",
    "max_tokens": 64,
    "messages": [{"role": "user", "content": "Reply with OK."}]
  }'
```

## Workflow Guardrails

1. Inspect the user's existing config file or `.env` before editing; keep secrets out of source control and chat logs.
2. When migrating an existing Anthropic app, only change `base_url` / `api_key` and model wire IDs — preserve prompt caching (`cache_control: {"type": "ephemeral"}`) and tool definitions.
3. Verify connectivity with one bounded low-token call on `claude-haiku-5-5` only after the user confirms they want a live test.
