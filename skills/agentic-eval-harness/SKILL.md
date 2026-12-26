---
name: agentic-eval-harness
description: "Build deterministic evaluation suites (code graders, rubric judges, latency & cost tracking) to test prompts and model upgrades across api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Agentic Eval & Regression Harness

Build deterministic evaluation suites (code graders, rubric judges, latency & cost tracking) to test prompts and model upgrades across api.reapi.ai.

- **Category**: `llm`
- **Primary Models / Stack**: `claude-opus-5-6`, `claude-sonnet-5-6`, `gpt-6.3-astra`, `gemini-helium`
- **Interface**: `POST /v1/chat/completions`

Live model schema & pricing: `https://reapi.ai/models/claude-opus-5-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Changing prompts, system rules, or models and needing quantitative proof that quality improved without blowing up latency or cost.

## Execution Workflow

1. Curate 20–50 real production tasks (including past bugs and hard edge cases) in a versioned `evals/cases.jsonl` file.
2. Prefer deterministic graders first: JSON schema validation, SQL execution, unit tests, regex assertions, and exact citation checks. Reserve LLM-as-judge only for subjective criteria with a binary rubric.
3. Run every candidate model through `https://api.reapi.ai/v1/chat/completions` with `temperature: 0` and record pass rate, p50/p95 latency, and USD cost per passing task.
4. Fail CI if pass rate regresses or cost per passing task exceeds the agreed threshold.

## Reference Pattern

```json
{"id":"sql-01","input":"Top 5 users by spend last 30d","grader":"sqlite_exec","expected_rows":5}
```

## Verification Checklist

- Every failure case stores the full model output for human inspection.
- No eval case leaks real customer PII or production secrets.
- Report compares cost per *completed* task, not just per-token sticker price.
