---
name: nextjs-app-router-patterns
description: "Apply clean Next.js App Router conventions: RSC data fetching, ISR revalidation, metadata/hreflang hygiene, streaming boundaries, and minimal client bundles."
---

# Next.js App Router Architecture & Caching

Apply clean Next.js App Router conventions: RSC data fetching, ISR revalidation, metadata/hreflang hygiene, streaming boundaries, and minimal client bundles.

- **Category**: `frontend`
- **Primary Models / Stack**: `Next.js 16`, `App Router`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Adding or refactoring Next.js App Router pages, route handlers, metadata, or middleware/proxy logic.

## Execution Workflow

1. Keep pages as Server Components by default; push `'use client'` down to the smallest interactive leaf.
2. Never serialize megabytes of unused catalog JSON into RSC props — project only the exact fields rendered on screen.
3. Validate `generateMetadata` (canonical, alternates/hreflang, OpenGraph) and return real `notFound()` for unknown dynamic slugs.
4. Avoid `Set-Cookie` on public marketing HTML responses so CDN edge caching stays intact.

## Reference Pattern

```ts
export const revalidate = 300;
// Project only needed DTO fields before passing from Server Component to Client Component
```

## Verification Checklist

- TypeScript `tsc --noEmit` passes with zero errors.
- Invalid slugs emit real 404 status rather than soft-200 error pages.
