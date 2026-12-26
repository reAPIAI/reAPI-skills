---
name: api-contract-designer
description: "Design clean, consistent HTTP APIs, pagination, error envelopes, idempotency headers, rate-limit headers, and OpenAPI 3.1 specs."
---

# REST & OpenAPI 3.1 Contract Designer

Design clean, consistent HTTP APIs, pagination, error envelopes, idempotency headers, rate-limit headers, and OpenAPI 3.1 specs.

- **Category**: `engineering`
- **Primary Models / Stack**: `OpenAPI 3.1`, `HTTP`
- **Interface**: `Local Repo`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Introducing new public API endpoints or reviewing API ergonomics before shipping.

## Execution Workflow

1. Use predictable resource nouns, standard HTTP verbs, and consistent error envelopes (`{"error": {"code", "message", "request_id"}}`).
2. Design cursor-based pagination for mutable lists (`limit`, `cursor`, `has_more`) instead of brittle offset pagination.
3. Support `Idempotency-Key` on state-creating POST endpoints and emit `Retry-After` on HTTP 429.
4. Keep OpenAPI spec generated from or tested against actual route validators so docs never drift.

## Reference Pattern

```json
{
  "error": {
    "code": "invalid_parameter",
    "message": "duration must be one of: 5, 10",
    "request_id": "req_01J..."
  }
}
```

## Verification Checklist

- Status codes follow HTTP semantics (`400`, `401`, `402`, `404`, `429`, `5xx`).
- Backward-incompatible breaking changes are avoided or versioned.
