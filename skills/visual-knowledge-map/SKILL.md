---
name: visual-knowledge-map
description: "Distill dense essays, system architectures, or research papers into crisp high-resolution visual trace maps and editorial infographic posters combining Claude 5.6 synthesis + 4K api.reapi.ai art."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Trace Map & Visual Knowledge Poster

Distill dense essays, system architectures, or research papers into crisp high-resolution visual trace maps and editorial infographic posters combining Claude 5.6 synthesis + 4K api.reapi.ai art.

- **Category**: `image`
- **Primary Models / Stack**: `claude-sonnet-5-6`, `nano-banana-3`, `flux-3.1-image`
- **Interface**: `POST /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/nano-banana-3/llms.txt`

## Deliverable & Cost Profile

- **Output**: High-res visual trace map + SVG callout layer
- **Typical reAPI Cost**: ~$0.06–$0.14 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/visual-knowledge-map`

## When to Use

Creating bookmark-worthy X thread graphics, documentation hero posters, or conference handouts that condense complex ideas into one glance.

## Execution Workflow

1. Use `claude-sonnet-5-6` (`POST /v1/messages`) to distill the source material into 4–6 spatial nodes with crisp directional flow (no more than 8 words per node label).
2. Generate a clean, ultra-sharp architectural isometric or flat-blueprint visual map via `nano-banana-3` or `flux-3.1-image` (`4k` / `4MP`) with zero garbled text.
3. Overlay sharp, accessible vector labels, route lines, and callout pins via SVG/HTML so every word is selectable and razor-sharp on Retina screens.
4. Export both a web-ready SVG/HTML interactive poster and a 2400px PNG/WebP share graphic.

## Reference Pattern

```json
{
  "model": "flux-3.1-image",
  "prompt": "Minimalist Swiss architectural tabletop trace map on warm off-white drafting paper: five distinct miniature porcelain and frosted-glass station modules connected by clean winding cobalt and terracotta ink pathways, overhead orthographic flat-lay studio lighting, zero text, zero numbers",
  "resolution": "4MP",
  "aspect_ratio": "16:9"
}
```

## Verification Checklist

- Every concept label is rendered as crisp SVG/HTML text (zero AI gibberish).
- Readable when viewed inline on X mobile without zooming.
