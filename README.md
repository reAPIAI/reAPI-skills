# reAPI Agent Skills

English | [简体中文](./README.zh-CN.md) | [日本語](./README.ja.md) | [한국어](./README.ko.md)

**15 installable open-source Agent Skills for [`https://api.reapi.ai`](https://reapi.ai)** — give Claude Code, Cursor, Codex, Gemini CLI, Antigravity, and MCP-compatible agents one API key for **134+ live models** across LLMs, image generation, video generation, audio/music, and speech-to-text at **25%–65% below official vendor list prices**.

- **Live price comparison & calculator**: [reapi.ai/model-prices](https://reapi.ai/model-prices) ([Markdown](https://reapi.ai/model-prices.md))
- **Skills directory & one-line setup**: [reapi.ai/skills](https://reapi.ai/skills) · [reapi.ai/SKILL.md](https://reapi.ai/SKILL.md)
- **Gateway base URL**: `https://api.reapi.ai` · **MCP Server**: `https://api.reapi.ai/api/mcp` · **OpenAPI**: [openapi.json](https://api.reapi.ai/openapi.json)

---

## Quick Install

### Option 1 — `npx skills` (Claude Code, Cursor, Codex, Gemini CLI, Antigravity)

```bash
npx skills add reAPIAI/reAPI-skills
```

Or install a single workflow skill:

```bash
npx skills add reAPIAI/reAPI-skills --skill reapi-video-gen
```

### Option 2 — Claude Code Plugin Marketplace

```bash
/plugin marketplace add https://github.com/reAPIAI/reAPI-skills.git
/plugin install reapi-skills
```

### Option 3 — Paste into Any AI Coding Agent

Paste into your agent chat:

```text
Set up https://reapi.ai/SKILL.md
```

### Configure Your Key

1. Create a key at [reapi.ai/settings/apikeys](https://reapi.ai/settings/apikeys) (`$1 = 1,000` prepaid credits; credits never expire, zero subscriptions).
2. Export it in your shell:

```bash
export REAPI_API_KEY="rk_live_xxx"
```

---

## Included Skills (15)

### Core Gateway & CLI (1)

| Skill | What It Does | Gateway Endpoints |
| --- | --- | --- |
| [`reapi`](./skills/reapi/SKILL.md) | Unified gateway skill + zero-dependency Python CLI (`prices`, `spec`, `chat`, `messages`, `submit`, `wait`) | All `/v1/*` + `/api/mcp` |

### LLM Routing, Benchmarks & Cost Control (3)

| Skill | What It Does | Key Models |
| --- | --- | --- |
| [`reapi-claude-router`](./skills/reapi-claude-router/SKILL.md) | Route Claude Code, Anthropic SDK, or Cursor via native `/v1/messages` at 60% off official list rates | `claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`, `claude-fable-5-2` |
| [`reapi-llm-arena`](./skills/reapi-llm-arena/SKILL.md) | Side-by-side multi-model prompt benchmark with wall-clock latency, tokens, and USD cost | `claude-opus-5-6`, `gpt-6.3-astra`, `gemini-helium`, `deepseek-v4.1-flash-1214`, `MiniMax-M4` |
| [`reapi-prompt-cost-audit`](./skills/reapi-prompt-cost-audit/SKILL.md) | Live monthly LLM cost calculator & prompt-cache break-even audit (zero API spend) | All 39+ live LLMs via `/model-prices.md` |

### Video Generation & Post-Processing (4)

| Skill | What It Does | Key Models |
| --- | --- | --- |
| [`reapi-video-gen`](./skills/reapi-video-gen/SKILL.md) | Cinematic text-to-video, image-to-video, and motion-transfer director workflow | `seedance-2-6`, `kling-4-5-preview`, `veo3.1-quality`, `kling-v3-motion-control` |
| [`reapi-product-spin-video`](./skills/reapi-product-spin-video/SKILL.md) | Turn one product photo into a clean studio packshot and 360° turntable showcase video | `nano-banana-3` + `kling-4-5-preview` / `seedance-2-6` |
| [`reapi-video-upscaler`](./skills/reapi-video-upscaler/SKILL.md) | 2x/4x neural video super-resolution & restoration | `topaz-video-upscaler`, `enhance-video-1.0` |
| [`reapi-video-bg-remover`](./skills/reapi-video-bg-remover/SKILL.md) | Transparent alpha-channel WebM/VP9 video matting or solid backdrop swap | `video-background-remover` |

### Image Generation & Visual Production (4)

| Skill | What It Does | Key Models |
| --- | --- | --- |
| [`reapi-image-gen`](./skills/reapi-image-gen/SKILL.md) | Choose the optimal image model by transparency, text fidelity, realism, and unit price | `nano-banana-3`, `gpt-image-2.6-flare-official`, `doubao-seedream-5-5`, `flux-3.1-image`, `muse-image-2` |
| [`reapi-web-assets`](./skills/reapi-web-assets/SKILL.md) | Generate palette-matched landing page heroes, OG covers, and transparent PNG UI objects | `nano-banana-3`, `doubao-seedream-5-5`, `flux-3.1-image` |
| [`reapi-ecommerce-packshot`](./skills/reapi-ecommerce-packshot/SKILL.md) | 3-asset e-commerce catalog kit: transparent cutout, studio packshot, and lifestyle scene | `nano-banana-3`, `kling-image-4-0`, `doubao-seedream-5-5` |
| [`reapi-photo-restore`](./skills/reapi-photo-restore/SKILL.md) | Restore faded/damaged vintage photos and optionally animate subtle living portraits | `gpt-image-2.6-flare-official` + `seedance-2-6` |

### Audio, Music & Speech (3)

| Skill | What It Does | Key Models |
| --- | --- | --- |
| [`reapi-suno-music`](./skills/reapi-suno-music/SKILL.md) | Generate full vocal tracks, instrumental BGM, and custom-lyric songs | `suno-music` (`V6_1`), `mureka-v9-song` |
| [`reapi-voiceover-tts`](./skills/reapi-voiceover-tts/SKILL.md) | Expressive narration & demo voiceovers with pause tags (`<#0.5#>`) and speed control | `speech-2.8-hd` |
| [`reapi-audio-stems-asr`](./skills/reapi-audio-stems-asr/SKILL.md) | Long-form ASR transcription ($0.187/hr), vocal removal, voice cleaning, and multistem split | `asr-1.0`, `audio-stem-separator`, `audio-voice-clean`, `audio-multistem` |

---

## Bundled Python CLI Quickstart

```bash
cd skills/reapi

# Check live prices across 134+ models (no key required)
python3 scripts/reapi.py prices --grep claude

# Fetch live schema & pricing for any model slug (no key required)
python3 scripts/reapi.py spec seedance-2-6

# Call Claude Opus 5.6 via native /v1/messages
python3 scripts/reapi.py messages --model claude-opus-5-6 --prompt "Audit this SQL query." --text-only

# Call GPT-6.3 Astra via OpenAI-compatible /v1/chat/completions
python3 scripts/reapi.py chat --model gpt-6.3-astra --prompt "Write a Go rate limiter." --text-only

# Submit & poll an image, video, or music task
python3 scripts/reapi.py submit images --wait --markdown \
  --json '{"model":"nano-banana-3","prompt":"matte ceramic pour-over dripper","resolution":"2k","background":"transparent","output_format":"png"}'
```

## Model-Specific Repositories

Looking for dedicated single-model repositories? Browse all model repos under [`github.com/reAPIAI`](https://github.com/reAPIAI) or inspect the live catalog at [`https://reapi.ai/llms.txt`](https://reapi.ai/llms.txt).

## License

MIT — see [LICENSE](./LICENSE).
