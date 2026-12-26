---
name: short-form-video-scripts
description: "Write 30–60s vertical scripts (TikTok, Reels, YouTube Shorts) paired with timed visual B-roll prompts for Seedance 2.6 / Kling 4.5 and voiceover timing for MiniMax Speech 2.8."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Short-Form Vertical Video & Hook Scriptwriter

Write 30–60s vertical scripts (TikTok, Reels, YouTube Shorts) paired with timed visual B-roll prompts for Seedance 2.6 / Kling 4.5 and voiceover timing for MiniMax Speech 2.8.

- **Category**: `video`
- **Primary Models / Stack**: `seedance-2-6`, `kling-4-5-preview`, `speech-2.8-hd`
- **Interface**: `POST /v1/videos/generations`

Live model schema & pricing: `https://reapi.ai/models/seedance-2-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Producing vertical product demos, developer tips, or social video ads that must hook viewers in the first 2 seconds.

## Execution Workflow

1. Open with a concrete visual contrast or quantified claim in the first 1.5–2 seconds (never start with 'Hey guys, welcome back').
2. Keep spoken cadence at ~2.5 words/second (~110 words for 45s) and insert `<#0.3#>` pause markers ready for `speech-2.8-hd` TTS on `api.reapi.ai`.
3. Pair every 3–5 second beat with an explicit `9:16` visual prompt (`seedance-2-6` or `kling-4-5-preview`) or screen-recording cue.
4. End with one crisp action (URL, CLI command, or free tool link).

## Reference Pattern

```text
[0:00-0:02 HOOK] Visual: 9:16 split screen of $40 vs $16 API invoice -> VO: "Same Claude Opus 5.6 model. Sixty percent lower bill."
```

## Verification Checklist

- Spoken word count matches target duration at ~150 WPM.
- All B-roll prompts explicitly set vertical `9:16` framing.
