# reAPI Agent Skills (한국어)

[English](./README.md) | [简体中文](./README.zh-CN.md) | [日本語](./README.ja.md) | 한국어

**[`https://api.reapi.ai`](https://reapi.ai/ko)용 오픈소스 Agent Skills 15종** — 하나의 `REAPI_API_KEY`로 Claude Code, Cursor, Codex, Gemini CLI, Antigravity에서 **134개 이상의 라이브 모델**(Claude 5.6, GPT-6.x, Gemini, DeepSeek, 이미지, 비디오, Suno V6.1 음악, 음성 합성 및 인식)을 **공식 정가 대비 25%–65% 저렴하게** 호출할 수 있습니다.

- **실시간 가격 비교 & 계산기**: [reapi.ai/ko/model-prices](https://reapi.ai/ko/model-prices) ([Markdown](https://reapi.ai/model-prices.md))
- **Skills 디렉터리**: [reapi.ai/ko/skills](https://reapi.ai/ko/skills) · [reapi.ai/SKILL.md](https://reapi.ai/SKILL.md)
- **게이트웨이 URL**: `https://api.reapi.ai` · **MCP 서버**: `https://api.reapi.ai/api/mcp`

## 빠른 설치

```bash
# npx skills (Claude Code / Cursor / Codex / Gemini CLI)
npx skills add reAPIAI/reAPI-skills

# Claude Code 플러그인
/plugin marketplace add https://github.com/reAPIAI/reAPI-skills.git
/plugin install reapi-skills
```

[reapi.ai/settings/apikeys](https://reapi.ai/settings/apikeys)에서 API 키를 발급받아 `export REAPI_API_KEY="rk_live_xxx"`로 설정하세요.

## 포함된 스킬 (15개)

- **코어**: [`reapi`](./skills/reapi/SKILL.md) (통합 게이트웨이 + Python CLI)
- **LLM**: [`reapi-claude-router`](./skills/reapi-claude-router/SKILL.md) · [`reapi-llm-arena`](./skills/reapi-llm-arena/SKILL.md) · [`reapi-prompt-cost-audit`](./skills/reapi-prompt-cost-audit/SKILL.md)
- **비디오**: [`reapi-video-gen`](./skills/reapi-video-gen/SKILL.md) · [`reapi-product-spin-video`](./skills/reapi-product-spin-video/SKILL.md) · [`reapi-video-upscaler`](./skills/reapi-video-upscaler/SKILL.md) · [`reapi-video-bg-remover`](./skills/reapi-video-bg-remover/SKILL.md)
- **이미지**: [`reapi-image-gen`](./skills/reapi-image-gen/SKILL.md) · [`reapi-web-assets`](./skills/reapi-web-assets/SKILL.md) · [`reapi-ecommerce-packshot`](./skills/reapi-ecommerce-packshot/SKILL.md) · [`reapi-photo-restore`](./skills/reapi-photo-restore/SKILL.md)
- **오디오·음악**: [`reapi-suno-music`](./skills/reapi-suno-music/SKILL.md) · [`reapi-voiceover-tts`](./skills/reapi-voiceover-tts/SKILL.md) · [`reapi-audio-stems-asr`](./skills/reapi-audio-stems-asr/SKILL.md)

## 라이선스

MIT — [LICENSE](./LICENSE)
