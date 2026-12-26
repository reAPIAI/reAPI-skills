---
name: reapi-llm-arena
description: "Run structured side-by-side LLM evaluations across Claude Opus 5.6, GPT-6.3 Astra, Gemini Helium, DeepSeek V4.1 Flash, and MiniMax M4 via https://api.reapi.ai using one REAPI_API_KEY, reporting latency, token usage, and exact USD cost per run."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI Multi-Model LLM Arena

Compare frontier and budget LLMs head-to-head on the exact same prompt, system instructions, and grading rubric using a single `REAPI_API_KEY` on `https://api.reapi.ai`.

## Default Candidate Matrix

Fetch live rates first from `https://reapi.ai/model-prices.md`.

| Tier | Wire ID | Endpoint | Auth Header |
| --- | --- | --- | --- |
| Frontier Reasoning | `claude-opus-5-6` | `POST https://api.reapi.ai/v1/messages` | `x-api-key` |
| Frontier Reasoning | `gpt-6.3-astra` | `POST https://api.reapi.ai/v1/chat/completions` | `Authorization: Bearer` |
| Balanced Mid-Tier | `claude-sonnet-5-6` | `POST https://api.reapi.ai/v1/messages` | `x-api-key` |
| Balanced Mid-Tier | `gemini-helium` | `POST https://api.reapi.ai/v1/chat/completions` | `Authorization: Bearer` |
| High-Throughput Budget | `deepseek-v4.1-flash-1214` | `POST https://api.reapi.ai/v1/chat/completions` | `Authorization: Bearer` |
| High-Throughput Budget | `MiniMax-M4` | `POST https://api.reapi.ai/v1/chat/completions` | `Authorization: Bearer` |

## Execution Procedure

1. **Lock the test case**: capture the user's exact prompt, optional system prompt, `max_tokens` cap (default `1024`), and explicit pass/fail grading criteria (e.g., valid JSON, passes unit test, SQL syntax, conciseness).
2. **Estimate cost before running**: fetch `https://reapi.ai/model-prices.md`, compute upper-bound spend across selected models, and get user confirmation before issuing paid calls.
3. **Run identical inputs**:
   - All models listed above work over `POST https://api.reapi.ai/v1/chat/completions` with `Authorization: Bearer $REAPI_API_KEY` for uniform timing and usage extraction (or use `/v1/messages` for native Anthropic prompt-cache tests).
   - Record wall-clock latency (`ms`), `prompt_tokens`, `completion_tokens`, and full output text for each model.
4. **Produce a decision table**:
   - Rank candidates by **pass rate first, then cost per passing output, then latency**.
   - Quote raw outputs or test verdicts verbatim — never invent benchmark scores.

## Minimal Runner Snippet (Python, Zero External Deps)

```python
import json, os, time, urllib.request

API_KEY = os.environ["REAPI_API_KEY"]
MODELS = ["claude-sonnet-5-6", "gpt-6.3-astra", "gemini-helium", "deepseek-v4.1-flash-1214"]
PROMPT = "Write a single Postgres query to find duplicate emails keeping the newest row."

for model in MODELS:
    t0 = time.perf_counter()
    req = urllib.request.Request(
        "https://api.reapi.ai/v1/chat/completions",
        data=json.dumps({
            "model": model,
            "max_tokens": 512,
            "temperature": 0,
            "messages": [{"role": "user", "content": PROMPT}],
        }).encode(),
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=120) as res:
        body = json.loads(res.read().decode())
    dt_ms = round((time.perf_counter() - t0) * 1000)
    usage = body.get("usage", {})
    print(f"=== {model} ({dt_ms} ms, usage={usage}) ===")
    print(body["choices"][0]["message"]["content"][:600], "\n")
```
