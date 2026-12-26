---
name: reapi-photo-restore
description: "Restore faded or damaged photos and optionally animate subtle, natural motion using image editing and Seedance 2.6 / Kling 4.5 on https://api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI Photo Restoration & Living Portrait Workflow

Restore faded, scratched, or low-resolution vintage photographs and optionally generate a gentle 5-second living-portrait clip via `https://api.reapi.ai`.

## Step 1: Verify Source Image & Live Specs

1. Ensure the source photo is hosted at a public HTTP(S) URL (no base64 or `data:` URIs).
2. Inspect live image-edit parameters on `https://reapi.ai/models/gpt-image-2-6/llms.txt` or `https://reapi.ai/models/nano-banana-3/llms.txt` to confirm the exact reference image input field.
3. Estimate cost for Stage 1 (restoration) and optional Stage 2 (animation) and confirm with the user.

## Step 2: Restore & Colorize (`POST /v1/images/generations`)

Prompt rules for faithful restoration:

- Explicitly instruct: **preserve exact facial geometry, identity, expression, hairstyle, and clothing details** — do not modernize faces or invent accessories.
- Fix scratches, dust specks, fold creases, blur, and fading; restore natural film grain and authentic period color tones (or keep crisp monochrome if requested).
- Poll `GET https://api.reapi.ai/v1/tasks/<task_id>` until `completed` and show the restored image to the user for identity verification before animating.

## Step 3: Optional Subtle Animation (`POST /v1/videos/generations`)

Only after the user approves the restored still:

- Fetch `https://reapi.ai/models/seedance-2-6/llms.txt` or `https://reapi.ai/models/kling-4-5-preview/llms.txt`.
- Prompt for restrained, realistic motion: gentle breathing, soft blink, slight natural smile, faint breeze in hair or background foliage, locked vintage portrait camera, zero exaggerated head turns or distortion.
- Poll `GET https://api.reapi.ai/v1/tasks/<task_id>` until `completed` and remind the user to save both files within 30 days.
