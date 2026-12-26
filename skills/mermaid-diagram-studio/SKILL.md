---
name: mermaid-diagram-studio
description: "Author syntax-verified Mermaid flowcharts, sequence diagrams, state machines, and ERDs for GitHub READMEs, technical specs, and blog posts."
---

# Mermaid Sequence, Flow & ER Diagram Studio

Author syntax-verified Mermaid flowcharts, sequence diagrams, state machines, and ERDs for GitHub READMEs, technical specs, and blog posts.

- **Category**: `engineering`
- **Primary Models / Stack**: `Mermaid`
- **Interface**: `Local Markdown`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Embedding maintainable text-based diagrams directly in Markdown docs, PRs, or articles.

## Execution Workflow

1. Pick the right diagram type: `sequenceDiagram` for request/polling lifecycles, `flowchart LR/TD` for routing/pipelines, `erDiagram` for schemas, `stateDiagram-v2` for task statuses.
2. Always quote labels containing parentheses, brackets, colons, or slashes (`A["POST /v1/tasks (Bearer)"]`) and avoid raw HTML tags.
3. Keep diagrams readable (<= 12 nodes per chart); split dense systems into overview + detail diagrams.
4. Verify every node ID and arrow syntax cleanly.

## Reference Pattern

```mermaid
sequenceDiagram
  Client->>api.reapi.ai: POST /v1/videos/generations
  api.reapi.ai-->>Client: 200 { id, status: "processing" }
  Client->>api.reapi.ai: GET /v1/tasks/{id}
  api.reapi.ai-->>Client: 200 { status: "completed", output }
```

## Verification Checklist

- Special characters inside labels are double-quoted.
- Renders cleanly in GitHub Markdown and Fumadocs.
