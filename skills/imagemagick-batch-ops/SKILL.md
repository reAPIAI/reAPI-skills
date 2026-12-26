---
name: imagemagick-batch-ops
description: "Resize, crop, strip metadata, generate responsive srcset variants, and compress PNG/JPG outputs from api.reapi.ai into fast production WebP/AVIF assets."
---

# ImageMagick & WebP Batch Asset Pipeline

Resize, crop, strip metadata, generate responsive srcset variants, and compress PNG/JPG outputs from api.reapi.ai into fast production WebP/AVIF assets.

- **Category**: `image`
- **Primary Models / Stack**: `ImageMagick`, `cwebp`, `nano-banana-3`
- **Interface**: `Local CLI + /v1/images/generations`

Live model schema & pricing: `https://reapi.ai/models/nano-banana-3/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Preparing AI-generated or raw photography for production web delivery, Core Web Vitals (LCP), and CDN caching.

## Execution Workflow

1. Inspect source dimensions and file sizes first (`identify` or `file`); never upscale small images artificially via raster resize.
2. Strip EXIF/ICC bloat (`-strip`), resize to target display bounds (`1600x900>` for heroes, `1200x630^` for OG cards), and encode to WebP (`-quality 82`).
3. Keep versioned filenames (`hero-v1.webp`) so immutable CDN caches never serve stale images.
4. Verify final output dimensions, aspect ratio, and byte size (<150 KB for blog covers, <80 KB for thumbnails).

## Reference Pattern

```bash
magick input.png -strip -resize '1600x900>' -quality 82 output-v1.webp
```

## Verification Checklist

- Original aspect ratio preserved unless intentional center-crop requested.
- File sizes verified after compression.
