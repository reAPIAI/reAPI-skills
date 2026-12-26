# reAPI Agent Skills（中文说明）

[English](./README.md) | 简体中文 | [日本語](./README.ja.md) | [한국어](./README.ko.md)

**面向 [`https://api.reapi.ai`](https://reapi.ai/zh) 的 15 个开源 Agent Skills** —— 用一把 `REAPI_API_KEY`，让 Claude Code、Cursor、Codex、Gemini CLI、Antigravity 等 AI 代理直接调用 **134+ 款在线模型**（覆盖大模型、图像、视频、音乐音频、语音转写），价格**比官方挂牌价低 25%–65%**。

- **实时比价与月度成本计算器**：[reapi.ai/zh/model-prices](https://reapi.ai/zh/model-prices)（纯文本版：[model-prices.md](https://reapi.ai/model-prices.md)）
- **Skills 中心与一句话接入**：[reapi.ai/zh/skills](https://reapi.ai/zh/skills) · [reapi.ai/SKILL.md](https://reapi.ai/SKILL.md)
- **统一网关地址**：`https://api.reapi.ai` · **MCP 端点**：`https://api.reapi.ai/api/mcp`

---

## 快速安装

### 方式一：`npx skills` 一键安装（推荐）

```bash
npx skills add reAPIAI/reAPI-skills
```

按需安装单个场景 Skill：

```bash
npx skills add reAPIAI/reAPI-skills --skill reapi-claude-router
```

### 方式二：Claude Code 插件市场

```bash
/plugin marketplace add https://github.com/reAPIAI/reAPI-skills.git
/plugin install reapi-skills
```

### 方式三：直接在对话中配置

把下面这句话发给你的 AI 编程助手即可：

```text
Set up https://reapi.ai/SKILL.md
```

### 配置 API Key

1. 在 [reapi.ai/settings/apikeys](https://reapi.ai/settings/apikeys) 创建密钥（`$1 = 1,000` 预付积分，无月费、积分永不过期）。
2. 在终端导出环境变量：

```bash
export REAPI_API_KEY="rk_live_xxx"
```

---

## 全部 15 个内置 Skill

| 分类 | Skill 名称 | 核心能力 | 主要模型 |
| --- | --- | --- | --- |
| **总入口** | [`reapi`](./skills/reapi/SKILL.md) | 统一网关 Skill + 零依赖 Python CLI（实时查价、拉 Schema、调 LLM/图/视频/音频） | 全站 134+ 在线模型 |
| **LLM 路由** | [`reapi-claude-router`](./skills/reapi-claude-router/SKILL.md) | Claude Code / Anthropic SDK / Cursor 接入原生 `/v1/messages`，直降 60% | `claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5` |
| **LLM 评测** | [`reapi-llm-arena`](./skills/reapi-llm-arena/SKILL.md) | 同 Prompt 多模型横评，实测耗时、Token 与真实花费 | `claude-opus-5-6`, `gpt-6.3-astra`, `gemini-helium`, `deepseek-v4.1-flash-1214` |
| **成本审计** | [`reapi-prompt-cost-audit`](./skills/reapi-prompt-cost-audit/SKILL.md) | 零调用成本测算月度账单、Prompt Cache 省钱回本与分层路由方案 | 全部 39+ LLM（直读 `/model-prices.md`） |
| **视频生成** | [`reapi-video-gen`](./skills/reapi-video-gen/SKILL.md) | 文生视频、图生视频与参考动作迁移工作流 | `seedance-2-6`, `kling-4-5-preview`, `veo3.1-quality`, `kling-v3-motion-control` |
| **电商 360°** | [`reapi-product-spin-video`](./skills/reapi-product-spin-video/SKILL.md) | 单张商品图转棚拍静物图 + 360° 旋转展示视频 | `nano-banana-3` + `kling-4-5-preview` |
| **视频超分** | [`reapi-video-upscaler`](./skills/reapi-video-upscaler/SKILL.md) | 2x/4x 视频神经超分辨率与画质修复 | `topaz-video-upscaler`, `enhance-video-1.0` |
| **视频抠像** | [`reapi-video-bg-remover`](./skills/reapi-video-bg-remover/SKILL.md) | 透明通道 WebM/VP9 视频去背景与换底 | `video-background-remover` |
| **图像生成** | [`reapi-image-gen`](./skills/reapi-image-gen/SKILL.md) | 按透明底、排版文字、写实质感与成本自动选型生图 | `nano-banana-3`, `gpt-image-2.6-flare-official`, `doubao-seedream-5-5`, `flux-3.1-image` |
| **建站配图** | [`reapi-web-assets`](./skills/reapi-web-assets/SKILL.md) | 对齐项目设计 Token 生成落地页主视觉、封面与透明素材并转 WebP | `nano-banana-3`, `doubao-seedream-5-5`, `flux-3.1-image` |
| **电商棚拍** | [`reapi-ecommerce-packshot`](./skills/reapi-ecommerce-packshot/SKILL.md) | 一键生成透明抠图 + 白底棚拍 + 场景生活图三件套 | `nano-banana-3`, `kling-image-4-0`, `doubao-seedream-5-5` |
| **老照片修复** | [`reapi-photo-restore`](./skills/reapi-photo-restore/SKILL.md) | 破损褪色老照片高保真修复，并可选生成自然微动短视频 | `gpt-image-2.6-flare-official` + `seedance-2-6` |
| **AI 音乐** | [`reapi-suno-music`](./skills/reapi-suno-music/SKILL.md) | 生成完整人声歌曲、纯音乐 BGM 与自定义歌词曲目 | `suno-music` (`V6_1`), `mureka-v9-song` |
| **专业配音** | [`reapi-voiceover-tts`](./skills/reapi-voiceover-tts/SKILL.md) | 支持停顿标记（`<#0.5#>`）与语速控制的专业旁白合成 | `speech-2.8-hd` |
| **转写与分轨** | [`reapi-audio-stems-asr`](./skills/reapi-audio-stems-asr/SKILL.md) | 长音频转写（`$0.187/小时`）、人声消除、语音降噪与多轨分离 | `asr-1.0`, `audio-stem-separator`, `audio-voice-clean`, `audio-multistem` |

## 许可证

MIT — 详见 [LICENSE](./LICENSE)。
