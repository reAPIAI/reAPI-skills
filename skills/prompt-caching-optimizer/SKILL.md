---
name: prompt-caching-optimizer
description: "Restructure system prompts, tool schemas, and RAG context prefixes to maximize prompt-cache read hits ($0.04-$0.08/1M on Claude 5.6 via api.reapi.ai)."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Prompt Cache Architecture & Break-Even

Restructure system prompts, tool schemas, and RAG context prefixes to maximize prompt-cache read hits ($0.04-$0.08/1M on Claude 5.6 via api.reapi.ai).

- **Category**: `llm`
- **Primary Models / Stack**: `claude-opus-5-6`, `claude-sonnet-5-6`, `gpt-6.3-astra`, `gemini-helium`
- **Interface**: `POST /v1/messages`

Live model schema & pricing: `https://reapi.ai/models/claude-opus-5-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

An LLM app sends large repeated system prompts, codebase context, or tool definitions across turns and wants to cut input bills by 60–90%.

## Execution Workflow

1. Audit the exact byte-for-byte prefix order: move volatile fields (timestamps, request IDs, user profile snippets) to the END of the prompt, never the top.
2. Order prompt blocks from most static to most dynamic: `tools` → `system instructions` → `shared reference docs` → `conversation history` → `current user turn`.
3. On Anthropic `/v1/messages` (`https://api.reapi.ai/v1/messages`), place `cache_control: {"type": "ephemeral"}` on the stable boundary block.
4. Compute break-even calls per TTL window using live rates from `https://reapi.ai/model-prices.md` and log `cache_read_input_tokens` vs `input_tokens` in production telemetry.

## Reference Pattern

```json
{
  "model": "claude-sonnet-5-6",
  "max_tokens": 1024,
  "system": [
    {
      "type": "text",
      "text": "<stable 8,000-token system prompt and coding handbook>",
      "cache_control": { "type": "ephemeral" }
    }
  ],
  "messages": [{ "role": "user", "content": "Review PR #412." }]
}
```

## Verification Checklist

- No dynamic `Date.now()` or random UUID inside cached prefix blocks.
- Tool schema key ordering is deterministic across requests.
- Observed `cache_read_input_tokens` rises after turn 1 in live logs.
