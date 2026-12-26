# Bundled reAPI Model Quick Reference

> Full live catalog (134+ models with real-time pricing): `https://reapi.ai/model-prices.md`
> Per-model exact parameter schema: `https://reapi.ai/models/<slug>/llms.txt`

## Language Models (Sync: `/v1/messages` or `/v1/chat/completions`)

| Wire ID | Slug | Endpoint | Highlights |
| --- | --- | --- | --- |
| `claude-opus-5-6` | `claude-opus-5-6` | `/v1/messages` | Anthropic flagship reasoning & coding (-60% vs list) |
| `claude-sonnet-5-6` | `claude-sonnet-5-6` | `/v1/messages` | Daily coding & agent workflows (-60% vs list) |
| `claude-haiku-5-5` | `claude-haiku-5-5` | `/v1/messages` | Fast extraction & routing (-60% vs list) |
| `gpt-6.3-astra` | `gpt-6-3-astra` | `/v1/chat/completions` | OpenAI flagship reasoning (-25% vs list) |
| `gemini-helium` | `gemini-helium` | `/v1/chat/completions` | Google long-context multimodal (-50% vs list) |
| `deepseek-v4.1-flash-1214` | `deepseek-v4-1-flash-1214` | `/v1/chat/completions` | Ultra-cheap batch LLM ($0.01/1M in, -31% vs list) |
| `MiniMax-M4` | `minimax-m4` | `/v1/chat/completions` | Cost-effective coding & chat (-30% vs list) |

## Image Models (Async: `/v1/images/generations`)

| Wire ID | Slug | Highlights |
| --- | --- | --- |
| `nano-banana-3` | `nano-banana-3` | 1K/2K/4K, native transparent PNG packshots |
| `gpt-image-2.6-flare-official` | `gpt-image-2-6` | Strict instruction following & text layout |
| `doubao-seedream-5-5` | `seedream-5-5` | Commercial editorial photography & typography |
| `flux-3.1-image` | `flux-3-1-image` | Photorealistic lighting & aspect control |
| `kling-image-4-0` | `kling-image-4-0` | 2K commercial & reference-consistent visuals |

## Video Models (Async: `/v1/videos/generations`)

| Wire ID | Slug | Highlights |
| --- | --- | --- |
| `seedance-2-6` | `seedance-2-6` | Cinematic T2V/I2V with native synchronized audio |
| `kling-4-5-preview` | `kling-4-5-preview` | 1080p high-motion camera choreography |
| `veo3.1-quality` | `veo3-1` | Photorealistic cinema & native foley audio |
| `kling-v3-motion-control` | `kling-motion-control` | Motion transfer from reference video to subject image |
| `topaz-video-upscaler` | `topaz-video-upscaler` | 2x/4x neural video super-resolution |
| `video-background-remover` | `video-background-remover` | Alpha WebM/VP9 transparent video matting |

## Audio & Music Models (Async: `/v1/audio/generations` or `/v1/audio/transcriptions`)

| Wire ID | Slug | Endpoint | Highlights |
| --- | --- | --- | --- |
| `suno-music` (`version: "V6_1"`) | `suno-v6-1` | `/v1/audio/generations` | Full vocal/instrumental tracks (2 songs per call) |
| `mureka-v9-song` | `mureka-v9-song` | `/v1/audio/generations` | Lyrics-to-song in MP3/WAV/FLAC |
| `speech-2.8-hd` | `minimax-speech-2-8` | `/v1/audio/generations` | Expressive TTS with pause/emotion tags |
| `audio-stem-separator` | `vocal-remover` | `/v1/audio/generations` | Isolate vocals or accompaniment stems |
| `asr-1.0` | `minimax-asr-1-0` | `/v1/audio/transcriptions` | Accurate long-form transcription ($0.187/hr) |

## Text Utility Models

| Wire ID | Slug | Endpoint | Highlights |
| --- | --- | --- | --- |
| `humanize` | `humanize` | `/v1/humanize` | Natural human prose rewriting |
| `ai-text-detector` | `ai-text-detector` | `/v1/detect` | AI-written probability scoring |
