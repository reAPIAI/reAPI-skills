---
name: reapi
description: "Unified AI API gateway skill for https://api.reapi.ai — call 134+ live LLM (Claude 5.6, GPT-6.x, Gemini, DeepSeek), image (Nano Banana 3, GPT Image 2.6, Seedream 5.5, FLUX 3.1), video (Seedance 2.6, Kling 4.5, Veo 3.1, Topaz 4K), audio/music (Suno V6.1, Mureka V9, MiniMax Speech/ASR, vocal remover), and text models with one REAPI_API_KEY at 25%-65% below official rates."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
  - name: REAPI_BASE_URL
    description: "Optional gateway override. Defaults to https://api.reapi.ai"
    required: false
    secret: false
---

# reAPI Unified Gateway Skill

Use `https://api.reapi.ai` to call 134+ live language, image, video, audio, and text models with a single prepaid balance (`1 credit = $0.001`) and one `REAPI_API_KEY`.

## Discovery First (Never Guess Schemas or Prices)

The model catalog updates frequently. Before submitting a paid request:

1. Check live rates across all 134+ models:
   ```bash
   python3 scripts/reapi.py prices --grep claude
   ```
   (Reads `https://reapi.ai/model-prices.md` with no API key required.)
2. Fetch the exact input schema and live price for any model slug:
   ```bash
   python3 scripts/reapi.py spec seedance-2-6
   ```
   (Reads `https://reapi.ai/models/<slug>/llms.txt`.)
3. Confirm key setup:
   ```bash
   python3 scripts/reapi.py config
   ```

If `REAPI_API_KEY` is missing, instruct the user to create a key at `https://reapi.ai/settings/apikeys` and export `REAPI_API_KEY` locally. Never ask the user to paste an API key into chat.

## Endpoints on `https://api.reapi.ai`

| Task | Transport | Endpoint |
| --- | --- | --- |
| Claude 5.6 / 5.5 / Fable (native Anthropic) | Sync JSON/SSE | `POST /v1/messages` (`x-api-key`) |
| GPT-6.x / Gemini / DeepSeek / MiniMax / GLM / Kimi | Sync JSON/SSE | `POST /v1/chat/completions` (`Bearer`) |
| Image generation & editing | Async task | `POST /v1/images/generations` → `GET /v1/tasks/{id}` |
| Video generation, upscaling & matting | Async task | `POST /v1/videos/generations` → `GET /v1/tasks/{id}` |
| Music, TTS & stem separation | Async task | `POST /v1/audio/generations` → `GET /v1/tasks/{id}` |
| Speech-to-text (ASR) | Async task | `POST /v1/audio/transcriptions` → `GET /v1/tasks/{id}` |
| Text utilities | Async task | `POST /v1/humanize`, `/v1/essay`, `/v1/detect` |
| Streamable HTTP MCP | JSON-RPC | `https://api.reapi.ai/api/mcp` (`Bearer`) |

## Quick Commands

### 1. Call Claude 5.6 (60% below Anthropic list price)

```bash
python3 scripts/reapi.py messages \
  --model claude-opus-5-6 \
  --prompt "Audit this Postgres migration for lock hazards." \
  --text-only
```

### 2. Call GPT-6.3 Astra / Gemini / DeepSeek

```bash
python3 scripts/reapi.py chat \
  --model gpt-6.3-astra \
  --prompt "Draft a TypeScript retry wrapper with exponential backoff." \
  --text-only
```

### 3. Generate an Image (Nano Banana 3 / Seedream 5.5 / GPT Image 2.6)

```bash
python3 scripts/reapi.py submit images --wait --markdown \
  --json '{"model":"nano-banana-3","prompt":"Matte ceramic pour-over coffee dripper with brass rim, studio packshot","resolution":"2k","output_format":"png"}'
```

### 4. Generate a Video (Seedance 2.6 / Kling 4.5 / Veo 3.1)

```bash
python3 scripts/reapi.py submit videos --wait --markdown \
  --json '{"model":"seedance-2-6","prompt":"35mm tracking shot of a crimson coastal streetcar at golden sunrise","size":"16:9","resolution":"720p","duration":5,"generate_audio":true}'
```

### 5. Generate Music or Speech (Suno V6.1 / MiniMax Speech 2.8)

```bash
python3 scripts/reapi.py submit audio --wait --markdown \
  --json '{"model":"suno-music","version":"V6_1","custom_mode":false,"instrumental":false,"prompt":"Late-night neo-soul duet with warm Rhodes piano and acoustic bass"}'
```

## Safety & Billing Guardrails

- **Confirm paid spend**: state the chosen model, estimated cost (from `spec <slug>`), and output format before running expensive video or batch jobs.
- **Public media URLs only**: `image_url`, `video_url`, and `audio_url` must be public HTTP(S) URLs (no base64 or `data:` URIs).
- **Save outputs within 30 days**: generated media on `cdn.reapi.ai` expires after 30 days.
- **Check refunds on failure**: inspect `usage.credits` on failed tasks (`0` = full automatic refund).
- **Do not retry paid submits blindly**: on timeout, poll the returned `task_id` with `python3 scripts/reapi.py wait <task_id>` instead of creating duplicate jobs.
