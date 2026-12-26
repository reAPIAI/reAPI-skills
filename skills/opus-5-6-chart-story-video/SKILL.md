---
name: opus-5-6-chart-story-video
description: "Turn pricing tables, benchmarks, or quarterly metrics into Vox-style animated data-chart story videos with racing bars, savings curves, value matrices, and synced captions via Claude Opus 5.6 (-60% off list)."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Claude Opus 5.6 Vox-Style Data Chart Story Video

Turn pricing tables, benchmarks, or quarterly metrics into Vox-style animated data-chart story videos with racing bars, savings curves, value matrices, and synced captions via Claude Opus 5.6 (-60% off list).

- **Category**: `video`
- **Primary Models / Stack**: `claude-opus-5-6`, `HTML5 Canvas / FFmpeg`, `speech-2.8-hd`
- **Interface**: `POST /v1/messages`
- **Deliverable**: Animated Vox-style data chart video + prompt (~$0.03–$0.07 via claude-opus-5-6 (-60%))

Live model schema & pricing: `https://reapi.ai/models/claude-opus-5-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md` · Live interactive preview: `https://reapi.ai/skills/opus-5-6-chart-story-video`

## When to Use

Publishing viral LinkedIn/X/YouTube benchmark explainers where animated editorial charts communicate technical value far faster than static tables.

## Execution Workflow

1. Route `claude-opus-5-6` natively via `POST https://api.reapi.ai/v1/messages` ($1.60/$8.00 per 1M — 60% below Anthropic official list).
2. Structure 3 crisp 3-second chart beats: animated racing bar chart → cumulative 12-month savings area curve → Pareto model-routing scatter.
3. Pair every chart beat with ruled warm-paper editorial gridlines, readable tabular numerals, synchronized bottom caption pills, and a 1-click Copy Prompt button.
4. Optionally narrate with `speech-2.8-hd` (`POST /v1/audio/generations`) and capture to MP4 with FFmpeg.

## Reference Pattern

```bash
python3 scripts/reapi.py messages \
  --model claude-opus-5-6 \
  --prompt "Create a 9-second Vox-style light-editorial animated data chart video with bar race, cumulative savings curve, scrub bar, and synced captions."
```

## Verification Checklist

- All 3 chart beats interpolate smoothly from scrubbed timestamp `t`.
- Copy Opus 5.6 Prompt button copies the complete reusable director brief.
