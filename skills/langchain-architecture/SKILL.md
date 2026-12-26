---
name: langchain-architecture
description: "Structure reliable LangChain / LangGraph stateful workflows using https://api.reapi.ai/v1 as the unified LLM backend with bounded retries and checkpointing."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# LangChain & LangGraph Production Patterns

Structure reliable LangChain / LangGraph stateful workflows using https://api.reapi.ai/v1 as the unified LLM backend with bounded retries and checkpointing.

- **Category**: `llm`
- **Primary Models / Stack**: `claude-sonnet-5-6`, `gpt-6.3-astra`, `deepseek-v4.1-flash-1214`
- **Interface**: `POST /v1/chat/completions`

Live model schema & pricing: `https://reapi.ai/models/claude-sonnet-5-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Building or debugging multi-step agent graphs where loops, tool errors, or unbounded token growth cause timeouts or runaway bills.

## Execution Workflow

1. Point `ChatOpenAI(base_url='https://api.reapi.ai/v1', api_key=...)` or `ChatAnthropic(anthropic_api_url='https://api.reapi.ai', ...)` to a single gateway.
2. Keep graph state explicit, typed, and serializable (TypedDict / Pydantic) with a strict `recursion_limit` and per-run token budget.
3. Separate deterministic nodes (DB reads, HTTP calls, validation) from LLM nodes so retries never re-run expensive LLM steps unnecessarily.
4. Add structured error edges instead of letting tool exceptions crash the entire run.

## Reference Pattern

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="claude-sonnet-5-6",
    base_url="https://api.reapi.ai/v1",
    api_key=os.environ["REAPI_API_KEY"],
    max_retries=1,
    timeout=60,
)
```

## Verification Checklist

- Every loop node has an explicit max-iteration guard.
- State transitions are unit-tested with mocked LLM responses.
- No hidden chains hide prompt templates or token counts.
