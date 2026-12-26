---
name: reapi-batch-runner
description: "Submit, throttle, poll, and archive multi-item image, video, audio, or text batches on https://api.reapi.ai with idempotency keys and budget caps."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI Async Batch Job Runner

Submit, throttle, poll, and archive multi-item image, video, audio, or text batches on https://api.reapi.ai with idempotency keys and budget caps.

- **Category**: `core`
- **Primary Models / Stack**: `134+ live models`
- **Interface**: `POST /v1/*/generations`

Live model schema & pricing: `https://reapi.ai/models/nano-banana-3/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

The user needs to process a list/CSV/JSONL of prompts or media URLs through `api.reapi.ai` reliably without duplicate charges or rate-limit errors.

## Execution Workflow

1. Fetch live per-unit pricing from `https://reapi.ai/models/<slug>/llms.txt` and compute `item_count * unit_price`. Stop and confirm total USD spend before running.
2. Assign a deterministic `Idempotency-Key` per row (e.g., `sha256(job_id + row_index)`) and persist submitted `task_id` values to a local JSONL ledger immediately after POST.
3. Respect concurrency and the default 50 req/s rate limit (polling included); honor `Retry-After` on HTTP 429.
4. Poll `GET https://api.reapi.ai/v1/tasks/{id}` every 2–5s, download completed media locally (CDN retention is 30 days), and log `usage.credits` for failed rows (`0` = automatic refund).

## Reference Pattern

```python
# Persist task_id immediately so restarts resume polling instead of double-billing
ledger_entry = {"row": idx, "task_id": resp["id"], "status": resp["status"]}
```

## Verification Checklist

- Never re-POST a row that already has a recorded `task_id` unless the previous task reached `failed`.
- Abort remaining submissions if cumulative spend reaches the user's cap or HTTP 402 is returned.
- Verify every downloaded output file is non-empty and matches the expected MIME type.
