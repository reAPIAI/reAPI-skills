---
name: reapi-batch-runner
description: "Submit, throttle, poll, and archive multi-item image, video, audio, or text batches on https://api.reapi.ai with crash-safe local ledger recovery and budget caps."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI Async Batch Job Runner

Submit, throttle, poll, and archive multi-item image, video, audio, or text batches on `https://api.reapi.ai` with a crash-safe local ledger and strict budget caps.

- **Category**: `core`
- **Primary Models / Stack**: `134+ live models`
- **Interface**: `POST /v1/*/generations`

Live model schema & pricing: `https://reapi.ai/models/nano-banana-3/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

The user needs to process a list/CSV/JSONL of prompts or media URLs through `api.reapi.ai` reliably with explicit spend caps and safe restart recovery.

## Execution Workflow

1. Fetch live per-unit pricing from `https://reapi.ai/models/<slug>/llms.txt` and compute `item_count * unit_price`. Stop and confirm total USD spend before running.
2. Write each row as `state="submitting"` to a local JSONL ledger **before** calling `POST`, then immediately persist `task_id = resp.get("id")` as soon as any JSON body returns — including HTTP `503` uncertain-create responses (`code: 70002`), which include `id` and `error` without a `status` field.
3. Do **not** assume the gateway deduplicates retries by an `Idempotency-Key` header:
   - If a row already has a persisted `task_id`, resume polling `GET https://api.reapi.ai/v1/tasks/{id}` instead of issuing a second `POST`.
   - If a transport timeout occurs with **no** `task_id` returned, mark the row `state="needs_reconcile"` and pause for manual ledger check instead of blindly re-submitting.
4. Respect concurrency and the default 50 req/s rate limit (polling included); honor `Retry-After` on HTTP 429, download completed media locally (CDN retention is 30 days), and log `usage.credits` for failed rows (`0` = automatic refund).

## Reference Pattern

```python
# Persist task_id first — HTTP 503 (code 70002) returns `id` without `status`
task_id = resp.get("id")
if task_id:
    ledger_entry = {
        "row": idx,
        "task_id": task_id,
        "status": resp.get("status", "uncertain"),
    }
    append_jsonl("batch_ledger.jsonl", ledger_entry)
else:
    append_jsonl("batch_ledger.jsonl", {"row": idx, "status": "needs_reconcile"})
```

## Verification Checklist

- Persist `submitting` state before POST and persist `task_id` immediately even on HTTP 503 uncertain responses.
- Resume known `task_id` rows via `GET /v1/tasks/{id}` only; never blindly re-POST rows with uncertain transport outcomes.
- Abort remaining submissions if cumulative spend reaches the user's cap or HTTP 402 is returned.
