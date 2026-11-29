# NOTICE · 第三方来源与许可

本项目 MIT（见 `LICENSE`）。以下内容来自其他开源项目或公共资源，按原许可使用并在此致谢。

## 代码与引擎

### aliangSSS/aliang-knowledge-video

- 来源：https://github.com/aliangSSS/aliang-knowledge-video
- 许可：MIT，Copyright (c) 2026 aliang
- 使用范围：`template/`（Remotion 引擎与组件库）、`scripts/` 中的 `analyze.py` `build.py` `common.py` `events.py` `layout.py` `mix.py` `new_project.py` `prepare_bgm.py` `preview.py` `qc.py` `render.py` `samples.py` `sfx.py` `stills.mjs` `transitions.py`，`references/` 中的 `design.md` `narrative.md` `rhythm.md` `storyboard.md` `components.md` `qc.md`（有改写），以及 `examples/murphys-law/`。
- 本地修改：新增 `scripts/apply_style.py`、`scripts/recommend_style.py`、`scripts/silence.py`、`scripts/qc_sfx.py`；`mix.py` 支持静音底轨与 `silence` 硬切；`stills.mjs` / `render.py` 支持本机 Chrome/Edge；`prepare_bgm.py` 移除默认 BGM 依赖；`new_project.py` 支持 `--style` 并复制风格库；新增 `build_style_gallery.py` / `gallery_content.py` 生成风格图鉴。
- **`scripts/sfx.py` 起初与上游逐字节相同**（合成音引擎与 `reverb`），本版增加了 `rustle` 音型与出处注记；上游的 `TYPES`、合成算法与混音电平逻辑仍按 MIT 使用。
- 本地新增的独立工具与文档：`scripts/analyze_reference.py`（参考片 BPM/卡点/前摇/频谱逆向，numpy-only）、`references/audio-study.md`（实测报告）、`silence` 事件字段与三档卡点规则。这些不是上游代码。
- **未包含**上游的默认 BGM `assets/bgm/default.mp3`（不属于 MIT 许可范围）。

## 风格库

### andyhuo520/vibe-knowledge

- 来源：https://github.com/andyhuo520/vibe-knowledge
- 许可：MIT
- 使用范围：`styles/catalog.json` 中的 44 款风格元数据，以及 `styles/<key>/STYLE.md`（风格规格，按本项目的写作结构重写整理）。
- 本地新增：`styles/curated.json`、`styles/trends.json`、`styles/blackgold-chronicle/`（house style 的规格、`theme.ts` 与 `chrome.tsx`）、`styles/morph/`、`styles/render3d/`（规格）、`scripts/build_style_gallery.py` 与 `scripts/gallery_content.py`（风格图鉴生成器）。
- **未包含**上游的演示素材：`still.jpg`、`style-wall.jpg`、海报、样片视频与 release 里的风格合集。这些属于作者作品，不是 MIT 代码/文档；本仓库只在 `STYLE.md` 与图鉴里给原链接，不复制、不转存。

## 方法论参考（未复制代码）

### xiazhuo123456789/vibe-knowledge-video

- 来源：https://github.com/xiazhuo123456789/vibe-knowledge-video
- 许可：MIT
- 使用范围：仅参考其关于叙事/节奏/质检的公开方法论；**未**复制其代码或 `docs/original-analysis/`。

## 音效

- Kenney（https://kenney.nl）Impact / Interface / Sci-Fi 音效包，CC0 1.0。
- 位于 `assets/sfx/`，每个音型多个变体，共 277 条拟音采样 + 3 份许可文件。

## 字体

- Noto Serif SC：SIL Open Font License 1.1，通过 `@fontsource/noto-serif-sc` 随 npm 安装。
- Lora：SIL Open Font License 1.1，通过 `@fontsource/lora` 随 npm 安装。
- 渲染时字体从 `node_modules` 加载，不访问网络。

## 依赖

Remotion 4.0.533、React 18.3.1、TypeScript 5.9.3，均为各自原许可（Remotion 为其公司许可，免费用于个人/小团队；商用请阅读 Remotion 官方条款）。

## 音乐

本项目**不附带**任何音乐。用户提供的 BGM 默认只在本机做节拍分析，成片导出时**不混入**（发布时由用户加平台音乐）；只有用户明确要求并设 `meta.bgmExport="include"` 时才参与混音。任何音乐文件都不应随仓库分发。README 中的 GIF 与预览图不含音频；样片用的临时 BGM 不在仓库内。