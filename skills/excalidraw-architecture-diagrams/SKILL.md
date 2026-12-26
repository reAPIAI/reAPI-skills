---
name: excalidraw-architecture-diagrams
description: "Generate clean, valid `.excalidraw` JSON system architecture and workflow diagrams with balanced spacing, legible typography, and arrow bindings."
---

# Excalidraw JSON Architecture Diagram Builder

Generate clean, valid `.excalidraw` JSON system architecture and workflow diagrams with balanced spacing, legible typography, and arrow bindings.

- **Category**: `engineering`
- **Primary Models / Stack**: `Excalidraw`
- **Interface**: `Local File`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Creating editable hand-drawn-style technical architecture diagrams for docs, RFCs, or blog posts.

## Execution Workflow

1. Lay out nodes on a clean grid (e.g., 240px horizontal pitch, 140px vertical pitch) with generous padding so arrows never cross text.
2. Limit diagram scope to 6–12 core components grouped by 2–3 subtle zone frames.
3. Emit valid Excalidraw v2 JSON (`type: "excalidraw"`, unique IDs, bound text elements, and matching arrow start/end coordinates).
4. Validate the JSON parses cleanly and has zero overlapping bounding boxes.

## Reference Pattern

```json
{ "type": "excalidraw", "version": 2, "source": "reapi-skills", "elements": [], "appState": { "viewBackgroundColor": "#faf9f5" } }
```

## Verification Checklist

- Valid JSON verified with `python3 -m json.tool`.
- No overlapping node rectangles or clipped labels.
