---
name: reapi-suno-music
description: "Generate full vocal songs, instrumental BGM, jingles, covers, and video soundtracks using Suno V6.1 (suno-music) and Mureka V9 (mureka-v9-song) on https://api.reapi.ai/v1/audio/generations."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI AI Music Generation (Suno V6.1 & Mureka V9)

Create full-length vocal tracks, royalty-friendly background music, podcast intros, and custom lyric songs through `https://api.reapi.ai/v1/audio/generations`.

## Choose Model

Fetch live rates & schemas first:
- **Suno V6.1** (`https://reapi.ai/models/suno-v6-1/llms.txt`): `model: "suno-music"`, `version: "V6_1"` — returns **2 tracks per request** (`$0.06-$0.12/req`), supports prompt-only or custom lyrics, instrumental mode, covers, and mashups.
- **Mureka V9** (`https://reapi.ai/models/mureka-v9-song/llms.txt`): `model: "mureka-v9-song"` — lyrics-driven songs (`$0.05/song`), supports `mp3`, `wav`, or `flac` output.

## Example 1: Suno V6.1 Simple Prompt (2 Tracks)

```bash
curl -sS -X POST https://api.reapi.ai/v1/audio/generations \
  -H "Authorization: Bearer $REAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "suno-music",
    "version": "V6_1",
    "custom_mode": false,
    "instrumental": true,
    "prompt": "Warm minimalist product-launch background track, muted Rhodes electric piano, subtle analog pulse at 104 bpm, crisp dry percussion, clean airy mix"
  }'
```

## Example 2: Mureka V9 Custom Lyrics (WAV / MP3 / FLAC)

```bash
curl -sS -X POST https://api.reapi.ai/v1/audio/generations \
  -H "Authorization: Bearer $REAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mureka-v9-song",
    "lyrics": "[Verse 1]\nMidnight build lights across the desk\n[Chorus]\nShip it clean before the dawn",
    "prompt": "Indie synth-pop with warm bassline, crisp snare, female lead vocal, 112 bpm",
    "number_of_songs": 1,
    "output_format": "mp3"
  }'
```

## Workflow Guardrails

1. Confirm genre, tempo (BPM), vocal vs instrumental, mood, and estimated cost before submitting.
2. Poll `GET https://api.reapi.ai/v1/tasks/<task_id>` every 3–5 seconds until `completed` or `failed`.
3. Return all generated track URLs (`output.audio_urls` and track metadata) and remind the user to download within 30 days.
4. For video BGM that sits under a voiceover, always set `"instrumental": true` and avoid busy lead melodies.
