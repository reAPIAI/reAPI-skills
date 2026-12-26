---
name: developer-portfolio-craft
description: "Build a quiet, print-inspired developer or design-engineer portfolio structured like architectural fieldnotes with monospace metadata rails, interactive demos, and bespoke photography."
---

# Fieldnotes Editorial Portfolio & Case Study

Build a quiet, print-inspired developer or design-engineer portfolio structured like architectural fieldnotes with monospace metadata rails, interactive demos, and bespoke photography.

- **Category**: `frontend`
- **Primary Models / Stack**: `claude-sonnet-5-6`, `flux-3.1-image`
- **Interface**: `Local Code / Next.js`

Live model schema & pricing: `https://reapi.ai/models/claude-sonnet-5-6/llms.txt`

## Deliverable & Cost Profile

- **Output**: Print-inspired portfolio & case-study template
- **Typical reAPI Cost**: ~$0.08–$0.16 via api.reapi.ai
- **Visual Showcase**: `https://reapi.ai/skills/developer-portfolio-craft`

## When to Use

Design engineers, indie founders, and studios want a timeless personal site that feels crafted by hand instead of cloned from a template.

## Execution Workflow

1. Open with a sharp 2-sentence thesis and concrete shipped proof — skip bloated fullscreen hero sliders and generic skill-percentage bars.
2. Use an asymmetric Swiss grid (left sticky index/metadata rail in crisp monospace, right editorial prose and generously spaced visual case studies).
3. Generate cohesive art-directed placeholder/cover plates via `flux-3.1-image` only where real project screenshots are missing, matching warm paper or cool slate tone.
4. Ship instant page loads (<100 KB JS, optimized WebP, semantic RSS + clean OpenGraph card).

## Reference Pattern

```html
<article class="grid gap-8 border-t border-border py-10 md:grid-cols-[200px_1fr]">
  <aside class="font-mono text-xs text-muted-foreground">01 · 2026 · SHIPPED</aside>
  <div class="space-y-4">...</div>
</article>
```

## Verification Checklist

- Lighthouse performance >= 95 and zero layout shift on image load.
- Print-clean typography hierarchy with crisp keyboard focus states.
