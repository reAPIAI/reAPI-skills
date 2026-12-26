# reAPI Agent Skills（100 个开源 Agent Skill）

[English](./README.md) | 简体中文 | [日本語](./README.ja.md) | [한국어](./README.ko.md)

**面向 [`https://api.reapi.ai`](https://reapi.ai) 的 100 个 MIT 开源 Agent Skills** —— 覆盖大模型路由与评测、视频生成与超分抠像、图像与建站素材、Suno V6.1 音乐与语音转写、前端动效与无障碍、后端工程与 SQL 优化、SEO/GEO 与增长写作。所有 AI 生成与模型调用统一接入 `https://api.reapi.ai`（134+ 在线模型，比官方挂牌价低 25%–65%）。

- **在线 Skills 目录页**：[reapi.ai/skills](https://reapi.ai/skills) · [reapi.ai/SKILL.md](https://reapi.ai/SKILL.md)
- **实时模型比价与计算器**：[reapi.ai/zh/model-prices](https://reapi.ai/zh/model-prices)
- **远程 MCP 服务器**：`https://api.reapi.ai/api/mcp`

## 一键安装

```bash
npx skills add reAPIAI/reAPI-skills
```

Claude Code 插件市场：

```bash
/plugin marketplace add https://github.com/reAPIAI/reAPI-skills.git
/plugin install reapi-skills
```

配置密钥（[获取 API Key](https://reapi.ai/settings/apikeys)）：

```bash
export REAPI_API_KEY="rk_live_xxx"
```

## 全部 100 个 Skill 分类索引

### Core Gateway & CLI（3）

[`reapi`](./skills/reapi/SKILL.md) · [`reapi-mcp-setup`](./skills/reapi-mcp-setup/SKILL.md) · [`reapi-batch-runner`](./skills/reapi-batch-runner/SKILL.md)

### LLM & AI Engineering（15）

[`reapi-claude-router`](./skills/reapi-claude-router/SKILL.md) · [`reapi-llm-arena`](./skills/reapi-llm-arena/SKILL.md) · [`reapi-prompt-cost-audit`](./skills/reapi-prompt-cost-audit/SKILL.md) · [`gemini-api-workflows`](./skills/gemini-api-workflows/SKILL.md) · [`openai-responses-migration`](./skills/openai-responses-migration/SKILL.md) · [`prompt-caching-optimizer`](./skills/prompt-caching-optimizer/SKILL.md) · [`structured-output-schemas`](./skills/structured-output-schemas/SKILL.md) · [`agentic-eval-harness`](./skills/agentic-eval-harness/SKILL.md) · [`rag-hybrid-search`](./skills/rag-hybrid-search/SKILL.md) · [`langchain-architecture`](./skills/langchain-architecture/SKILL.md) · [`vector-index-tuning`](./skills/vector-index-tuning/SKILL.md) · [`claude-md-architect`](./skills/claude-md-architect/SKILL.md) · [`claude-automation-audit`](./skills/claude-automation-audit/SKILL.md) · [`mcp-server-builder`](./skills/mcp-server-builder/SKILL.md) · [`multi-agent-orchestration`](./skills/multi-agent-orchestration/SKILL.md)

### Video & Motion（14）

[`reapi-video-gen`](./skills/reapi-video-gen/SKILL.md) · [`reapi-product-spin-video`](./skills/reapi-product-spin-video/SKILL.md) · [`reapi-video-upscaler`](./skills/reapi-video-upscaler/SKILL.md) · [`reapi-video-bg-remover`](./skills/reapi-video-bg-remover/SKILL.md) · [`video-storyboard-director`](./skills/video-storyboard-director/SKILL.md) · [`short-form-video-scripts`](./skills/short-form-video-scripts/SKILL.md) · [`captions-and-subtitles`](./skills/captions-and-subtitles/SKILL.md) · [`html-video-production`](./skills/html-video-production/SKILL.md) · [`manim-math-animator`](./skills/manim-math-animator/SKILL.md) · [`video-motion-transfer`](./skills/video-motion-transfer/SKILL.md) · [`glitch-title-motion`](./skills/glitch-title-motion/SKILL.md) · [`cinematic-light-leak`](./skills/cinematic-light-leak/SKILL.md) · [`product-demo-video`](./skills/product-demo-video/SKILL.md) · [`social-ad-video-remaker`](./skills/social-ad-video-remaker/SKILL.md)

### Image & Visual Design（12）

[`reapi-image-gen`](./skills/reapi-image-gen/SKILL.md) · [`reapi-web-assets`](./skills/reapi-web-assets/SKILL.md) · [`reapi-ecommerce-packshot`](./skills/reapi-ecommerce-packshot/SKILL.md) · [`reapi-photo-restore`](./skills/reapi-photo-restore/SKILL.md) · [`imagemagick-batch-ops`](./skills/imagemagick-batch-ops/SKILL.md) · [`og-card-generator`](./skills/og-card-generator/SKILL.md) · [`brand-kit-visuals`](./skills/brand-kit-visuals/SKILL.md) · [`ui-mockup-prototyper`](./skills/ui-mockup-prototyper/SKILL.md) · [`icon-and-svg-curator`](./skills/icon-and-svg-curator/SKILL.md) · [`isometric-diagram-art`](./skills/isometric-diagram-art/SKILL.md) · [`thumbnail-ctr-studio`](./skills/thumbnail-ctr-studio/SKILL.md) · [`photo-color-grading`](./skills/photo-color-grading/SKILL.md)

### Audio & Music（8）

[`reapi-suno-music`](./skills/reapi-suno-music/SKILL.md) · [`reapi-voiceover-tts`](./skills/reapi-voiceover-tts/SKILL.md) · [`reapi-audio-stems-asr`](./skills/reapi-audio-stems-asr/SKILL.md) · [`music-prompt-architect`](./skills/music-prompt-architect/SKILL.md) · [`podcast-post-production`](./skills/podcast-post-production/SKILL.md) · [`video-bgm-scoring`](./skills/video-bgm-scoring/SKILL.md) · [`multilingual-dubbing-prep`](./skills/multilingual-dubbing-prep/SKILL.md) · [`voice-cleanup-pipeline`](./skills/voice-cleanup-pipeline/SKILL.md)

### Frontend, UI & Motion Dev（14）

[`tailwind-design-system`](./skills/tailwind-design-system/SKILL.md) · [`design-engineering-polish`](./skills/design-engineering-polish/SKILL.md) · [`accessibility-wcag-audit`](./skills/accessibility-wcag-audit/SKILL.md) · [`gsap-core-choreography`](./skills/gsap-core-choreography/SKILL.md) · [`gsap-scrolltrigger-patterns`](./skills/gsap-scrolltrigger-patterns/SKILL.md) · [`gsap-react-motion`](./skills/gsap-react-motion/SKILL.md) · [`gsap-timeline-builder`](./skills/gsap-timeline-builder/SKILL.md) · [`animation-performance-review`](./skills/animation-performance-review/SKILL.md) · [`nextjs-app-router-patterns`](./skills/nextjs-app-router-patterns/SKILL.md) · [`react-server-components`](./skills/react-server-components/SKILL.md) · [`css-layout-architecture`](./skills/css-layout-architecture/SKILL.md) · [`responsive-design-audit`](./skills/responsive-design-audit/SKILL.md) · [`design-tokens-extractor`](./skills/design-tokens-extractor/SKILL.md) · [`landing-page-conversion-ui`](./skills/landing-page-conversion-ui/SKILL.md)

### Software Engineering & Data（18）

[`systematic-debugging`](./skills/systematic-debugging/SKILL.md) · [`test-driven-development`](./skills/test-driven-development/SKILL.md) · [`verification-before-completion`](./skills/verification-before-completion/SKILL.md) · [`spec-driven-development`](./skills/spec-driven-development/SKILL.md) · [`implementation-plan-writer`](./skills/implementation-plan-writer/SKILL.md) · [`api-contract-designer`](./skills/api-contract-designer/SKILL.md) · [`graphql-schema-architect`](./skills/graphql-schema-architect/SKILL.md) · [`sql-query-optimizer`](./skills/sql-query-optimizer/SKILL.md) · [`postgres-migration-safety`](./skills/postgres-migration-safety/SKILL.md) · [`git-commit-craft`](./skills/git-commit-craft/SKILL.md) · [`pr-review-and-summary`](./skills/pr-review-and-summary/SKILL.md) · [`release-readiness-audit`](./skills/release-readiness-audit/SKILL.md) · [`branch-finish-checklist`](./skills/branch-finish-checklist/SKILL.md) · [`safe-code-refactoring`](./skills/safe-code-refactoring/SKILL.md) · [`codebase-documenter`](./skills/codebase-documenter/SKILL.md) · [`excalidraw-architecture-diagrams`](./skills/excalidraw-architecture-diagrams/SKILL.md) · [`mermaid-diagram-studio`](./skills/mermaid-diagram-studio/SKILL.md) · [`spreadsheet-and-chart-builder`](./skills/spreadsheet-and-chart-builder/SKILL.md)

### SEO, Content & Growth（16）

[`reapi-humanizer-polish`](./skills/reapi-humanizer-polish/SKILL.md) · [`reapi-ai-content-detector`](./skills/reapi-ai-content-detector/SKILL.md) · [`reapi-longform-essay`](./skills/reapi-longform-essay/SKILL.md) · [`ai-seo-geo-optimizer`](./skills/ai-seo-geo-optimizer/SKILL.md) · [`programmatic-seo-architect`](./skills/programmatic-seo-architect/SKILL.md) · [`comparison-article-writer`](./skills/comparison-article-writer/SKILL.md) · [`alternatives-page-writer`](./skills/alternatives-page-writer/SKILL.md) · [`listicle-content-writer`](./skills/listicle-content-writer/SKILL.md) · [`editorial-copy-editing`](./skills/editorial-copy-editing/SKILL.md) · [`grammar-and-clarity-pass`](./skills/grammar-and-clarity-pass/SKILL.md) · [`markdown-editorial-layout`](./skills/markdown-editorial-layout/SKILL.md) · [`prd-product-spec`](./skills/prd-product-spec/SKILL.md) · [`lean-canvas-strategist`](./skills/lean-canvas-strategist/SKILL.md) · [`marketing-psychology-cro`](./skills/marketing-psychology-cro/SKILL.md) · [`launch-copy-and-positioning`](./skills/launch-copy-and-positioning/SKILL.md) · [`meeting-notes-and-briefs`](./skills/meeting-notes-and-briefs/SKILL.md)

## 许可证

MIT — 详见 [LICENSE](./LICENSE)。
