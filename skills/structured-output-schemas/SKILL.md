---
name: structured-output-schemas
description: "Design bulletproof JSON Schemas, Zod/Pydantic validators, and retry-free extraction prompts for LLMs routed through https://api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Strict JSON & Tool Schema Designer

Design bulletproof JSON Schemas, Zod/Pydantic validators, and retry-free extraction prompts for LLMs routed through https://api.reapi.ai.

- **Category**: `llm`
- **Primary Models / Stack**: `claude-sonnet-5-6`, `gpt-6.3-astra`, `claude-haiku-5-5`, `deepseek-v4.1-flash-1214`
- **Interface**: `POST /v1/chat/completions`

Live model schema & pricing: `https://reapi.ai/models/claude-sonnet-5-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Downstream code parses LLM output into database rows, API calls, or UI components and cannot tolerate malformed JSON or hallucinated enum values.

## Execution Workflow

1. Define the narrowest possible contract: closed `enum` lists, explicit `nullable` fields (so the model returns `null` instead of guessing), and `additionalProperties: false`.
2. Keep nesting shallow (<= 3 levels) and put an optional `evidence` or `reasoning` field BEFORE the final classification field to improve accuracy.
3. Validate every response with Zod (TS) or Pydantic (Python) on the server; never trust raw `JSON.parse` without schema validation.
4. Benchmark extraction accuracy on 10 edge-case samples using `claude-haiku-5-5` or `deepseek-v4.1-flash-1214` before paying for a flagship model.

## Reference Pattern

```ts
import { z } from 'zod';

export const InvoiceSchema = z.object({
  vendor: z.string().min(1),
  currency: z.enum(['USD', 'EUR', 'GBP', 'JPY', 'CNY']),
  totalCents: z.number().int().nonnegative(),
  invoiceDate: z.string().regex(/^\d{4}-\d{2}-\d{2}$/).nullable(),
});
```

## Verification Checklist

- Missing fields map cleanly to `null` rather than invented placeholders.
- Schema validation failures emit structured diagnostics with raw output length.
- Unit tests cover empty inputs, currency edge cases, and partial documents.
