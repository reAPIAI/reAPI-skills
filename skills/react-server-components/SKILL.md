---
name: react-server-components
description: "Audit client/server module boundaries, eliminate accidental server-only imports in client bundles, and remove waterfalls with parallel Promise.all fetching."
---

# React Server Component Boundary Auditor

Audit client/server module boundaries, eliminate accidental server-only imports in client bundles, and remove waterfalls with parallel Promise.all fetching.

- **Category**: `frontend`
- **Primary Models / Stack**: `React 19`, `RSC`
- **Interface**: `Local Frontend`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Fixing 'Module not found' client-import errors, shrinking JS bundle size, or cutting TTFB.

## Execution Workflow

1. Check `'use client'` files for heavy imports (markdown parsers, full icon packs, server config registries) that belong on the server.
2. Replace sequential `await a(); await b();` with `await Promise.all([a(), b()])` for independent I/O.
3. Add `import 'server-only'` to DB/secret helper modules so accidental client imports fail fast at build time.
4. Verify serialized props crossing the RSC boundary contain only plain JSON-safe values.

## Reference Pattern

```ts
const [snapshot, posts] = await Promise.all([
  getModelPricesSnapshot(),
  getFeaturedPosts(locale),
]);
```

## Verification Checklist

- No server secrets or DB modules leak into client chunks.
- Independent data fetches run concurrently.
