# reAPI Agent Skills

English | [简体中文](./README.zh-CN.md) | [日本語](./README.ja.md) | [한국어](./README.ko.md)

**Open-source MIT Agent Skills for [`https://api.reapi.ai`](https://reapi.ai)** — built for Claude Code, Cursor, Codex, Gemini CLI, Antigravity, and MCP-compatible agents. Features **GPT-6.3 Astra 3D/WebGL, 3D Globes, Glass Shaders & Video workflows**, **Claude Opus 5.6 & Sonnet 5.6 motion & chart explainers**, creative showcases, and production LLM, image, audio, frontend, SQL, and SEO/GEO skills — all powered by one `REAPI_API_KEY` at **25%–65% below official vendor list prices**.

- **Interactive Skills Directory & Live Demos**: [reapi.ai/skills](https://reapi.ai/skills) ([Markdown](https://reapi.ai/skills.md))
- **Frontier AI Video, 3D & Prompt Gallery**: [reapi.ai/skills/gallery](https://reapi.ai/skills/gallery) ([Markdown](https://reapi.ai/skills/gallery.md))
- **One-line Agent Setup**: [reapi.ai/SKILL.md](https://reapi.ai/SKILL.md)
- **Live Model Price Comparison**: [reapi.ai/model-prices](https://reapi.ai/model-prices) ([Markdown](https://reapi.ai/model-prices.md))
- **Gateway**: `https://api.reapi.ai` · **Official MCP Server**: `https://api.reapi.ai/api/mcp`

---

## Quick Install

```bash
npx skills add reAPIAI/reAPI-skills
```

---

## Full Catalog (129 Skills)

### Core Gateway & MCP (4)

| Skill | Summary | Interface |
| --- | --- | --- |
| [`reapi`](./skills/reapi/SKILL.md) | Root gateway skill with zero-dependency Python CLI (prices, spec, chat, messages, submit, wait) covering all 134+ live models on api.reapi.ai. | `https://api.reapi.ai/v1/*` |
| [`reapi-mcp-setup`](./skills/reapi-mcp-setup/SKILL.md) | Configure Claude Code, Cursor, Codex CLI, or VS Code to connect to the hosted Streamable HTTP MCP server at https://api.reapi.ai/api/mcp with Bearer auth. | `POST /api/mcp` |
| [`reapi-batch-runner`](./skills/reapi-batch-runner/SKILL.md) | Submit, throttle, poll, and archive multi-item image, video, audio, or text batches on https://api.reapi.ai with idempotency keys and budget caps. | `POST /v1/*/generations` |
| [`no-terminal-reapi-setup`](./skills/no-terminal-reapi-setup/SKILL.md) | Paste one plain-English prompt into Claude Code, Cursor, Codex, or Antigravity to safely create .env, guard .gitignore, and verify live api.reapi.ai access without touching terminal commands. | `https://api.reapi.ai/v1/*` |

### LLMs, Routing & Agent Frameworks (15)

| Skill | Summary | Interface |
| --- | --- | --- |
| [`reapi-claude-router`](./skills/reapi-claude-router/SKILL.md) | Configure Claude Code, Anthropic SDK, Cursor, or OpenAI clients to route Claude Opus/Sonnet 5.6 & Haiku 5.5 via /v1/messages at 60% below Anthropic list rates. | `POST /v1/messages` |
| [`reapi-llm-arena`](./skills/reapi-llm-arena/SKILL.md) | Run identical prompts across Claude Opus 5.6, GPT-6.3 Astra, Gemini Helium, DeepSeek V4.1 Flash, and MiniMax M4 with real wall-clock latency, tokens, and USD spend. | `POST /v1/chat/completions` |
| [`reapi-prompt-cost-audit`](./skills/reapi-prompt-cost-audit/SKILL.md) | Zero-spend cost audit powered by live /model-prices.md rates: monthly bills, official-vs-reAPI savings, prompt-cache break-even math, and tiered model routing. | `GET /model-prices.md` |
| [`gemini-api-workflows`](./skills/gemini-api-workflows/SKILL.md) | Call Google Gemini Helium, Gemini 4 Neon, Hydrogen, Carbon, and Argon via https://api.reapi.ai at 50% below official list rates using OpenAI or native generateContent formats. | `POST /v1/chat/completions` |
| [`openai-responses-migration`](./skills/openai-responses-migration/SKILL.md) | Migrate existing OpenAI SDK apps to GPT-6.3 Astra, GPT-6.2 Sol, and GPT-6.1 Terra on https://api.reapi.ai/v1 at 25% below OpenAI list prices. | `POST /v1/chat/completions` |
| [`prompt-caching-optimizer`](./skills/prompt-caching-optimizer/SKILL.md) | Restructure system prompts, tool schemas, and RAG context prefixes to maximize prompt-cache read hits ($0.04-$0.08/1M on Claude 5.6 via api.reapi.ai). | `POST /v1/messages` |
| [`structured-output-schemas`](./skills/structured-output-schemas/SKILL.md) | Design bulletproof JSON Schemas, Zod/Pydantic validators, and retry-free extraction prompts for LLMs routed through https://api.reapi.ai. | `POST /v1/chat/completions` |
| [`agentic-eval-harness`](./skills/agentic-eval-harness/SKILL.md) | Build deterministic evaluation suites (code graders, rubric judges, latency & cost tracking) to test prompts and model upgrades across api.reapi.ai. | `POST /v1/chat/completions` |
| [`rag-hybrid-search`](./skills/rag-hybrid-search/SKILL.md) | Design BM25 + dense vector hybrid retrieval with Reciprocal Rank Fusion (RRF), chunking hygiene, and citation-grounded generation on api.reapi.ai. | `POST /v1/chat/completions` |
| [`langchain-architecture`](./skills/langchain-architecture/SKILL.md) | Structure reliable LangChain / LangGraph stateful workflows using https://api.reapi.ai/v1 as the unified LLM backend with bounded retries and checkpointing. | `POST /v1/chat/completions` |
| [`vector-index-tuning`](./skills/vector-index-tuning/SKILL.md) | Tune HNSW (`m`, `ef_construction`, `ef_search`), IVFFlat lists, quantization, and pre-filtering for low-latency high-recall vector search. | `Local / SQL` |
| [`claude-md-architect`](./skills/claude-md-architect/SKILL.md) | Audit and tighten project CLAUDE.md / AGENTS.md files so coding agents load exact build/test commands, invariants, and boundaries without context bloat. | `Local Repo` |
| [`claude-automation-audit`](./skills/claude-automation-audit/SKILL.md) | Inspect a codebase and recommend high-ROI Skills, MCP servers, slash commands, and deterministic post-edit hooks tailored to the team's stack. | `Local Repo` |
| [`mcp-server-builder`](./skills/mcp-server-builder/SKILL.md) | Design, build, validate, and publish production Streamable HTTP or stdio MCP servers with clean JSON Schemas, auth headers, and Official MCP Registry server.json. | `Streamable HTTP / stdio` |
| [`multi-agent-orchestration`](./skills/multi-agent-orchestration/SKILL.md) | Split complex engineering, audit, or research tasks into isolated parallel subagent slices with explicit ownership, contracts, and merge verification. | `POST /v1/messages` |

### Video & Motion AI (24)

| Skill | Summary | Interface |
| --- | --- | --- |
| [`gpt-6-3-video-motion-director`](./skills/gpt-6-3-video-motion-director/SKILL.md) | Direct deterministic 60fps motion-graphics films and hybrid AI video pipelines combining GPT-6.3 Astra code choreography, Seedance 2.6 photoreal B-roll, and Suno V6.1 music on api.reapi.ai. | `POST /v1/videos/generations` |
| [`opus-5-6-kinetic-video`](./skills/opus-5-6-kinetic-video/SKILL.md) | Create viral Vox x Apple editorial-light explainer videos and copyable motion prompts with Claude Opus 5.6 at 60% below Anthropic list rates via native POST /v1/messages on api.reapi.ai. | `POST /v1/messages` |
| [`opus-5-6-chart-story-video`](./skills/opus-5-6-chart-story-video/SKILL.md) | Turn pricing tables, benchmarks, or quarterly metrics into Vox-style animated data-chart story videos with racing bars, savings curves, value matrices, and synced captions via Claude Opus 5.6 (-60% off list). | `POST /v1/messages` |
| [`reapi-video-gen`](./skills/reapi-video-gen/SKILL.md) | Text-to-video, image-to-video, and motion-transfer workflow choosing between Seedance 2.6, Kling 4.5 Preview, Veo 3.1, and Kling Motion Control with live spend checks. | `POST /v1/videos/generations` |
| [`reapi-product-spin-video`](./skills/reapi-product-spin-video/SKILL.md) | Two-stage e-commerce pipeline: turn one product photo into a clean studio packshot and a smooth 360-degree turntable showcase clip. | `POST /v1/videos/generations` |
| [`reapi-video-upscaler`](./skills/reapi-video-upscaler/SKILL.md) | Upscale 480p/720p/1080p clips to crisp HD or 4K with Topaz Video Upscaler or Enhance Video 1.0, including duration cost confirmation and safe polling. | `POST /v1/videos/generations` |
| [`reapi-video-bg-remover`](./skills/reapi-video-bg-remover/SKILL.md) | Extract alpha-channel WebM/VP9 transparent cutouts or replace backdrops for talking-head overlays and web compositing. | `POST /v1/videos/generations` |
| [`video-storyboard-director`](./skills/video-storyboard-director/SKILL.md) | Break a 15–60s video concept into shot-by-shot prompts, camera moves, durations, and per-shot cost estimates ready for Seedance 2.6, Kling 4.5, or Veo 3.1 on api.reapi.ai. | `POST /v1/videos/generations` |
| [`short-form-video-scripts`](./skills/short-form-video-scripts/SKILL.md) | Write 30–60s vertical scripts (TikTok, Reels, YouTube Shorts) paired with timed visual B-roll prompts for Seedance 2.6 / Kling 4.5 and voiceover timing for MiniMax Speech 2.8. | `POST /v1/videos/generations` |
| [`captions-and-subtitles`](./skills/captions-and-subtitles/SKILL.md) | Transcribe video/audio via MiniMax ASR 1.0 on https://api.reapi.ai/v1/audio/transcriptions, generate clean SRT/ASS files, and burn readable captions with FFmpeg. | `POST /v1/audio/transcriptions` |
| [`html-video-production`](./skills/html-video-production/SKILL.md) | Compose deterministic 1080p60 motion-graphic videos from HTML/CSS/GSAP + AI B-roll from api.reapi.ai, synced with MiniMax Speech 2.8 voiceover and Suno V6.1 BGM. | `POST /v1/videos/generations` |
| [`manim-math-animator`](./skills/manim-math-animator/SKILL.md) | Author clean Manim Python scenes for algorithms, system diagrams, pricing charts, and math explainers, optionally paired with MiniMax Speech 2.8 narration on api.reapi.ai. | `Local Python + /v1/audio/generations` |
| [`video-motion-transfer`](./skills/video-motion-transfer/SKILL.md) | Transfer motion choreography from a reference video onto a target subject image using kling-v3-motion-control on https://api.reapi.ai/v1/videos/generations. | `POST /v1/videos/generations` |
| [`glitch-title-motion`](./skills/glitch-title-motion/SKILL.md) | Create deterministic CSS/GSAP/Canvas chromatic-aberration and scanline title stings for tech videos and developer reels, rendered cleanly to MP4 or transparent WebM. | `Local Render` |
| [`cinematic-light-leak`](./skills/cinematic-light-leak/SKILL.md) | Apply subtle editorial color grades, film grain, and warm light-leak transitions with FFmpeg or CSS overlays to elevate AI-generated clips from api.reapi.ai. | `Local FFmpeg` |
| [`product-demo-video`](./skills/product-demo-video/SKILL.md) | Orchestrate an end-to-end 60–180s SaaS demo video: script, MiniMax Speech 2.8 voiceover, Suno V6.1 BGM, screen captures, and Seedance 2.6 opener via api.reapi.ai. | `POST /v1/videos/generations` |
| [`social-ad-video-remaker`](./skills/social-ad-video-remaker/SKILL.md) | Deconstruct a winning ad structure into 3 fresh hook/angle variants and generate vertical 9:16 video assets + voiceovers on https://api.reapi.ai. | `POST /v1/videos/generations` |
| [`paper-cutout-story-video`](./skills/paper-cutout-story-video/SKILL.md) | Turn a short story, feature pitch, or brand origin into a tactile multi-layer craft-paper stop-motion video with synced voiceover and indie acoustic BGM on api.reapi.ai. | `POST /v1/videos/generations` |
| [`plush-mascot-launch-video`](./skills/plush-mascot-launch-video/SKILL.md) | Transform any product concept or logo into a charming felt-plush or claymation character cast for viral social launch clips using Nano Banana 3 and Kling 4.5 / Veo 3.1 on api.reapi.ai. | `POST /v1/videos/generations` |
| [`match-cut-product-launch`](./skills/match-cut-product-launch/SKILL.md) | Direct a tight, high-energy Apple-style match-cut product launch film locking geometric transition shapes across 6–8 rapid beats synced to Suno V6.1 downbeats. | `POST /v1/videos/generations` |
| [`app-promo-3d-showcase`](./skills/app-promo-3d-showcase/SKILL.md) | Turn real SaaS or mobile app screenshots into a tactile 3D floating-device desk showcase combining HTML/GSAP motion frames, Seedance 2.6 macro cutaways, and studio TTS. | `POST /v1/videos/generations` |
| [`retro-cinema-music-video`](./skills/retro-cinema-music-video/SKILL.md) | Produce a stylized 35mm / Hong Kong cinema-inspired music video end to end: generate the track on Suno V6.1, align word timestamps with MiniMax ASR 1.0, and pair with atmospheric Veo 3.1 / Seedance 2.6 scenes. | `POST /v1/audio/generations` |
| [`kinetic-word-by-word-film`](./skills/kinetic-word-by-word-film/SKILL.md) | Build high-retention spoken-word kinetic typography videos synced to exact MiniMax Speech 2.8 + ASR 1.0 word timings, rendered deterministically at 1080p60 with editorial paper motion. | `POST /v1/audio/generations` |
| [`sticker-pop-social-reel`](./skills/sticker-pop-social-reel/SKILL.md) | Create energetic 9:16 vertical social reels where glossy die-cut transparent PNG stickers pop onto real product screen recordings with spring physics and upbeat Suno hooks. | `POST /v1/images/generations` |

### Image & Visual Design (17)

| Skill | Summary | Interface |
| --- | --- | --- |
| [`reapi-image-gen`](./skills/reapi-image-gen/SKILL.md) | Pick the optimal image model by transparency, typography, realism, and per-image rate across Nano Banana 3, GPT Image 2.6, Seedream 5.5, FLUX 3.1, and Muse Image 2. | `POST /v1/images/generations` |
| [`reapi-web-assets`](./skills/reapi-web-assets/SKILL.md) | Read CSS/design tokens first, generate palette-matched 16:9 hero visuals and transparent UI cutouts via api.reapi.ai, and convert to local WebP. | `POST /v1/images/generations` |
| [`reapi-ecommerce-packshot`](./skills/reapi-ecommerce-packshot/SKILL.md) | Produce a marketplace-ready 3-asset set: 2K transparent cutout, clean studio white/stone packshot, and realistic lifestyle scene. | `POST /v1/images/generations` |
| [`reapi-photo-restore`](./skills/reapi-photo-restore/SKILL.md) | Restore faded, scratched, or low-res photographs while preserving facial identity, then optionally animate subtle natural motion. | `POST /v1/images/generations` |
| [`imagemagick-batch-ops`](./skills/imagemagick-batch-ops/SKILL.md) | Resize, crop, strip metadata, generate responsive srcset variants, and compress PNG/JPG outputs from api.reapi.ai into fast production WebP/AVIF assets. | `Local CLI + /v1/images/generations` |
| [`og-card-generator`](./skills/og-card-generator/SKILL.md) | Design crisp 1200x630 OpenGraph and Twitter/X cards combining clean editorial typography with custom backgrounds generated via api.reapi.ai. | `POST /v1/images/generations` |
| [`brand-kit-visuals`](./skills/brand-kit-visuals/SKILL.md) | Build cohesive visual identity boards, ceramic/glass product hero renders, and art-directed brand imagery using FLUX 3.1, Seedream 5.5, and Nano Banana 3 on api.reapi.ai. | `POST /v1/images/generations` |
| [`ui-mockup-prototyper`](./skills/ui-mockup-prototyper/SKILL.md) | Generate section-by-section UI design references and device mockups via GPT Image 2.6 and Seedream 5.5 on https://api.reapi.ai before writing frontend code. | `POST /v1/images/generations` |
| [`icon-and-svg-curator`](./skills/icon-and-svg-curator/SKILL.md) | Source crisp vector brand logos (thesvg.org first), audit inline SVGs for viewBox/accessibility hygiene, and eliminate generic AI sparkle placeholder icons. | `Local Code / Vector` |
| [`isometric-diagram-art`](./skills/isometric-diagram-art/SKILL.md) | Generate clean isometric architecture tiles, modular hardware dioramas, and transparent illustration cards via Nano Banana 3 and FLUX 3.1 on https://api.reapi.ai. | `POST /v1/images/generations` |
| [`thumbnail-ctr-studio`](./skills/thumbnail-ctr-studio/SKILL.md) | Design high-contrast 16:9 YouTube thumbnails and blog hero covers combining focused visual metaphors from api.reapi.ai with bold, mobile-legible composition. | `POST /v1/images/generations` |
| [`photo-color-grading`](./skills/photo-color-grading/SKILL.md) | Match color temperature, tonal curve, and studio polish across mixed product/team photos using image editing on api.reapi.ai plus deterministic ImageMagick LUT passes. | `POST /v1/images/generations` |
| [`youtube-creator-thumbnail`](./skills/youtube-creator-thumbnail/SKILL.md) | Craft thumb-stopping 16:9 tech & creator YouTube thumbnails following the 3-element focal rule, strong figure-ground separation, and 160px mobile legibility checks on api.reapi.ai. | `POST /v1/images/generations` |
| [`editorial-og-card-art`](./skills/editorial-og-card-art/SKILL.md) | Create warm, friendly flat-editorial and geometric-pastel OpenGraph share cards (1200x630) with custom api.reapi.ai spot illustrations that make X/Slack/Discord links stand out. | `POST /v1/images/generations` |
| [`visual-knowledge-map`](./skills/visual-knowledge-map/SKILL.md) | Distill dense essays, system architectures, or research papers into crisp high-resolution visual trace maps and editorial infographic posters combining Claude 5.6 synthesis + 4K api.reapi.ai art. | `POST /v1/images/generations` |
| [`stylized-avatar-studio`](./skills/stylized-avatar-studio/SKILL.md) | Generate cohesive sets of 6–12 stylized avatars, dot-matrix / ceramic / risograph portraits, or brand mascots with locked lighting, framing, and transparent PNGs on api.reapi.ai. | `POST /v1/images/generations` |
| [`editorial-photo-series`](./skills/editorial-photo-series/SKILL.md) | Art-direct a cohesive 4–8 frame editorial photography series (locked 35mm/85mm lens, natural light temperature, wardrobe, and color grade) using FLUX 3.1 Image and Seedream 5.5 on api.reapi.ai. | `POST /v1/images/generations` |

### Audio, Music & Speech (8)

| Skill | Summary | Interface |
| --- | --- | --- |
| [`reapi-suno-music`](./skills/reapi-suno-music/SKILL.md) | Generate full vocal tracks, instrumental video BGM, jingles, covers, and custom-lyric songs in MP3, WAV, or FLAC. | `POST /v1/audio/generations` |
| [`reapi-voiceover-tts`](./skills/reapi-voiceover-tts/SKILL.md) | Synthesize expressive narration and demo voiceovers with inline pause markers (<#0.5#>), speed, pitch, and MP3 bitrate controls. | `POST /v1/audio/generations` |
| [`reapi-audio-stems-asr`](./skills/reapi-audio-stems-asr/SKILL.md) | Transcribe long-form audio with MiniMax ASR 1.0 ($0.187/hr) or isolate vocals, clean noisy dialogue, and split multistem tracks. | `POST /v1/audio/transcriptions` |
| [`music-prompt-architect`](./skills/music-prompt-architect/SKILL.md) | Craft structured genre, instrumentation, BPM, vocal timbre, and `[Verse]/[Chorus]` lyric prompts tailored for Suno V6.1 and Mureka V9 on https://api.reapi.ai/v1/audio/generations. | `POST /v1/audio/generations` |
| [`podcast-post-production`](./skills/podcast-post-production/SKILL.md) | Denoise speech (`audio-voice-clean`), transcribe episodes (`asr-1.0`, $0.187/hr), and generate timestamped chapters & show notes with Claude Sonnet 5.6 on https://api.reapi.ai. | `POST /v1/audio/transcriptions` |
| [`video-bgm-scoring`](./skills/video-bgm-scoring/SKILL.md) | Generate voiceover-friendly instrumental BGM via Suno V6.1 on api.reapi.ai and apply FFmpeg spectral/sidechain ducking so narration always cuts through. | `POST /v1/audio/generations` |
| [`multilingual-dubbing-prep`](./skills/multilingual-dubbing-prep/SKILL.md) | Transcribe source narration (`asr-1.0`), adapt scripts to match exact slot durations in target languages (`claude-sonnet-5-6`), and synthesize localized TTS (`speech-2.8-hd`) on api.reapi.ai. | `POST /v1/audio/generations` |
| [`voice-cleanup-pipeline`](./skills/voice-cleanup-pipeline/SKILL.md) | Separate vocals (`audio-stem-separator`), clean noisy dialogue (`audio-voice-clean`), split drums/bass/vocals (`audio-multistem`), or extract backing music via api.reapi.ai. | `POST /v1/audio/generations` |

### Frontend, Motion & UI Engineering (24)

| Skill | Summary | Interface |
| --- | --- | --- |
| [`gpt-6-3-webgl-3d-scenes`](./skills/gpt-6-3-webgl-3d-scenes/SKILL.md) | Use GPT-6.3 Astra on api.reapi.ai to generate interactive 3D procedural meshes, Phong/Fresnel lighting, orbit cameras, and WebGL/Canvas product stages with zero heavy CDN dependencies. | `POST /v1/chat/completions` |
| [`gpt-6-3-3d-product-stage`](./skills/gpt-6-3-3d-product-stage/SKILL.md) | Generate interactive 3D product configurators with exploded-view CAD assembly sliders, camera pitch controls, and live enclosure finish switching using GPT-6.3 Astra on api.reapi.ai. | `POST /v1/chat/completions` |
| [`sonnet-5-6-ui-motion-reel`](./skills/sonnet-5-6-ui-motion-reel/SKILL.md) | Generate fast, high-conversion SaaS product UI reveal animations, cursor choreography, and live streaming demo stages with Claude Sonnet 5.6 ($0.80/$4.00 per 1M, -60% off list) on api.reapi.ai. | `POST /v1/messages` |
| [`gpt-6-3-3d-globe-arcs`](./skills/gpt-6-3-3d-globe-arcs/SKILL.md) | Build a 60fps interactive 3D dotted globe with animated great-circle geodesic network arcs, drag-to-orbit rotation, 3 editorial themes, and 1-click PNG / Embed export using GPT-6.3 Astra on api.reapi.ai. | `POST /v1/chat/completions` |
| [`gpt-6-3-shader-glass-bg`](./skills/gpt-6-3-shader-glass-bg/SKILL.md) | Generate tactile frosted-glass fluid caustic hero backgrounds with live speed controls, 4 editorial palettes, 1-click CSS gradient copy, and high-res PNG export via GPT-6.3 Astra on api.reapi.ai. | `POST /v1/chat/completions` |
| [`tailwind-design-system`](./skills/tailwind-design-system/SKILL.md) | Structure semantic CSS custom properties, typography scales, surface elevation, and Tailwind v4 `@theme` tokens with consistent light/dark parity. | `Local Frontend` |
| [`design-engineering-polish`](./skills/design-engineering-polish/SKILL.md) | Audit spacing rhythm, optical alignment, focus rings, hover states, and visual density to eliminate generic AI-template aesthetics. | `Local Frontend` |
| [`accessibility-wcag-audit`](./skills/accessibility-wcag-audit/SKILL.md) | Audit interactive web pages for keyboard navigation, semantic landmarks, ARIA roles, contrast ratios, reduced motion, and screen-reader labels. | `Local Frontend` |
| [`gsap-core-choreography`](./skills/gsap-core-choreography/SKILL.md) | Build GPU-composited GSAP entrance, stagger, and state transitions using `transform` and `opacity` only, with proper cleanup and reduced-motion fallbacks. | `Local Frontend` |
| [`gsap-scrolltrigger-patterns`](./skills/gsap-scrolltrigger-patterns/SKILL.md) | Implement reliable ScrollTrigger pinning, scrubbed reveals, and responsive teardown without scroll-jank or mobile viewport jumps. | `Local Frontend` |
| [`gsap-react-motion`](./skills/gsap-react-motion/SKILL.md) | Integrate GSAP safely inside React 19 and Next.js App Router client components with `useGSAP` / `gsap.context`, SSR hydration safety, and StrictMode cleanup. | `Local Frontend` |
| [`gsap-timeline-builder`](./skills/gsap-timeline-builder/SKILL.md) | Compose multi-phase interactive demos and seekable animations with named GSAP timeline labels, relative offsets, and deterministic scrubbing. | `Local Frontend` |
| [`animation-performance-review`](./skills/animation-performance-review/SKILL.md) | Audit CSS/JS animations for layout thrashing, paint storms, excessive `will-change` memory bloat, and INP/CLS regressions. | `Local Frontend` |
| [`nextjs-app-router-patterns`](./skills/nextjs-app-router-patterns/SKILL.md) | Apply clean Next.js App Router conventions: RSC data fetching, ISR revalidation, metadata/hreflang hygiene, streaming boundaries, and minimal client bundles. | `Local Frontend` |
| [`react-server-components`](./skills/react-server-components/SKILL.md) | Audit client/server module boundaries, eliminate accidental server-only imports in client bundles, and remove waterfalls with parallel Promise.all fetching. | `Local Frontend` |
| [`css-layout-architecture`](./skills/css-layout-architecture/SKILL.md) | Build resilient CSS Grid, subgrid, sticky-header data tables, and container-query layouts that never break under long text or CJK/German translations. | `Local Frontend` |
| [`responsive-design-audit`](./skills/responsive-design-audit/SKILL.md) | Systematically test and fix mobile (375px), tablet (768px), laptop (1280px), and desktop (1440px) breakpoints for tap targets, overflow, and fold density. | `Local Frontend` |
| [`design-tokens-extractor`](./skills/design-tokens-extractor/SKILL.md) | Identify repeated UI patterns across pages, extract minimal composable primitives, and document shared color/type/spacing tokens in DESIGN.md. | `Local Frontend` |
| [`landing-page-conversion-ui`](./skills/landing-page-conversion-ui/SKILL.md) | Structure high-converting developer product and tool pages: concrete above-the-fold proof, live pricing/curl snippet, honest comparison table, and clear CTA. | `Local Frontend` |
| [`playable-2d-sprite-game`](./skills/playable-2d-sprite-game/SKILL.md) | Generate transparent 2D game sprites, tilemaps, and parallax skies via Nano Banana 3, add chiptune/ambient BGM via Suno V6.1, and ship a playable 60fps HTML5 Canvas game in one pass. | `POST /v1/images/generations` |
| [`interactive-character-stage`](./skills/interactive-character-stage/SKILL.md) | Build a lively interactive web character stage with layered transparent character art, multi-expression states, pointer-tracking parallax, and MiniMax Speech 2.8 voice lines on api.reapi.ai. | `POST /v1/images/generations` |
| [`editorial-saas-landing-kit`](./skills/editorial-saas-landing-kit/SKILL.md) | Build distinctive, museum-grade SaaS landing pages (Mint Noir dark editorial or Warm Archival Paper light editorial) paired with custom art-directed api.reapi.ai hero visuals. | `POST /v1/images/generations` |
| [`interactive-3d-card-showcase`](./skills/interactive-3d-card-showcase/SKILL.md) | Build tactile 3D tilting collector cards, holographic glass specular sheen, and flip-reveal product galleries powered by GPU CSS transforms and studio renders from api.reapi.ai. | `Local Code / React` |
| [`developer-portfolio-craft`](./skills/developer-portfolio-craft/SKILL.md) | Build a quiet, print-inspired developer or design-engineer portfolio structured like architectural fieldnotes with monospace metadata rails, interactive demos, and bespoke photography. | `Local Code / Next.js` |

### Software Engineering, Data & DevOps (18)

| Skill | Summary | Interface |
| --- | --- | --- |
| [`systematic-debugging`](./skills/systematic-debugging/SKILL.md) | Diagnose production and test failures by reproducing first, isolating one variable at a time, reading actual code/logs over comments, and adding a regression test. | `Local Repo` |
| [`test-driven-development`](./skills/test-driven-development/SKILL.md) | Write minimal failing unit/integration tests for contracts and edge cases first, implement the cleanest passing code, and verify zero regressions. | `Local Repo` |
| [`verification-before-completion`](./skills/verification-before-completion/SKILL.md) | Enforce strict pre-done verification: run exact typecheck, unit tests, lint, and live HTTP/UI checks after the final edit before claiming any task complete. | `Local Repo` |
| [`spec-driven-development`](./skills/spec-driven-development/SKILL.md) | Write crisp technical specifications (goals, non-goals, data contracts, failure modes, and acceptance tests) before writing multi-file features. | `Local Repo` |
| [`implementation-plan-writer`](./skills/implementation-plan-writer/SKILL.md) | Convert an approved spec or user goal into an ordered, low-risk sequence of atomic implementation steps with per-step verification commands. | `Local Repo` |
| [`api-contract-designer`](./skills/api-contract-designer/SKILL.md) | Design clean, consistent HTTP APIs, pagination, error envelopes, idempotency headers, rate-limit headers, and OpenAPI 3.1 specs. | `Local Repo` |
| [`graphql-schema-architect`](./skills/graphql-schema-architect/SKILL.md) | Design clean GraphQL schemas with Relay connections, typed union error payloads, DataLoader N+1 prevention, and query depth/cost limits. | `Local Repo` |
| [`sql-query-optimizer`](./skills/sql-query-optimizer/SKILL.md) | Diagnose slow Postgres/MySQL queries with `EXPLAIN (ANALYZE, BUFFERS)`, design composite B-tree/partial indexes, and eliminate sequential scans and lock contention. | `Local / DB` |
| [`postgres-migration-safety`](./skills/postgres-migration-safety/SKILL.md) | Review SQL migrations for table-locking hazards (`ACCESS EXCLUSIVE`), unsafe `NOT NULL` backfills, missing `CONCURRENTLY`, and rollback safety. | `Local / DB` |
| [`git-commit-craft`](./skills/git-commit-craft/SKILL.md) | Inspect staged/unstaged diffs, split unrelated edits into atomic commits, write clear Conventional Commit messages explaining 'why', and guard against accidental secrets. | `Local Git` |
| [`pr-review-and-summary`](./skills/pr-review-and-summary/SKILL.md) | Perform high-signal PR code reviews focused on correctness, security, data races, and API contracts, or draft concise reviewer-friendly PR descriptions. | `Local Git` |
| [`release-readiness-audit`](./skills/release-readiness-audit/SKILL.md) | Run a structured pre-launch checklist across env vars, DB migrations, SEO/robots/headers, error monitoring, rate limits, and rollback plan. | `Local Repo` |
| [`branch-finish-checklist`](./skills/branch-finish-checklist/SKILL.md) | Verify clean working tree, rebase/merge readiness, test suite parity, and worktree hygiene before integrating a feature branch. | `Local Git` |
| [`safe-code-refactoring`](./skills/safe-code-refactoring/SKILL.md) | Refactor complex functions and modules incrementally with characterization tests, strict scope boundaries, and zero silent behavioral regressions. | `Local Repo` |
| [`codebase-documenter`](./skills/codebase-documenter/SKILL.md) | Write accurate API docs, architecture guides, and runbooks derived strictly from actual source code and live outputs rather than stale comments. | `Local Repo` |
| [`excalidraw-architecture-diagrams`](./skills/excalidraw-architecture-diagrams/SKILL.md) | Generate clean, valid `.excalidraw` JSON system architecture and workflow diagrams with balanced spacing, legible typography, and arrow bindings. | `Local File` |
| [`mermaid-diagram-studio`](./skills/mermaid-diagram-studio/SKILL.md) | Author syntax-verified Mermaid flowcharts, sequence diagrams, state machines, and ERDs for GitHub READMEs, technical specs, and blog posts. | `Local Markdown` |
| [`spreadsheet-and-chart-builder`](./skills/spreadsheet-and-chart-builder/SKILL.md) | Build formula-driven `.xlsx` cost models and publication-grade matplotlib/SVG comparison charts (e.g., live API pricing benchmarks from /model-prices.md). | `Local Python` |

### Content, SEO, GEO & Product Strategy (19)

| Skill | Summary | Interface |
| --- | --- | --- |
| [`opus-5-6-interactive-explainer`](./skills/opus-5-6-interactive-explainer/SKILL.md) | Turn dense technical benchmarks, pricing mechanics, or system architectures into interactive explorable explanations with live sliders and verified api.reapi.ai math via Claude Opus 5.6. | `POST /v1/messages` |
| [`reapi-humanizer-polish`](./skills/reapi-humanizer-polish/SKILL.md) | Rewrite stiff AI-sounding drafts into natural, direct human prose using the reAPI Humanizer endpoint (POST https://api.reapi.ai/v1/humanize) plus editorial de-cliché rules. | `POST /v1/humanize` |
| [`reapi-ai-content-detector`](./skills/reapi-ai-content-detector/SKILL.md) | Score long-form copy for AI-generation probability via POST https://api.reapi.ai/v1/detect (ai-text-detector, $0.089/1,000 words) and flag overly formulaic sections. | `POST /v1/detect` |
| [`reapi-longform-essay`](./skills/reapi-longform-essay/SKILL.md) | Generate structured long-form outlines and research drafts using ai-essay-writer on POST https://api.reapi.ai/v1/essay or Claude Fable 5.2 on /v1/messages. | `POST /v1/essay` |
| [`ai-seo-geo-optimizer`](./skills/ai-seo-geo-optimizer/SKILL.md) | Audit pages for traditional search and AI answer engines (Google AIO, Bing Copilot, ChatGPT, Claude, Perplexity): SSR DOM visibility, robots/WAF, llms.txt, and structured data. | `Local Audit` |
| [`programmatic-seo-architect`](./skills/programmatic-seo-architect/SKILL.md) | Design data-backed hub/spoke page architectures (pricing tables, model specs, tool directories) with genuine unique data per URL while preventing thin-content penalties. | `Local Architecture` |
| [`comparison-article-writer`](./skills/comparison-article-writer/SKILL.md) | Write objective head-to-head technical comparisons (e.g., Model A vs Model B) grounded in live /model-prices.md rates, hands-on outputs, and honest scenario routing. | `GET /model-prices.md` |
| [`alternatives-page-writer`](./skills/alternatives-page-writer/SKILL.md) | Build honest, high-converting `/alternatives/<vendor>` pages with verified pricing math, transparent feature trade-offs, and concrete migration code snippets. | `GET /model-prices.md` |
| [`listicle-content-writer`](./skills/listicle-content-writer/SKILL.md) | Write verifiable 'Top / Best N' technical roundups with explicit ranking criteria, live pricing tables, and per-pick pros, cons, and best-fit workloads. | `GET /model-prices.md` |
| [`editorial-copy-editing`](./skills/editorial-copy-editing/SKILL.md) | Tighten landing pages, docs, and blog drafts by cutting throat-clearing intros, passive voice, jargon bloat, and weak CTAs without losing technical precision. | `Local Edit` |
| [`grammar-and-clarity-pass`](./skills/grammar-and-clarity-pass/SKILL.md) | Fix grammar, tense drift, inconsistent terminology, broken Markdown syntax, and mixed-language leaks across EN/ZH/JA/KO UI strings and documentation. | `Local Edit` |
| [`markdown-editorial-layout`](./skills/markdown-editorial-layout/SKILL.md) | Format technical articles, READMEs, and MDX docs with clean heading hierarchy, scannable tables, syntax-tagged code fences, and zero CommonMark edge-case bugs. | `Local Edit` |
| [`prd-product-spec`](./skills/prd-product-spec/SKILL.md) | Write concise 1–2 page Product Requirements Documents focused on user problem, measurable success metrics, scope cuts, edge cases, and launch criteria. | `Local Doc` |
| [`lean-canvas-strategist`](./skills/lean-canvas-strategist/SKILL.md) | Map a product's problem, unfair advantage, pricing unit, acquisition channels, and kill-criteria assumptions with ruthless counterarguments. | `Local Doc` |
| [`marketing-psychology-cro`](./skills/marketing-psychology-cro/SKILL.md) | Audit developer signup, pricing, and checkout funnels for cognitive friction, unanswered trust objections, and weak activation steps. | `Local Audit` |
| [`launch-copy-and-positioning`](./skills/launch-copy-and-positioning/SKILL.md) | Draft authentic, channel-native launch posts for Hacker News (Show HN), X threads, Reddit technical communities, and Product Hunt with zero spammy fluff. | `Local Doc` |
| [`meeting-notes-and-briefs`](./skills/meeting-notes-and-briefs/SKILL.md) | Turn raw transcripts (from MiniMax ASR 1.0 on api.reapi.ai) or rough call notes into crisp decisions, owned action items, open risks, and follow-up briefs. | `POST /v1/audio/transcriptions` |
| [`narrated-report-deck`](./skills/narrated-report-deck/SKILL.md) | Transform a memo, quarterly report, or research paper into a keyboard-navigable 16:9 HTML slide deck with custom api.reapi.ai editorial illustrations and optional MiniMax Speech 2.8 narration. | `POST /v1/messages` |
| [`editorial-pitch-deck`](./skills/editorial-pitch-deck/SKILL.md) | Author a sharp 10–12 slide founder pitch deck in crisp 16:9 HTML/CSS with verified market/unit-economics tables, bold marker-highlight callouts, and bespoke api.reapi.ai visuals. | `POST /v1/messages` |

## License

MIT — see [LICENSE](./LICENSE).
