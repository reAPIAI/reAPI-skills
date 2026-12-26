---
name: opus-5-6-kinetic-video
description: "Create viral Vox x Apple editorial-light explainer videos and copyable motion prompts with Claude Opus 5.6 at 60% below Anthropic list rates via native POST /v1/messages on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Claude Opus 5.6 Viral Motion & Explainer Video

Create viral Vox x Apple editorial-light explainer videos and copyable motion prompts with Claude Opus 5.6 at 60% below Anthropic list rates via native POST /v1/messages on api.reapi.ai.

- **Category**: `video`
- **Primary Models / Stack**: `claude-opus-5-6`, `seedance-2-6`, `speech-2.8-hd`
- **Interface**: `POST /v1/messages`
- **Deliverable**: Viral editorial motion explainer + copyable prompt (~$0.03–$0.08 via claude-opus-5-6 (-60%))

Live model schema & pricing: `https://reapi.ai/models/claude-opus-5-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md` · Live interactive preview: `https://reapi.ai/skills/opus-5-6-kinetic-video`

## When to Use

Producing shareable social explainer videos, product teardowns, and code-animated data stories using Claude Opus 5.6's top-tier visual taste and narrative pacing.

## Execution Workflow

1. Route Claude Opus 5.6 natively through `POST https://api.reapi.ai/v1/messages` (`x-api-key: $REAPI_API_KEY`) for $1.60 input / $8.00 output per 1M tokens (60% below official Anthropic rates).
2. Enforce editorial light-mode visual craft: Warm Paper `#faf8f2` canvas, Georgia serif headlines, emerald/cobalt data accents, ruled Swiss grid lines, and zero dark-neon clutter.
3. Sync short bottom caption pills to each 3-second beat and include a scrubbable transport bar plus exact copyable prompt so viewers can remix the workflow immediately.
4. Pair with `speech-2.8-hd` (`POST /v1/audio/generations`) for studio narration and FFmpeg capture when exporting broadcast MP4s.

## Reference Pattern

```bash
curl -sS https://api.reapi.ai/v1/messages \
  -H "x-api-key: $REAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-opus-5-6",
    "max_tokens": 4096,
    "messages": [{
      "role": "user",
      "content": "Create a 9-second Vox x Apple light-editorial motion explainer comparing Claude Opus 5.6 list pricing ($4/$20) vs api.reapi.ai ($1.60/$8.00, -60%). Include scrub bar and synced captions."
    }]
  }'
```

## Verification Checklist

- Native Anthropic `/v1/messages` route verified (`x-api-key`, zero SDK rewrite).
- Editorial typography, animated data bars, and caption sync stay crisp at 16:9.
