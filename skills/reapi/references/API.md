# reAPI Public API Reference

Gateway Base URL:

```text
https://api.reapi.ai
```

Machine-readable discovery & live pricing (no auth required):

- Root index: `https://reapi.ai/llms.txt`
- Live price comparison table (134+ models): `https://reapi.ai/model-prices.md`
- Per-model live schema & pricing: `https://reapi.ai/models/<slug>/llms.txt`
- OpenAPI specification: `https://api.reapi.ai/openapi.json`
- Streamable HTTP MCP server: `https://api.reapi.ai/api/mcp`

## Authentication

Create an API key at `https://reapi.ai/settings/apikeys` and export `REAPI_API_KEY`.

- **OpenAI-compatible & Async Media Endpoints**: `Authorization: Bearer <REAPI_API_KEY>`
- **Native Anthropic Messages Endpoint**: `x-api-key: <REAPI_API_KEY>` + `anthropic-version: 2023-06-01`

Never commit or print API keys.

## Synchronous LLM Endpoints (No Polling)

### 1. Native Anthropic Messages (Claude 5.6 / 5.5 / Fable)

```http
POST https://api.reapi.ai/v1/messages
x-api-key: <REAPI_API_KEY>
anthropic-version: 2023-06-01
Content-Type: application/json
```

```json
{
  "model": "claude-opus-5-6",
  "max_tokens": 1024,
  "messages": [
    { "role": "user", "content": "Explain prompt caching break-even math." }
  ]
}
```

### 2. OpenAI-Compatible Chat Completions (GPT-6.x, Gemini, DeepSeek, Claude, MiniMax, GLM, Kimi)

```http
POST https://api.reapi.ai/v1/chat/completions
Authorization: Bearer <REAPI_API_KEY>
Content-Type: application/json
```

```json
{
  "model": "gpt-6.3-astra",
  "messages": [
    { "role": "user", "content": "Write a concise SQL migration checklist." }
  ]
}
```

## Asynchronous Media & Utility Endpoints

All async endpoints return a task object immediately (`status: "processing"`).
Poll `GET https://api.reapi.ai/v1/tasks/{id}` every 1–3 seconds until `completed` or `failed`.

| Category | Endpoint | Representative Wire Model IDs |
| --- | --- | --- |
| Image generation & editing | `POST /v1/images/generations` | `nano-banana-3`, `gpt-image-2.6-flare-official`, `doubao-seedream-5-5`, `flux-3.1-image`, `kling-image-4-0` |
| Video generation & post-processing | `POST /v1/videos/generations` | `seedance-2-6`, `kling-4-5-preview`, `veo3.1-quality`, `kling-v3-motion-control`, `topaz-video-upscaler`, `video-background-remover` |
| Music, TTS & audio stems | `POST /v1/audio/generations` | `suno-music` (`version: "V6_1"`), `mureka-v9-song`, `speech-2.8-hd`, `audio-stem-separator`, `audio-voice-clean`, `audio-multistem` |
| Speech-to-text (ASR) | `POST /v1/audio/transcriptions` | `asr-1.0` |
| Text utilities | `POST /v1/humanize`, `/v1/essay`, `/v1/detect`, `/v1/moderations` | `humanize`, `ai-essay-writer`, `ai-text-detector`, `omni-moderation-latest` |

### Media Input Rule

All media inputs (`image_url`, `video_url`, `audio_url`) must be public HTTP(S) URLs. Base64 and `data:` URIs are rejected platform-wide.

### Polling & Settlement

```http
GET https://api.reapi.ai/v1/tasks/{id}
Authorization: Bearer <REAPI_API_KEY>
```

- Terminal statuses: `completed`, `failed`.
- Generated media is mirrored to `cdn.reapi.ai` and normally retained for **30 days** — save outputs promptly.
- Credits are prepaid (`1 credit = $0.001`). Check `usage.credits` on failed tasks: `0` means a full automatic refund; a positive value means post-generation moderation blocked delivery.

### Error Envelope

```json
{
  "error": {
    "code": 20002,
    "message": "Missing required parameter",
    "request_id": "req_xxx"
  }
}
```

- `400`: invalid parameters — fetch `https://reapi.ai/models/<slug>/llms.txt` to inspect the live schema.
- `401`: missing, invalid, or revoked `REAPI_API_KEY`.
- `402`: insufficient prepaid credits (`https://reapi.ai/pricing`).
- `429`: rate limit (default 50 req/s per user, polling included) — honor `Retry-After`.
- `5xx`: transient upstream error; safe to retry polling, confirm before re-submitting paid jobs.
