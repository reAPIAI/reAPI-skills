# reAPI Agent Skills

[English](./README.md) | 简体中文 | [日本語](./README.ja.md) | [한국어](./README.ko.md)

**面向 [`https://api.reapi.ai`](https://reapi.ai) 的 MIT 开源 Agent Skills** —— 覆盖 **GPT-6.3 Astra 3D/WebGL 与视频工作流**、**Claude Opus 5.6 / Sonnet 5.6 动态讲解与 UI 动画**、高传播创意成品与全模态工程 Skill，统一接入 `https://api.reapi.ai`（134+ 在线模型，比官方挂牌价低 25%–65%）。

- **在线 Skills 目录与可交互成品**：[reapi.ai/skills](https://reapi.ai/skills) · [reapi.ai/skills/gallery](https://reapi.ai/skills/gallery)
- **实时模型比价**：[reapi.ai/zh/model-prices](https://reapi.ai/zh/model-prices)

```bash
npx skills add reAPIAI/reAPI-skills
```

## 全部 Skill 分类索引（当前 126 个）

### Core Gateway & MCP（4）

[`reapi`](./skills/reapi/SKILL.md) · [`reapi-mcp-setup`](./skills/reapi-mcp-setup/SKILL.md) · [`reapi-batch-runner`](./skills/reapi-batch-runner/SKILL.md) · [`no-terminal-reapi-setup`](./skills/no-terminal-reapi-setup/SKILL.md)

### LLMs, Routing & Agent Frameworks（15）

[`reapi-claude-router`](./skills/reapi-claude-router/SKILL.md) · [`reapi-llm-arena`](./skills/reapi-llm-arena/SKILL.md) · [`reapi-prompt-cost-audit`](./skills/reapi-prompt-cost-audit/SKILL.md) · [`gemini-api-workflows`](./skills/gemini-api-workflows/SKILL.md) · [`openai-responses-migration`](./skills/openai-responses-migration/SKILL.md) · [`prompt-caching-optimizer`](./skills/prompt-caching-optimizer/SKILL.md) · [`structured-output-schemas`](./skills/structured-output-schemas/SKILL.md) · [`agentic-eval-harness`](./skills/agentic-eval-harness/SKILL.md) · [`rag-hybrid-search`](./skills/rag-hybrid-search/SKILL.md) · [`langchain-architecture`](./skills/langchain-architecture/SKILL.md) · [`vector-index-tuning`](./skills/vector-index-tuning/SKILL.md) · [`claude-md-architect`](./skills/claude-md-architect/SKILL.md) · [`claude-automation-audit`](./skills/claude-automation-audit/SKILL.md) · [`mcp-server-builder`](./skills/mcp-server-builder/SKILL.md) · [`multi-agent-orchestration`](./skills/multi-agent-orchestration/SKILL.md)

### Video & Motion AI（23）

[`gpt-6-3-video-motion-director`](./skills/gpt-6-3-video-motion-director/SKILL.md) · [`opus-5-6-kinetic-video`](./skills/opus-5-6-kinetic-video/SKILL.md) · [`reapi-video-gen`](./skills/reapi-video-gen/SKILL.md) · [`reapi-product-spin-video`](./skills/reapi-product-spin-video/SKILL.md) · [`reapi-video-upscaler`](./skills/reapi-video-upscaler/SKILL.md) · [`reapi-video-bg-remover`](./skills/reapi-video-bg-remover/SKILL.md) · [`video-storyboard-director`](./skills/video-storyboard-director/SKILL.md) · [`short-form-video-scripts`](./skills/short-form-video-scripts/SKILL.md) · [`captions-and-subtitles`](./skills/captions-and-subtitles/SKILL.md) · [`html-video-production`](./skills/html-video-production/SKILL.md) · [`manim-math-animator`](./skills/manim-math-animator/SKILL.md) · [`video-motion-transfer`](./skills/video-motion-transfer/SKILL.md) · [`glitch-title-motion`](./skills/glitch-title-motion/SKILL.md) · [`cinematic-light-leak`](./skills/cinematic-light-leak/SKILL.md) · [`product-demo-video`](./skills/product-demo-video/SKILL.md) · [`social-ad-video-remaker`](./skills/social-ad-video-remaker/SKILL.md) · [`paper-cutout-story-video`](./skills/paper-cutout-story-video/SKILL.md) · [`plush-mascot-launch-video`](./skills/plush-mascot-launch-video/SKILL.md) · [`match-cut-product-launch`](./skills/match-cut-product-launch/SKILL.md) · [`app-promo-3d-showcase`](./skills/app-promo-3d-showcase/SKILL.md) · [`retro-cinema-music-video`](./skills/retro-cinema-music-video/SKILL.md) · [`kinetic-word-by-word-film`](./skills/kinetic-word-by-word-film/SKILL.md) · [`sticker-pop-social-reel`](./skills/sticker-pop-social-reel/SKILL.md)

### Image & Visual Design（17）

[`reapi-image-gen`](./skills/reapi-image-gen/SKILL.md) · [`reapi-web-assets`](./skills/reapi-web-assets/SKILL.md) · [`reapi-ecommerce-packshot`](./skills/reapi-ecommerce-packshot/SKILL.md) · [`reapi-photo-restore`](./skills/reapi-photo-restore/SKILL.md) · [`imagemagick-batch-ops`](./skills/imagemagick-batch-ops/SKILL.md) · [`og-card-generator`](./skills/og-card-generator/SKILL.md) · [`brand-kit-visuals`](./skills/brand-kit-visuals/SKILL.md) · [`ui-mockup-prototyper`](./skills/ui-mockup-prototyper/SKILL.md) · [`icon-and-svg-curator`](./skills/icon-and-svg-curator/SKILL.md) · [`isometric-diagram-art`](./skills/isometric-diagram-art/SKILL.md) · [`thumbnail-ctr-studio`](./skills/thumbnail-ctr-studio/SKILL.md) · [`photo-color-grading`](./skills/photo-color-grading/SKILL.md) · [`youtube-creator-thumbnail`](./skills/youtube-creator-thumbnail/SKILL.md) · [`editorial-og-card-art`](./skills/editorial-og-card-art/SKILL.md) · [`visual-knowledge-map`](./skills/visual-knowledge-map/SKILL.md) · [`stylized-avatar-studio`](./skills/stylized-avatar-studio/SKILL.md) · [`editorial-photo-series`](./skills/editorial-photo-series/SKILL.md)

### Audio, Music & Speech（8）

[`reapi-suno-music`](./skills/reapi-suno-music/SKILL.md) · [`reapi-voiceover-tts`](./skills/reapi-voiceover-tts/SKILL.md) · [`reapi-audio-stems-asr`](./skills/reapi-audio-stems-asr/SKILL.md) · [`music-prompt-architect`](./skills/music-prompt-architect/SKILL.md) · [`podcast-post-production`](./skills/podcast-post-production/SKILL.md) · [`video-bgm-scoring`](./skills/video-bgm-scoring/SKILL.md) · [`multilingual-dubbing-prep`](./skills/multilingual-dubbing-prep/SKILL.md) · [`voice-cleanup-pipeline`](./skills/voice-cleanup-pipeline/SKILL.md)

### Frontend, Motion & UI Engineering（22）

[`gpt-6-3-webgl-3d-scenes`](./skills/gpt-6-3-webgl-3d-scenes/SKILL.md) · [`gpt-6-3-3d-product-stage`](./skills/gpt-6-3-3d-product-stage/SKILL.md) · [`sonnet-5-6-ui-motion-reel`](./skills/sonnet-5-6-ui-motion-reel/SKILL.md) · [`tailwind-design-system`](./skills/tailwind-design-system/SKILL.md) · [`design-engineering-polish`](./skills/design-engineering-polish/SKILL.md) · [`accessibility-wcag-audit`](./skills/accessibility-wcag-audit/SKILL.md) · [`gsap-core-choreography`](./skills/gsap-core-choreography/SKILL.md) · [`gsap-scrolltrigger-patterns`](./skills/gsap-scrolltrigger-patterns/SKILL.md) · [`gsap-react-motion`](./skills/gsap-react-motion/SKILL.md) · [`gsap-timeline-builder`](./skills/gsap-timeline-builder/SKILL.md) · [`animation-performance-review`](./skills/animation-performance-review/SKILL.md) · [`nextjs-app-router-patterns`](./skills/nextjs-app-router-patterns/SKILL.md) · [`react-server-components`](./skills/react-server-components/SKILL.md) · [`css-layout-architecture`](./skills/css-layout-architecture/SKILL.md) · [`responsive-design-audit`](./skills/responsive-design-audit/SKILL.md) · [`design-tokens-extractor`](./skills/design-tokens-extractor/SKILL.md) · [`landing-page-conversion-ui`](./skills/landing-page-conversion-ui/SKILL.md) · [`playable-2d-sprite-game`](./skills/playable-2d-sprite-game/SKILL.md) · [`interactive-character-stage`](./skills/interactive-character-stage/SKILL.md) · [`editorial-saas-landing-kit`](./skills/editorial-saas-landing-kit/SKILL.md) · [`interactive-3d-card-showcase`](./skills/interactive-3d-card-showcase/SKILL.md) · [`developer-portfolio-craft`](./skills/developer-portfolio-craft/SKILL.md)

### Software Engineering, Data & DevOps（18）

[`systematic-debugging`](./skills/systematic-debugging/SKILL.md) · [`test-driven-development`](./skills/test-driven-development/SKILL.md) · [`verification-before-completion`](./skills/verification-before-completion/SKILL.md) · [`spec-driven-development`](./skills/spec-driven-development/SKILL.md) · [`implementation-plan-writer`](./skills/implementation-plan-writer/SKILL.md) · [`api-contract-designer`](./skills/api-contract-designer/SKILL.md) · [`graphql-schema-architect`](./skills/graphql-schema-architect/SKILL.md) · [`sql-query-optimizer`](./skills/sql-query-optimizer/SKILL.md) · [`postgres-migration-safety`](./skills/postgres-migration-safety/SKILL.md) · [`git-commit-craft`](./skills/git-commit-craft/SKILL.md) · [`pr-review-and-summary`](./skills/pr-review-and-summary/SKILL.md) · [`release-readiness-audit`](./skills/release-readiness-audit/SKILL.md) · [`branch-finish-checklist`](./skills/branch-finish-checklist/SKILL.md) · [`safe-code-refactoring`](./skills/safe-code-refactoring/SKILL.md) · [`codebase-documenter`](./skills/codebase-documenter/SKILL.md) · [`excalidraw-architecture-diagrams`](./skills/excalidraw-architecture-diagrams/SKILL.md) · [`mermaid-diagram-studio`](./skills/mermaid-diagram-studio/SKILL.md) · [`spreadsheet-and-chart-builder`](./skills/spreadsheet-and-chart-builder/SKILL.md)

### Content, SEO, GEO & Product Strategy（19）

[`opus-5-6-interactive-explainer`](./skills/opus-5-6-interactive-explainer/SKILL.md) · [`reapi-humanizer-polish`](./skills/reapi-humanizer-polish/SKILL.md) · [`reapi-ai-content-detector`](./skills/reapi-ai-content-detector/SKILL.md) · [`reapi-longform-essay`](./skills/reapi-longform-essay/SKILL.md) · [`ai-seo-geo-optimizer`](./skills/ai-seo-geo-optimizer/SKILL.md) · [`programmatic-seo-architect`](./skills/programmatic-seo-architect/SKILL.md) · [`comparison-article-writer`](./skills/comparison-article-writer/SKILL.md) · [`alternatives-page-writer`](./skills/alternatives-page-writer/SKILL.md) · [`listicle-content-writer`](./skills/listicle-content-writer/SKILL.md) · [`editorial-copy-editing`](./skills/editorial-copy-editing/SKILL.md) · [`grammar-and-clarity-pass`](./skills/grammar-and-clarity-pass/SKILL.md) · [`markdown-editorial-layout`](./skills/markdown-editorial-layout/SKILL.md) · [`prd-product-spec`](./skills/prd-product-spec/SKILL.md) · [`lean-canvas-strategist`](./skills/lean-canvas-strategist/SKILL.md) · [`marketing-psychology-cro`](./skills/marketing-psychology-cro/SKILL.md) · [`launch-copy-and-positioning`](./skills/launch-copy-and-positioning/SKILL.md) · [`meeting-notes-and-briefs`](./skills/meeting-notes-and-briefs/SKILL.md) · [`narrated-report-deck`](./skills/narrated-report-deck/SKILL.md) · [`editorial-pitch-deck`](./skills/editorial-pitch-deck/SKILL.md)

## 许可证

MIT — 详见 [LICENSE](./LICENSE)。
