---
name: meeting-notes-and-briefs
description: "Turn raw transcripts (from MiniMax ASR 1.0 on api.reapi.ai) or rough call notes into crisp decisions, owned action items, open risks, and follow-up briefs."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Structured Meeting Notes & Action Briefs

Turn raw transcripts (from MiniMax ASR 1.0 on api.reapi.ai) or rough call notes into crisp decisions, owned action items, open risks, and follow-up briefs.

- **Category**: `content`
- **Primary Models / Stack**: `asr-1.0`, `claude-sonnet-5-6`
- **Interface**: `POST /v1/audio/transcriptions`

Live model schema & pricing: `https://reapi.ai/models/minimax-asr-1-0/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Processing recorded customer interviews, engineering syncs, or partner calls into actionable team notes.

## Execution Workflow

1. If given an audio/video URL, transcribe first with `asr-1.0` on `POST https://api.reapi.ai/v1/audio/transcriptions` ($0.187/hr).
2. Extract four tight blocks: **Decisions Made**, **Action Items (Owner + Due Date)**, **Open Questions / Blockers**, and **Key Quotes / Customer Evidence**.
3. Distinguish explicit commitments from casual brainstorming — never turn a passing comment into a fake decision.
4. Keep the final brief scannable in 60 seconds.

## Reference Pattern

```markdown
## Decisions
- ...
## Action Items
- [ ] @owner — Deliverable (Due YYYY-MM-DD)
## Open Questions
- ...
```

## Verification Checklist

- Every action item has a concrete deliverable and owner (or `[TBD]`).
- Zero invented commitments absent from the source notes.
