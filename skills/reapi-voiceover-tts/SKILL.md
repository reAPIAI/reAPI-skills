---
name: reapi-voiceover-tts
description: "Synthesize expressive voiceovers, narration, and product demo audio using MiniMax Speech 2.8 HD (speech-2.8-hd) on https://api.reapi.ai/v1/audio/generations with pause tags, pacing, and bitrate control."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI Studio Voiceover & TTS (MiniMax Speech 2.8 HD)

Generate natural narration, explainer voiceovers, and localized dialogue with fine-grained pause (`<#0.5#>`) and speed controls through `https://api.reapi.ai/v1/audio/generations`.

## Live Schema & Pricing

Always fetch the live voice list, parameter bounds, and per-character rate first:

```bash
curl -s https://reapi.ai/models/minimax-speech-2-8/llms.txt
```

## Example Request (`speech-2.8-hd`)

```bash
curl -sS -X POST https://api.reapi.ai/v1/audio/generations \
  -H "Authorization: Bearer $REAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "speech-2.8-hd",
    "text": "Welcome back. <#0.4#> Today we compare live API pricing across 134 models on one gateway.",
    "voice_setting": {
      "voice_id": "English_Trustworthy_Man",
      "speed": 1,
      "vol": 1,
      "pitch": 0
    },
    "audio_setting": {
      "format": "mp3",
      "sample_rate": 32000,
      "bitrate": 128000,
      "channel": 1
    }
  }'
```

## Production Tips

1. **Estimate cost by character count**: count characters in `text` against the live per-1M-character rate in `minimax-speech-2-8/llms.txt` before running long scripts.
2. **Pacing & breath**: insert `<#0.3#>` to `<#0.8#>` pause markers between scene transitions instead of ellipses; keep sentences concise for natural intonation.
3. **Long scripts**: split multi-minute scripts by scene so individual lines can be re-recorded cheaply without regenerating the entire track.
4. **Poll & download**: poll `GET https://api.reapi.ai/v1/tasks/<task_id>` every 1–2 seconds and save the resulting audio within 30 days.
