# Vibe Knowledge Director

[![License: MIT](https://img.shields.io/badge/license-MIT-111111.svg)](LICENSE)
[![Remotion](https://img.shields.io/badge/Remotion-4.0.533-0b84ff.svg)](https://www.remotion.dev/)
[![Node](https://img.shields.io/badge/node-%E2%89%A518-339933.svg)](https://nodejs.org/)
[![Styles](https://img.shields.io/badge/styles-47-d4af37.svg)](docs/styles.html)
[![PRs](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](#roadmap)

**把一个知识主题，做成能直接发布的「Vibe 知识大赏」短片。**  
47 款风格规格 + 剪映 12 趋势（黑金可直接出片） · BGM 卡点 · 音效只做标点 · 中文字幕 · 横屏主片 + 竖屏衍生 · Remotion 渲染

![demo](docs/demo.gif)

> 25 秒真实样片《遗忘的形状》：黑金编年 · 场景切在 downbeat · 音效只在数字落地时响。GIF 静音，默认成片也只含音效——发布时在抖音/剪映里加平台音乐。源码见 `examples/blackgold-demo/`。

![preview](docs/preview.jpg)

> 不是"黑底 + 一句话 + 小图标"的模板片。每期都要重新设计开场、世界、转场和三个高潮；风格库只提供性格，不替你讲内容。

## 适合谁

- 做中文知识科普、科学史、商业解释、人物决策类视频的创作者；
- 希望每期内容不同，但视觉语言统一的个人或小团队；
- 愿意先看预览图、再改画面的人。

**不适合**：想输入一个主题就自动出片的"一键生成器"用户；不愿查证事实、不愿看图改、不愿为节奏重写场景的人。这个 skill 省的是工程和规范，不是判断力。

## 环境

- Node.js 18+（建议 20 或更高）
- Python 3.10+
- ffmpeg（或安装 `imageio-ffmpeg` 由脚本自带）
- Chrome / Edge（首次渲染用本机浏览器，避免下载 Chromium）

Remotion 对个人和 3 人及以下公司免费；更大规模商用请先读 [Remotion 许可](https://www.remotion.dev/license)。

## 为什么做它

市面上已经有三类知识视频工具：一类有 40+ 风格但不管卡点；一类能卡 BGM 但每支片子长得一样；一类方法论很好但工程不可复用。这个项目把三者拆开重组：

| 能力 | 做法 |
|---|---|
| **47 款风格规格** | 44 套上游 + 黑金编年 + 形变 / 3D 两款补齐；剪映 12 热门是别名层。澄清时只展示常用的 11 款，用户描述风格时自动找最近的一款 |
| **真正的卡点** | 分析 BGM 的 BPM / 拍点 / downbeat / drop，场景切在小节线，关键动作落在 drop，转场在拍上"落地" |
| **BGM 为主，拟音可选** | 音乐负责情绪；拟音只在材质、重量、揭晓、重大转场出声；默认 0–15 个/分钟、任意 10 秒 ≤ 4；0 拟音也合法，`qc_sfx.py` 按 `sfxProfile` 检查 |
| **字幕承载叙事** | 无旁白；中文 ≤ 22 字/条，按阅读速度停留，**不**跟着拍子走 |
| **风格图鉴** | 47 张风格卡 + 12 张趋势卡，可搜索、按家族筛选、看规格；`docs/styles.html` 自包含，无外部依赖 |
| **BGM 只做参考** | 分析用户音乐的 BPM/拍点/drop 来排分镜和动画，**默认不混入成片**；发布时加平台音乐 |
| **要音乐也能给** | 用户明确要求时，`bgmExport="include"` 或 `build.py --with-bgm`，可用 `--target` 在小节线上裁/循环 BGM |
| **横 + 竖** | 横屏 100–150 秒主片；竖屏 15–30 秒单点衍生，共用同一套风格与节拍网格 |
| **事实有来源** | A/B/C 三级事实表；每个数字、年份、引文进 `notes/sources.md` |
| **逆向爆款** | 给定参考片，量出 BPM、16s 拍网格、卡点率、前摇与音效频谱，并判断是否有独立拟音；卡点分 A/B/C 三档，静默只给 1–3 个锚点 |

## 30 秒开始

```bash
# 1. 建项目（第一次会装 npm 依赖，约 600 MB）
python <skill>/scripts/new_project.py ./my-film --style blackgold-chronicle --venv
cd my-film

# 2. 节奏（二选一）
python tools/prepare_bgm.py my-track.mp3 --target 120   # 只分析拍点；成片默认不混入
python tools/silence.py --seconds 120 --bpm 90          # 没有音乐文件时

# 2.5 有爆款参考片：先量它的节奏习惯
python tools/analyze_reference.py ref.mp4 --bgm ref-track.mp3

# 3. 写 storyboard → 构建 → 预览 → 渲染
python tools/build.py
python tools/preview.py --scenes
python tools/render.py
```

然后在 Qoder / Codex / Claude Code 里说：

> 做一期「艾宾浩斯遗忘曲线」的知识视频，黑金编年，横屏 2 分钟。

Agent 会按 `SKILL.md` 走完澄清、查证、方案、分镜、场景、预览、渲染、自检。

你也可以直接按字段写，最少 **4 个必填 + 1 个可选**：

```text
请使用 Remotion 做一段 [16 秒] 的 [9:16 竖屏] 知识科普视频。
【主题】[知识点 + 一句说明]
【风格】[风格名，或"你定"]
【时长】[16 秒 / 2 分钟]
【画幅】[16:9 横屏 / 9:16 竖屏]
【BGM】[文件路径或歌名；没有就写"无"]

通用标准：字幕干净克制；MG 动画跟节奏；转场和关键动作优先落重拍（不要求每一刀都卡）；
音效只在关键节点点缀，0 个也合法；成片默认静音，发布时加平台音乐。
```

缺风格、时长、画幅或主题时，Agent 会按默认值或 4 个澄清问题补齐；缺 BGM 不追问，直接用静音网格。

## 它产出什么

```
out/final.mp4            成片（h264 + aac；默认只有音效，BGM 需显式 include）
out/debug.mp4            半尺寸调试版：帧号、拍点、cue
out/contact_sheet.jpg    全片缩略图
out/qc.txt               自动检查
out/sfx_report.txt       音效密度
notes/sources.md         事实 → 来源 → A/B/C 级
notes/treatment.md       创意方案
storyboard.json          唯一真相来源
storyboard.md            给人看的时间表
notes/publish.md         标题 / 简介 / 标签 / 封面帧
```

## 工作流

```text
澄清(4问) → 查证 → 创意方案 → 分镜(storyboard.json) → 你确认
      → 场景(Remotion tsx) → build → preview(看图改) → render → qc
```

分镜写完会停一次：agent 把创意方案摘要和分镜表（时间 · 画面 · 字幕 · 卡点）给你看，确认后才写场景；想跳过就说"直接做"。

三层节奏，各管各的：

1. **字幕**：跟阅读速度，不卡拍。
2. **画面事件**：A/B/C 三档。标题/揭示/反转/片尾 ≤3 帧；语义点落拍或半拍；过程动画跟内容走。
3. **呼吸**：转场与留白；drop 前收紧，drop 上硬切。

## 常用 11 款风格

| key | 一句话 | 适合 |
|---|---|---|
| `blackgold-chronicle` | 深夜展厅里的证据墙（默认） | 科学史、机制、人物决策 |
| `darkgold` | 发光线稿 + 一个贯穿道具 | 痛点、原理、自我代入 |
| `starfield` | 一颗光点穿过宇宙 | 抽象概念、数学、宇宙 |
| `investigation` | 原文 + 红圈 + 时间线 | 史料、辟谣、事件复盘 |
| `editorial` | 杂志版面本身讲故事 | 人文、思想史 |
| `swiss` | 大字 + 网格 | 数据、观点、对比 |
| `blueprint` | 构造线 → 物体线 → 尺寸线 | 技术史、结构原理 |
| `chalk` | 板书逐步累积 | 公式、教学、推导 |
| `gufeng` | 剪影 + 朱印 + 金色数字 | 历史、两难选择 |
| `minimal` | 一屏一个字 | 一个概念讲透 |
| `cards` | 数值对撞的卡牌 | 商业、博弈、力量对比 |

全部 47 款：`styles/catalog.json` 与 `python tools/recommend_style.py --list`。

## 47 款 + 剪映 12 趋势

剪映「动画动效」里常见的 12 种说法，作为**别名层**映射到已有规格，不复制 12 套新皮：

| 剪映趋势 | key | → 底层 |
|---|---|---|
| 逐帧手绘 | `trend-handdrawn` | `sketch` |
| 等轴 2.5D | `trend-isometric` | `isometric` |
| 扁平矢量 | `trend-flat` | `memphis` |
| 线条动画 | `trend-line` | `darkgold` |
| 3D 渲染 | `trend-3d` | `render3d` |
| 形变动画 | `trend-morph` | `morph` |
| 贴纸风科普 | `trend-sticker` | `collage` |
| 赛博朋克 HUD | `trend-hud` | `neon` |
| 拼贴剪贴 | `trend-collage` | `ransom` |
| 弥散渐变 / 玻璃拟态 | `trend-glass` | `aurora` |
| 几何构成 / 包豪斯 | `trend-bauhaus` | `constructivist` |
| 复古 Synthwave | `trend-synthwave` | `vapor` |

说中文名、`trend-*` 或常见别名都能落地：

```bash
cd my-film
python tools/apply_style.py 玻璃拟态
python tools/apply_style.py trend-3d
```

浏览全部风格：[docs/styles.html](docs/styles.html)（47 张风格卡 + 12 张趋势卡，可搜索 / 筛选 / 点开看规格） · [Markdown 版](docs/styles.md)

![style wall](docs/style-wall.jpg)

## 安装

**Qoder / Claude Code**

```bash
git clone https://github.com/18862009583/vibe-knowledge-director.git ~/.qoder/skills/vibe-knowledge-director
# 或项目级：.qoder/skills/vibe-knowledge-director/
```

**Codex**：放到 `~/.codex/skills/vibe-knowledge-director/`（或项目的 `.agents/skills/`）。

触发词：「做一期 XX 的知识视频」「Vibe 知识大赏」「卡点知识短片」「知识科普视频」。

## 架构

```
vibe-knowledge-director/
├── SKILL.md                 Agent 的操作手册（入口）
├── references/              查证、方案、叙事、节奏、分镜、镜头、字幕文体、风格、qc、发布
├── formats/                 横屏主格式 / 竖屏衍生规格
├── styles/                  47 份 STYLE.md + 12 趋势别名 + catalog + house 主题
├── scripts/                 建项目、风格、音乐、构建、预览、渲染、qc
├── template/                Remotion 引擎 + 组件库（无现成场景）
├── assets/sfx/              280 个 CC0 拟音（Kenney）
└── examples/                完整示例（只学写法，不套结构）
    ├── blackgold-demo/      25 秒横屏最小样片
    ├── blackgold-vertical/  24 秒竖屏 1080×1920 五场样片
    └── murphys-law/         完整横屏示例
```

引擎的核心是 `storyboard.json` 单一真相源：`build.py` 把它编译成帧级时间线、转场、混音和字体字形表；场景是纯帧函数，渲染确定可复现。

## 与上游的关系

这个项目站在三个开源项目的肩膀上，取其精华：

- [aliangSSS/aliang-knowledge-video](https://github.com/aliangSSS/aliang-knowledge-video)（MIT）：Remotion 引擎、BGM 分析、卡点/转场/混音、拟音库。本项目的 `template/`、`scripts/`（构建/预览/渲染/混音）和部分 `references/` 源自它。**`scripts/sfx.py` 最初与上游逐字节相同**，本版增加了 `rustle` 与出处注记；`analyze_reference.py`、`audio-study.md` 与静默/三档卡点逻辑是本地新增。
- [andyhuo520/vibe-knowledge](https://github.com/andyhuo520/vibe-knowledge)（MIT）：44 款风格目录与规格。本项目的 `styles/` 基于它重写整理，并新增 house 与 `morph` / `render3d` 两款。上游的 `still.jpg`、样片视频和 style wall 属于作者演示素材，**不在本仓库分发**，只给外链。
- [xiazhuo123456789/vibe-knowledge-video](https://github.com/xiazhuo123456789/vibe-knowledge-video)（MIT）：方法论启发；未复制其代码或 `docs/original-analysis/`。

差异：本项目的重点是**创作层的导演流程**——风格选择、事实门槛、BGM 为主的可选拟音、横竖双格式，以及把"每期重新设计"写成可执行的约束。逐项借鉴与原创说明见 [docs/REPORT.md](docs/REPORT.md) 与 `NOTICE.md`。

## 许可

代码与文档 MIT。拟音 CC0（Kenney）。字体 OFL（Noto Serif SC / Lora）。**不包含**任何商业音乐；用户提供的 BGM 只在本机做节拍分析，默认不进入成片。风格画廊里的预览卡由本仓库的脚本生成，不使用上游演示图；授权与来源见 `NOTICE.md` 与 `docs/SOURCE_AUDIT.md`。

## 常见问题

**为什么不直接带 BGM？**  
用户给的 BGM 通常只适合做卡点参考，而且平台发布时本来就要加音乐。默认导出只有画面 + 可选拟音，避免版权和二次混音问题；需要带 BGM 的版本时用 `--with-bgm`，脚本只分析拍点，不会把参考曲偷偷打进仓库。

**真的可以一个拟音都不加吗？**  
可以。BGM 已经承担情绪和重音时，0 拟音是合法成片，`qc_sfx.py` 会 PASS。需要加时，只加在材质、重量、揭晓、重大转场上，不铺满。

**竖屏怎么做？**  
横屏主片之外，`examples/blackgold-vertical/` 是一个 1080×1920 的五场骨架：复制场景、改 `storyboard.json`、`apply_style.py` 同步 theme 的 W/H、`silence.py --seconds 24 --bpm 90`，再 build → preview → render。竖屏字幕按 `meta.maxZh: 12` 检查，安全区见 `formats/vertical-beat.md`。竖屏是可选切条，不是每期必做。

**47 款风格都能直接渲染吗？**  
47 份是风格规格；目前只有 `blackgold-chronicle` 带可执行的 `overrides/`（`theme.ts` + `chrome.tsx`）。其余风格需要按规格写场景，或先 `apply_style.py` 再改场景。这不是"47 个一键模板"。

**为什么不提供一个万能场景？**  
因为每期主题的世界、道具、三个高潮都不同。引擎提供镜头、转场、HUD、字幕和时间线；场景必须重写，否则就会退化成模板片。

## Roadmap

- [ ] 竖屏独立场景包（可选衍生，不是 v1.0 必做；抖音知识区以横屏 16:9 为主）
- [ ] 更多 house 风格的可执行主题（现有 47 份规格，只有 1 份带 overrides）
- [ ] 封面帧自动导出 3:4
- [ ] 英文版 README 与英文字幕轨

如果这个项目帮你省下了一期片子的时间，欢迎 star；有想加的 style 或格式，开 issue。