---
name: openai-responses-migration
description: "Migrate existing OpenAI SDK apps to GPT-6.3 Astra, GPT-6.2 Sol, and GPT-6.1 Terra on https://api.reapi.ai/v1 at 25% below OpenAI list prices."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# OpenAI GPT-6.x Gateway Migration

Migrate existing OpenAI SDK apps to GPT-6.3 Astra, GPT-6.2 Sol, and GPT-6.1 Terra on https://api.reapi.ai/v1 at 25% below OpenAI list prices.

- **Category**: `llm`
- **Primary Models / Stack**: `gpt-6.3-astra`, `gpt-6.2-sol`, `gpt-6.1-terra`
- **Interface**: `POST /v1/chat/completions`

Live model schema & pricing: `https://reapi.ai/models/gpt-6-3-astra/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Migrating an OpenAI-SDK codebase to `https://api.reapi.ai/v1` while preserving streaming, function calling, and strict JSON outputs.

## Execution Workflow

1. Locate every `new OpenAI(...)` / `OpenAI(...)` instantiation in the codebase and centralize `baseURL` (`https://api.reapi.ai/v1`) and `apiKey` (`REAPI_API_KEY`).
2. Check live pricing and `>200K` long-context tiers at `https://reapi.ai/models/gpt-6-3-astra/llms.txt`.
3. Audit tool definitions, `response_format`, and streaming handlers so behavior stays identical after switching `baseURL`.
4. Add an explicit `timeout` and `maxRetries: 0` on non-idempotent workflows so transient network hiccups do not double-bill.

## Reference Pattern

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.reapi.ai/v1",
    api_key=os.environ["REAPI_API_KEY"],
    max_retries=0,
)
```

## Verification Checklist

- Zero hardcoded OpenAI keys remain in `.env.example` or config defaults.
- Streaming SSE chunks and tool-call deltas parse identically.
- Fallback model (e.g., `claude-sonnet-5-6` or `gemini-helium`) can be switched via env var without code changes.
