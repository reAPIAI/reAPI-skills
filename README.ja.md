# reAPI Agent Skills（日本語）

[English](./README.md) | [简体中文](./README.zh-CN.md) | 日本語 | [한국어](./README.ko.md)

**[`https://api.reapi.ai`](https://reapi.ai/ja) 向けの 15 個のオープンソース Agent Skills**。1 つの `REAPI_API_KEY` で Claude Code・Cursor・Codex・Gemini CLI・Antigravity から **134 以上のモデル**（Claude 5.6 / GPT-6.x / Gemini / DeepSeek、画像・動画・Suno V6.1 音楽・音声認識）を**公式価格より 25%〜65% 安く**呼び出せます。

- **リアルタイム料金比較**: [reapi.ai/ja/model-prices](https://reapi.ai/ja/model-prices)（[Markdown](https://reapi.ai/model-prices.md)）
- **Skills ディレクトリ**: [reapi.ai/ja/skills](https://reapi.ai/ja/skills) · [reapi.ai/SKILL.md](https://reapi.ai/SKILL.md)
- **API ゲートウェイ**: `https://api.reapi.ai` · **MCP**: `https://api.reapi.ai/api/mcp`

## クイックインストール

```bash
# npx skills（Claude Code / Cursor / Codex / Gemini CLI）
npx skills add reAPIAI/reAPI-skills

# Claude Code プラグイン
/plugin marketplace add https://github.com/reAPIAI/reAPI-skills.git
/plugin install reapi-skills
```

[reapi.ai/settings/apikeys](https://reapi.ai/settings/apikeys) でキーを発行し、`export REAPI_API_KEY="rk_live_xxx"` を設定して利用してください。

## 収録スキル一覧（15）

- **コア**: [`reapi`](./skills/reapi/SKILL.md)（統合ゲートウェイ + Python CLI）
- **LLM**: [`reapi-claude-router`](./skills/reapi-claude-router/SKILL.md) · [`reapi-llm-arena`](./skills/reapi-llm-arena/SKILL.md) · [`reapi-prompt-cost-audit`](./skills/reapi-prompt-cost-audit/SKILL.md)
- **動画**: [`reapi-video-gen`](./skills/reapi-video-gen/SKILL.md) · [`reapi-product-spin-video`](./skills/reapi-product-spin-video/SKILL.md) · [`reapi-video-upscaler`](./skills/reapi-video-upscaler/SKILL.md) · [`reapi-video-bg-remover`](./skills/reapi-video-bg-remover/SKILL.md)
- **画像**: [`reapi-image-gen`](./skills/reapi-image-gen/SKILL.md) · [`reapi-web-assets`](./skills/reapi-web-assets/SKILL.md) · [`reapi-ecommerce-packshot`](./skills/reapi-ecommerce-packshot/SKILL.md) · [`reapi-photo-restore`](./skills/reapi-photo-restore/SKILL.md)
- **音楽・音声**: [`reapi-suno-music`](./skills/reapi-suno-music/SKILL.md) · [`reapi-voiceover-tts`](./skills/reapi-voiceover-tts/SKILL.md) · [`reapi-audio-stems-asr`](./skills/reapi-audio-stems-asr/SKILL.md)

## ライセンス

MIT — [LICENSE](./LICENSE)
