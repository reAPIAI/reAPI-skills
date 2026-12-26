---
name: reapi-ai-content-detector
description: "Score long-form copy for AI-generation probability via POST https://api.reapi.ai/v1/detect (ai-text-detector, $0.089/1,000 words) and flag overly formulaic sections."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# AI Text Detection & Originality Checker

Score long-form copy for AI-generation probability via POST https://api.reapi.ai/v1/detect (ai-text-detector, $0.089/1,000 words) and flag overly formulaic sections.

- **Category**: `content`
- **Primary Models / Stack**: `ai-text-detector`
- **Interface**: `POST /v1/detect`

Live model schema & pricing: `https://reapi.ai/models/ai-text-detector/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Auditing editorial submissions or checking draft copy for overly uniform synthetic phrasing before publication.

## Execution Workflow

1. Check live rate and input constraints on `https://reapi.ai/models/ai-text-detector/llms.txt` and quote estimated cost.
2. Submit clean body prose (excluding code fences and frontmatter) to `POST https://api.reapi.ai/v1/detect` with `model: "ai-text-detector"`.
3. Poll `GET https://api.reapi.ai/v1/tasks/{id}` and report exact detection scores honestly without overclaiming detector certainty.
4. Focus revisions on flagged sections by adding first-hand test results, concrete examples, and direct phrasing.

## Reference Pattern

```json
{
  "model": "ai-text-detector",
  "content": "Paste the editorial draft text you want scored for synthetic phrasing."
}
```

## Verification Checklist

- Detector output reported verbatim with caveats on false positives.
- Code blocks excluded from prose scoring.
