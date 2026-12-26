---
name: multi-agent-orchestration
description: "Split complex engineering, audit, or research tasks into isolated parallel subagent slices with explicit ownership, contracts, and merge verification."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Parallel Subagent & Task Decomposition

Split complex engineering, audit, or research tasks into isolated parallel subagent slices with explicit ownership, contracts, and merge verification.

- **Category**: `llm`
- **Primary Models / Stack**: `claude-opus-5-6`, `claude-sonnet-5-6`, `gpt-6.3-astra`
- **Interface**: `POST /v1/messages`

Live model schema & pricing: `https://reapi.ai/models/claude-opus-5-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

A task spans multiple independent modules, review angles, or data slices where sequential work would bloat context or stall progress.

## Execution Workflow

1. Verify tasks are truly independent (disjoint files or read-only review angles) before fanning out; never assign two writers to the same file.
2. Give each worker a self-contained brief: exact file paths, explicit acceptance criteria, output schema, and what NOT to touch.
3. Route heavy synthesis/architecture to `claude-opus-5-6` or `gpt-6.3-astra` and high-volume classification/scanning to `claude-haiku-5-5` or `deepseek-v4.1-flash-1214` via `api.reapi.ai`.
4. Cross-check worker outputs against actual code/commands before merging or reporting conclusions.

## Reference Pattern

```text
Coordinator (Opus 5.6)
 ├── Worker A: Read-only SQL & index audit -> JSON findings
 ├── Worker B: Read-only auth & CSRF audit -> JSON findings
 └── Worker C: Read-only bundle & LCP audit -> JSON findings
```

## Verification Checklist

- Zero overlapping write ownership across parallel workers.
- Coordinator verifies every high-severity claim directly against code or live output.
