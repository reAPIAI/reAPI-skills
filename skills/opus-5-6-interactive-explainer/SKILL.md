---
name: opus-5-6-interactive-explainer
description: "Turn dense technical benchmarks, pricing mechanics, or system architectures into interactive explorable explanations with live sliders and verified api.reapi.ai math via Claude Opus 5.6."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Claude Opus 5.6 Interactive Visual Explainer

Turn dense technical benchmarks, pricing mechanics, or system architectures into interactive explorable explanations with live sliders and verified api.reapi.ai math via Claude Opus 5.6.

- **Category**: `content`
- **Primary Models / Stack**: `claude-opus-5-6`, `claude-sonnet-5-6`, `gpt-6.3-astra`
- **Interface**: `POST /v1/messages`
- **Deliverable**: Explorable cost & architecture widget (HTML) (~$0.02–$0.06 via claude-opus-5-6 (-60%))

Live model schema & pricing: `https://reapi.ai/models/claude-opus-5-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md` · Live interactive preview: `https://reapi.ai/skills/opus-5-6-interactive-explainer`

## When to Use

Publishing technical deep-dives, pricing teardowns, or engineering docs where readers learn faster by dragging real sliders than reading static tables.

## Execution Workflow

1. Pull current verified model rates from `https://reapi.ai/model-prices.md` so every slider calculation reflects live gateway pricing.
2. Use `claude-opus-5-6` (`POST /v1/messages`) to pair 3 intuitive input controls (volume, output ratio, cache hit rate) with instant animated comparison bars and an architecture flow diagram.
3. Keep the explainer embeddable as a standalone HTML artifact with high-contrast warm-paper typography and zero external chart runtime bloat.
4. Verify edge values (0% cache, 90% cache, high output) so savings percentages never produce `NaN` or negative numbers.

## Reference Pattern

```bash
python3 scripts/reapi.py messages \
  --model claude-opus-5-6 \
  --prompt "Create an interactive cost & prompt-caching visual explainer comparing claude-opus-5-6, claude-sonnet-5-6, and gpt-6.3-astra using live api.reapi.ai rates."
```

## Verification Checklist

- Every slider recalculates official vs reAPI bills instantaneously with exact verified rates.
- Switching between Opus 5.6, Sonnet 5.6, and GPT-6.3 Astra updates both pricing math and target endpoint.
