---
name: multilingual-dubbing-prep
description: "Transcribe source narration (`asr-1.0`), adapt scripts to match exact slot durations in target languages (`claude-sonnet-5-6`), and synthesize localized TTS (`speech-2.8-hd`) on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Multilingual Script Adaptation & TTS Prep

Transcribe source narration (`asr-1.0`), adapt scripts to match exact slot durations in target languages (`claude-sonnet-5-6`), and synthesize localized TTS (`speech-2.8-hd`) on api.reapi.ai.

- **Category**: `audio`
- **Primary Models / Stack**: `asr-1.0`, `claude-sonnet-5-6`, `speech-2.8-hd`
- **Interface**: `POST /v1/audio/generations`

Live model schema & pricing: `https://reapi.ai/models/minimax-speech-2-8/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Localizing product videos, tutorials, or voiceovers across English, Chinese, Japanese, Korean, and European markets.

## Execution Workflow

1. Extract timed segments from the source video using `asr-1.0` on `POST https://api.reapi.ai/v1/audio/transcriptions`.
2. Translate for *spoken duration*, not literal word count: keep each localized segment within ±10% of the source segment's speaking time using `claude-sonnet-5-6`.
3. Preserve brand names, CLI commands, and API endpoints accurately; add pronunciation hints where needed.
4. Synthesize per-segment audio with `speech-2.8-hd` on `POST https://api.reapi.ai/v1/audio/generations` and align onto the video timeline.

## Reference Pattern

```text
Segment 01 (00:00-00:04, 4.0s budget):
EN: "One API key for 134 live AI models."
ZH: "一把 API Key，直连 134 款在线 AI 模型。"
JA: "1つのAPIキーで134以上のAIモデルを呼び出せます。"
```

## Verification Checklist

- Every localized audio clip fits inside its video scene duration without speeding past 1.15x.
- Technical terms and wire IDs remain untranslated and accurate.
