---
name: reapi-longform-essay
description: "Generate structured long-form outlines and research drafts using ai-essay-writer on POST https://api.reapi.ai/v1/essay or Claude Fable 5.2 on /v1/messages."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Structured Long-Form Draft Generator

Generate structured long-form outlines and research drafts using ai-essay-writer on POST https://api.reapi.ai/v1/essay or Claude Fable 5.2 on /v1/messages.

- **Category**: `content`
- **Primary Models / Stack**: `ai-essay-writer`, `claude-fable-5-2`
- **Interface**: `POST /v1/essay`

Live model schema & pricing: `https://reapi.ai/models/ai-essay-writer/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Drafting structured long-form explainers, whitepapers, or reports backed by verified outline points.

## Execution Workflow

1. Lock thesis, audience, verified facts/citations, and section outline BEFORE generating prose.
2. Check live pricing on `https://reapi.ai/models/ai-essay-writer/llms.txt` (or `claude-fable-5-2/llms.txt` for custom-prompted editorial writing) and confirm cost.
3. Submit via `POST https://api.reapi.ai/v1/essay` (async) or `POST https://api.reapi.ai/v1/messages` (sync).
4. Fact-check every date, number, and citation in the resulting draft before publishing.

## Reference Pattern

```bash
curl -s https://reapi.ai/models/ai-essay-writer/llms.txt
```

## Verification Checklist

- Zero fabricated citations, benchmarks, or quotes.
- Clear argument progression with concrete evidence.
