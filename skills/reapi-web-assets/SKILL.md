---
name: reapi-web-assets
description: "Generate cohesive hero visuals, OG cards, blog covers, and transparent UI assets for websites and landing pages using https://api.reapi.ai/v1/images/generations, then convert and wire local WebP files cleanly."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI Web & Landing Page Asset Generator

Create art-directed hero visuals, 16:9 editorial covers, and transparent foreground objects tailored to a codebase's exact design tokens and palette using `https://api.reapi.ai/v1/images/generations`.

## Workflow

1. **Read the project's visual tokens first**: inspect CSS variables (`globals.css`, `tailwind.config.*`, or `DESIGN.md`) so generated imagery matches the site's actual background surface (light warm paper vs dark charcoal) and accent colors.
2. **Pick model per slot**:
   - **Transparent foreground objects / badges / stickers**: `nano-banana-3` (`background: "transparent"`, `output_format: "png"`).
   - **Hero & blog editorial covers (`16:9`)**: `doubao-seedream-5-5` (`seedream-5-5`) or `gpt-image-2.6-flare-official` (`gpt-image-2-6`).
   - **Architectural / hardware / studio photography**: `flux-3.1-image` (`flux-3-1-image`).
3. **Lock a shared art-direction spine**: keep lighting direction, palette hex cues, lens focal length, and surface material consistent across all slots on the page. Explicitly forbid garbled text unless typography is verified.
4. **Confirm batch cost & generate**: fetch each model's live rate from `https://reapi.ai/models/<slug>/llms.txt`, confirm batch spend with the user, submit via `POST https://api.reapi.ai/v1/images/generations`, and poll `GET https://api.reapi.ai/v1/tasks/<task_id>`.
5. **Optimize for production**:
   - Download outputs from `output.image_urls` into the project's `public/images/...` directory.
   - Convert large PNG/JPEG covers to WebP (`cwebp -q 82` or Sharp) and verify dimensions, aspect ratio, and HTTP 200 loading in the app.
   - Never link directly to expiring temporary URLs in production markup (`cdn.reapi.ai` retains files for 30 days).
