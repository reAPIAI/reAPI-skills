---
name: markdown-editorial-layout
description: "Format technical articles, READMEs, and MDX docs with clean heading hierarchy, scannable tables, syntax-tagged code fences, and zero CommonMark edge-case bugs."
---

# Developer Markdown & MDX Layout Formatter

Format technical articles, READMEs, and MDX docs with clean heading hierarchy, scannable tables, syntax-tagged code fences, and zero CommonMark edge-case bugs.

- **Category**: `content`
- **Primary Models / Stack**: `Markdown / MDX`
- **Interface**: `Local Edit`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Preparing `.md` or `.mdx` articles for Next.js/Fumadocs, GitHub READMEs, or `/llms.txt` surfaces.

## Execution Workflow

1. Enforce strict heading order (`H1` page title → `H2` major sections → `H3` subsections; never skip levels).
2. Watch MDX/LaTeX footguns: escape bare `$` pairs if remark-math is enabled, and avoid unescaped `<` before numbers (`<50ms` → `&lt;50ms` or backticks).
3. Tag every fenced code block with its language (`bash`, `json`, `ts`, `python`, `sql`) and keep table cells concise.
4. Verify all relative links resolve and all code fences pair cleanly.

## Reference Pattern

```text
MDX Safety Checks:
- Paired backticks and fenced blocks
- No raw `<50ms` breaking JSX parsing
- Clean Korean/CJK bold flanking spacing around **bold**
```

## Verification Checklist

- Zero MDX parse errors during build/dev render.
- All internal and anchor links verified.
