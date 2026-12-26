---
name: ai-seo-geo-optimizer
description: "Audit pages for traditional search and AI answer engines (Google AIO, Bing Copilot, ChatGPT, Claude, Perplexity): SSR DOM visibility, robots/WAF, llms.txt, and structured data."
---

# SEO & Generative Engine (GEO/AEO) Auditor

Audit pages for traditional search and AI answer engines (Google AIO, Bing Copilot, ChatGPT, Claude, Perplexity): SSR DOM visibility, robots/WAF, llms.txt, and structured data.

- **Category**: `content`
- **Primary Models / Stack**: `SEO`, `GEO / AEO`
- **Interface**: `Local Audit`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Hardening marketing pages, docs, or blogs so both search engines and AI crawlers can fetch, index, and cite them accurately.

## Execution Workflow

1. Verify public HTML returns HTTP 200 without `NOINDEX`, `NOARCHIVE`, `NOCACHE`, or `NOSNIPPET` headers, and that key answers exist in initial SSR HTML (not hidden behind unmounted client tabs).
2. Confirm AI search bots (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, `Googlebot`, `Bingbot`) are allowed in `robots.txt` and not blocked by WAF.
3. Provide clean machine-readable twins (`/llms.txt`, `.md` endpoints, `Accept: text/markdown`) and match JSON-LD schema verbatim to visible copy (skip deprecated `FAQPage`/`HowTo` rich-result chasing).
4. Front-load a crisp, verifiable takeaway with exact dates and numbers in the opening 60 words.

## Reference Pattern

```bash
for ua in "Googlebot/2.1" "bingbot/2.0" "OAI-SearchBot/1.0" "PerplexityBot/1.0" "Claude-SearchBot/1.0"; do
  echo -n "$ua -> "; curl -s -A "$ua" -o /dev/null -w "%{http_code}\n" https://reapi.ai/skills
done
```

## Verification Checklist

- No duplicate `Organization` JSON-LD blocks on the same page.
- Canonical and hreflang tags self-consistent across all locales.
