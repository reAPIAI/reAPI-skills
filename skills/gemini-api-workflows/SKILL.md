---
name: gemini-api-workflows
description: "Call Google Gemini Helium, Gemini 4 Neon, Hydrogen, Carbon, and Argon via https://api.reapi.ai at 50% below official list rates using OpenAI or native generateContent formats."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Gemini 4 & Helium API Workflows

Call Google Gemini Helium, Gemini 4 Neon, Hydrogen, Carbon, and Argon via https://api.reapi.ai at 50% below official list rates using OpenAI or native generateContent formats.

- **Category**: `llm`
- **Primary Models / Stack**: `gemini-helium`, `gemini-4-neon`, `gemini-4-hydrogen`, `gemini-4-carbon`
- **Interface**: `POST /v1/chat/completions`

Live model schema & pricing: `https://reapi.ai/models/gemini-helium/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Building multimodal, long-context, or high-throughput Gemini integrations routed through `https://api.reapi.ai`.

## Execution Workflow

1. Check live Gemini family pricing on `https://reapi.ai/model-prices.md` and inspect `https://reapi.ai/models/gemini-helium/llms.txt`.
2. Select the right tier: `gemini-helium` or `gemini-4-hydrogen` ($0.75/$3.75 per 1M, -50%) for balanced workloads; `gemini-4-neon` or `gemini-4-carbon` for complex reasoning.
3. Use `POST https://api.reapi.ai/v1/chat/completions` with the OpenAI SDK (`base_url='https://api.reapi.ai/v1'`) or native `POST https://api.reapi.ai/v1beta/models/{model}:generateContent`.
4. Set explicit `max_tokens`, timeouts, and structured JSON output schemas where downstream parsers consume the response.

## Reference Pattern

```ts
import OpenAI from 'openai';

const client = new OpenAI({
  baseURL: 'https://api.reapi.ai/v1',
  apiKey: process.env.REAPI_API_KEY,
});

const res = await client.chat.completions.create({
  model: 'gemini-helium',
  messages: [{ role: 'user', content: 'Extract key API changes from this diff.' }],
});
```

## Verification Checklist

- Verify live model ID from `/models/<slug>/llms.txt` before hardcoding.
- Keep `REAPI_API_KEY` server-side only; never expose keys in browser bundles.
- Log token usage and compare against official rates to confirm the 50% discount.
