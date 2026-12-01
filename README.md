<div align="center">

<h1>🎬 Vibe 知识大赏 · 知识视频导演</h1>

<p><strong>给一个主题，做出一支能直接发布的中文知识短片。</strong></p>

<p>47 款视觉风格 · BGM 卡点 · 中文字幕 · 横屏主片 + 竖屏衍生</p>

<p>
<a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-1.1.0-d4af37.svg" alt="version"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111.svg" alt="license"></a>
<a href="https://www.remotion.dev/"><img src="https://img.shields.io/badge/Remotion-4.0.533-0b84ff.svg" alt="Remotion"></a>
<a href="https://nodejs.org/"><img src="https://img.shields.io/badge/node-%E2%89%A518-339933.svg" alt="Node"></a>
</p>

<p>
<a href="#看样片">👀 看样片</a> ·
<a href="#这种视频长什么样">🎬 这种视频</a> ·
<a href="#快速开始">🚀 快速开始</a> ·
<a href="#六步流水线">🛠 六步流水线</a> ·
<a href="docs/styles.html">🎨 风格图鉴</a> ·
<a href="README.en.md">English</a>
</p>

</div>

![Vibe 知识大赏样片](docs/hero.jpg)

> 25 秒真实样片《遗忘的形状》：黑金编年 · 场景切在重拍 · 音效只在关键动作上响。默认成片只含音效，发布时在抖音/剪映里加平台音乐。源码见 [`examples/blackgold-demo/`](examples/blackgold-demo/)。

> **一句话**：装上它，对 Agent 说一句话，从选题、剧本、分镜一路走到成片 mp4。默认只渲染一条成片，不额外跑调试版。

## 🧭 它是什么

这是一个装在 AI Agent 里的「知识视频导演」skill。你给一个主题，它像导演一样走完选题、剧本、分镜、实现、渲染和自检，最后交给你一支 mp4。

它不是模板生成器：每期的画面世界、开场钩子和三个高潮，都要从这个主题重新长出来；固定的只有品牌（暗底、细衬线、字幕叙事、卡拍、克制音效）。

| 你给 | 它做 |
|---|---|
| **主题 + 一句说明** | 先核实 3–6 个事实，再写成剧本 |
| **风格**（或“你定”） | 从 47 款里挑最合适的一款，并为这期重写画面 |
| **时长 + 画幅**（可省略） | 默认横屏 1920×1080、150 秒；也可指定其他时长，或做竖屏 15–30 秒衍生 |
| **BGM**（可选） | 只分析节拍用来卡点；默认不混进成片 |

**主题 + 风格就能开工**：画幅默认横屏 1920×1080，时长默认 150 秒（2 分 30 秒），BGM 没有就用静音网格。缺主题或风格时，Agent 会先用选择题问你（最多 2 个问题）；只有你说“你定 / 直接做”才按默认值。

| 格式 | 分辨率 | 推荐时长 | 定位 |
|---|---|---|---|
| 横屏 16:9 | 1920×1080 / 30fps | 2–3 分钟（120–180 秒） | 主片 |
| 竖屏 9:16 | 1080×1920 / 30fps | 15–30 秒 | 衍生 / 切条 |

“推荐时长”不是写死的：开工时可以直接指定，比如横屏 120 秒、竖屏 24 秒；超出区间也能做，但要同步重排场次和字幕密度。最终长度以分镜排出的时间线为准。

**适合谁**：做中文知识科普、科学史、商业解释、人物决策类视频的创作者；希望每期内容不同、但视觉语言统一的人；愿意先看分镜再改画面的人。

**不适合谁**：想输入一个主题就自动出片的人；不愿查证、不愿看图改的人；想要 47 套一键模板的人——风格库只提供性格，不替你讲内容。

## 👀 看样片

![demo](docs/demo.gif)

![preview](docs/preview.jpg)

> 不是“黑底 + 一句话 + 小图标”的模板片。每期都要重新设计开场、世界、转场和三个高潮。

## 🎬 这种视频长什么样

| 维度 | 默认 |
|---|---|
| 画幅 | 1920×1080 横屏 / 30fps；竖屏 1080×1920 做切条 |
| 时长 | 主片 2–3 分钟；切条 15–30 秒 |
| 声音 | 无旁白；字幕承载叙事；默认只有音效，发布时加平台音乐 |
| 字幕 | 细衬线中文，单条 ≤22 字，关键词可换色，按阅读速度停留，不跟拍 |
| 节奏 | 场景切在重拍，标题 / 揭晓 / 反转 / 片尾对 drop，转场当呼吸 |
| 事实 | 每个数字、年份、引文都有来源；查不到就不写 |
| 每期变化 | 世界、道具、开场、三个高潮都重写；固定的只有品牌 |

叙事上通常是：**钩子 → 证据 → 机制 → 反转 → 现实落点 → 收束**。

## 🚀 快速开始

装一次 skill，之后每次做片只需要说一句话。建项目、定拍点（有 BGM 就分析，没有就用静音网格）、查资料、写分镜、渲染都由 Agent 完成，你只在分镜确认时做决定。

### 1️⃣ 安装（只需一次）

把仓库放进 Agent 能读取的 skills 目录：

```bash
# Qoder（Claude Code 换成 ~/.claude/skills/，Codex 换成 ~/.codex/skills/）
git clone https://github.com/wangshuosss34/vibe-knowledge-director.git \
  ~/.qoder/skills/vibe-knowledge-director
```

也可以装到项目里：换成项目根目录下的 `.qoder/skills/`、`.claude/skills/` 或 `.agents/skills/`。装完重启会话。

> Windows 用 Git Bash 执行（`mkdir -p` 和续行符是 bash 写法）。已经 clone 过本地目录，直接放过去即可，不用重复下载。

### 2️⃣ 检查环境

| 工具 | 版本 | 用途 |
|---|---|---|
| Git | 任意较新版本 | 克隆 skill |
| Node.js | 18+（建议 20+） | 渲染 |
| Python | 3.10+ | 建项目、分析拍点、合成 |
| ffmpeg | 任意较新版本 | 合成 mp4；没有就装系统 ffmpeg 或 `pip install imageio-ffmpeg` |
| Chrome / Edge | 任意较新版本 | 预览和渲染的兜底浏览器；有 Remotion Headless Shell 时优先用它，没有也不用另下 Chromium |

Remotion 对个人和 3 人及以下公司免费；更大规模商用先读 [Remotion 许可](https://www.remotion.dev/license)。

### 3️⃣ 说一句话（信息不全时先澄清）

在任意目录打开 Qoder / Claude Code / Codex，然后说：

> 用 vibe-knowledge-director 做一期「艾宾浩斯遗忘曲线」的知识视频：黑金编年，横屏 16:9，2 分 30 秒；没有 BGM，用静音网格。

也可以按字段写：

```text
请使用 Remotion 做一段 [2 分 30 秒] 的 [16:9 横屏] 知识科普视频。
【主题】[知识点 + 一句说明]
【风格】[风格名，或"你定"]
【时长】[2 分 30 秒 / 16 秒]
【画幅】[16:9 横屏 / 9:16 竖屏]
【BGM】[文件路径或歌名；没有就写"无"]
```

信息不全时，Agent 只澄清主题和风格，最多一次问 2 个问题，不来回追问；每个问题给 4 个具体选项，最后一项是工具自带的自定义「其他」（共 5 个）：

| 缺什么 | 它会先给你什么选项 |
|---|---|
| 主题 | 4 个能拍的具体选题 + 「其他」自己描述（共 5 个） |
| 风格 | 推荐黑金编年 + 3 款按主题推荐的候选 + 「其他」；不会把 47 款整张表丢给你 |

画幅和时长不单独问：默认横屏 1920×1080、150 秒；你说竖屏才切 9:16。BGM 不单独问：给了文件只做卡点，没给就静音网格；说“成片带 BGM”才混入。它不会静默套主题/风格的默认值；只有你说“你定 / 直接做 / 别问”才用默认。开工前会复述你的选择；分镜写完后停一次，等你确认再进制作。完整规则见 [`references/intake.md`](references/intake.md)。

说完这句，Agent 会自动准备本期项目、定好拍点（有 BGM 就分析，没有就用静音网格），然后按下面的六步走。你不需要自己敲命令；字幕、卡点、拟音和静音导出的默认规则都写在 [`SKILL.md`](SKILL.md)。

### 4️⃣ 确认分镜，拿成片

Agent 会在分镜后停一次，给你创意方案、时间表和需要看的预览图。确认后它继续完成成片，最终交付：

```text
out/final.mp4            成片
out/contact_sheet.jpg    全片缩略图
out/qc.txt               自检结果
notes/publish.md         标题 / 简介 / 标签 / 封面帧
storyboard.md            分镜审阅表（画面动作、字幕、时间和音效）
```

已有脚本或分镜时可以直接提供。按指定镜序和字幕执行，补上未指定的动作和声音。构建会刷新审阅表，已有手写 `storyboard.md` 时另存为 `out/storyboard.timeline.md`。

想改的时候直接说「第 3 场数字再大一点」「字幕太密」「换成玻璃拟态」，Agent 会改分镜或画面后重跑。分镜确认是唯一强制停点；想跳过就说「直接做」。

## 🛠 六步流水线

| # | 步骤 | 它做什么 | 你会看到 |
|---|---|---|---|
| 1 | 💡 立题 | 把主题收成一个能讲清的点，查 3–6 个事实；查不到就不写 | 选题 + 事实清单 |
| 2 | ✍️ 剧本 | 核心洞见、这期独有的世界、开场钩子、三个高潮 | 创意方案 + 字幕稿 |
| 3 | 🎬 分镜 | 每场的画面、字幕、卡点和转场排到帧 | 分镜表 + 预览图 |
| 4 | ✅ 确认 | 唯一强制停点：看方案和时间表，决定改还是拍 | 你的确认 |
| 5 | 🎞 制作 | 把分镜写成画面，合成字幕与音效，只出一条成片 | 逐场预览 → 成片 |
| 6 | 📦 交付 | 自动检查规格、峰值、卡点；给缩略图、QC 和发布包 | QC + 发布包 |

建项目、定拍点（有 BGM 就分析，没有就用静音网格）这些准备，在开工时自动完成，不单独占一步。这六步是给读者看的流程；Agent 内部的操作和命令写在 [`SKILL.md`](SKILL.md)。

默认只渲染一条成片；调试片只在需要逐帧核对拍点时加 `--debug`，不占默认时间。

## 🧭 两条使用路径

**第一次做**：按六步走，不跳步。分镜没写完不写代码；先写开场、揭晓、反转 3 个关键场，build + preview 锁定视觉语言，再写其余场；有机制或数据镜头时，先把最难讲清的一镜做成短样。第一版画面有毛病是正常的，预览控制在 2 轮内。

**做过几条**：直接给完整需求（主题、风格；时长/画幅/BGM 可省略），说「直接做」跳过确认；想改时只说「第 3 场数字再大一点」「字幕太密」，不用自己碰代码。

## 🎵 BGM 怎么处理

参考 BGM 是节拍器，不是背景音乐。三种模式只改变成片音轨，分镜时间线都来自同一份拍点表：

| 模式 | 适合 | 成片音轨 |
|---|---|---|
| 无 BGM 网格 | 没有音乐文件 | 只有音效 |
| 参考 BGM（默认） | 有音乐，只想用它卡点 | 只有音效；**BGM 不混入** |
| 带 BGM 导出 | 明确要 mp4 里就有这首歌 | BGM + 音效 |

**默认是“参考 BGM”，不是“带 BGM 导出”。** 只放一首歌进去，不会把歌混进 mp4；要让成片自带音乐，必须明确说「成片里要带这首歌」，Agent 才会用 `--with-bgm` 或 `meta.bgmExport="include"`。

**BGM 默认按片长取连续段。** 用 `--start` 指定参考文件起点，用 `--target` 指定片长。剩余时长不够时，调整起点、缩短片长或换曲。从 0 秒截断且明显短于原曲时，脚本会提示改用 `--start`；选段起点不是 0 时，发布时平台音乐也要先裁掉同样的开头。愿意使用剪接后的音轨时，可显式传 `--mode splice` 尝试按小节剪接或循环。

**发布时加平台音乐。** 默认静音导出只留音效，并自动 +4 dB 给平台音乐留掩蔽余量。在抖音/剪映曲库里选同版参考曲，用两处相距较远的锚点复核齐拍（参考选段起止见 `analysis/beats.json`）；需要逐帧对拍再加 `--debug` 生成调试片。若平台音乐盖住音效，把 `meta.sfxGain` 调到 +2~+4 重导。

## 📦 它产出什么

以下文件都在本期项目目录里：

```text
out/final.mp4            成片（h264 + aac；默认只有音效）
out/contact_sheet.jpg    全片缩略图
out/qc.txt               自动检查
notes/sources.md         事实 → 来源 → A/B/C 级
notes/treatment.md       创意方案
notes/publish.md         标题 / 简介 / 标签 / 封面帧
storyboard.json          唯一真相来源
storyboard.md            给人看的时间表
```

## 🎨 47 款风格

常用 11 款：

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

风格可以点名，也可以只说感觉。澄清时 Agent 会用选择题给你：推荐黑金编年 + 3 款按主题推荐的候选 + 「其他」自己描述，不会只丢一张 47 款的表让你挑。

44 套上游规格 + 黑金编年 + 形变 / 3D 两款；剪映的 12 个热门趋势是别名层，映射到已有规格，不复制 12 套新皮。说中文名、`trend-*` 或常见别名都能落地。

全部 47 款：[风格图鉴](docs/styles.html)（可搜索 / 筛选 / 看规格） · [Markdown 版](docs/styles.md)

![style wall](docs/style-wall.jpg)

## 🔍 这些规范是怎么来的

不是拍脑袋定的：

- **47 款风格**：44 套上游规格 + 黑金编年 + 形变 / 3D；剪映 12 热门是别名层，不复制新皮。
- **卡点**：对 6 支参考片实测，BPM 集中在 112.8；强事件落重拍 ±3 帧的比例只有 25%–100%。所以不追求每个切点都在 3 帧内，只死守标题、揭晓、反转、片尾四个锚点。
- **音效**：事件时刻 4–8kHz 瞬态为主，低频很少加重；默认 `bgm-led`，0 拟音也合法。
- **画面**：主体占宽 ≥35%，至少两层，永远在轻微运动；全片只有一处全彩。
- **字幕**：无旁白，字幕承载叙事；按阅读速度停留，不跟拍。

## 🧱 项目结构

```text
vibe-knowledge-director/
├── SKILL.md              Agent 的操作手册：六步流程 + 铁律
├── references/           查证、剧本、节奏、分镜、镜头、字幕、qc、发布
├── formats/              横屏主片 / 竖屏衍生规格
├── styles/               47 份风格规格（只有黑金带可执行 overrides）
├── scripts/              建项目、分析音乐、构建、预览、渲染、qc
├── template/             Remotion 引擎 + 组件库（无现成场景）
├── assets/sfx/           277 条 CC0 拟音 + 许可
├── docs/                 风格图鉴、设计说明、来源审计
└── examples/             完整示例（只学写法，不套结构）
```

引擎的核心是 `storyboard.json` 单一真相源：构建脚本把它编译成帧级时间线、转场、混音和字体字形表；场景是纯帧函数，渲染确定可复现。

## ⌨️ 想自己跑命令

一般不需要，Agent 会自动执行。只有想自己控制每一步或调试脚本时才用：

```bash
python <skill>/scripts/new_project.py ./my-film --style blackgold-chronicle --venv
cd my-film
python tools/prepare_bgm.py my-track.mp3 --target 150   # 有 BGM：只分析拍点
python tools/silence.py --seconds 150 --bpm 90          # 无 BGM：静音网格
python tools/build.py && python tools/preview.py --scenes
python tools/render.py && python tools/qc.py
```

改文案 / 卡点 → `storyboard.json`；改画面 → `src/scenes/`；换风格 → `python tools/apply_style.py <key>`。

## ❓ 常见问题

**为什么不直接带 BGM？**  
用户给的 BGM 通常只适合做卡点参考，而且平台发布时本来就要加音乐。默认只导出画面 + 可选拟音，避免版权和二次混音问题；参考曲只在本机使用，不随仓库分发。

**竖屏怎么做？**  
横屏主片之外，`examples/blackgold-vertical/` 是一个 1080×1920 的五场骨架：复制场景、改分镜、同步画幅、生成 24 秒静音网格，再重新渲染。竖屏是可选切条，不是每期必做。

**47 款风格都能直接渲染吗？**  
47 份是风格规格；目前只有 `blackgold-chronicle` 带可执行的 `overrides/`。其余风格需要按规格写场景，或先应用风格再改画面。这不是“47 个一键模板”。

**为什么不提供一个万能场景？**  
因为每期主题的世界、道具和三个高潮都不同。引擎提供镜头、转场、HUD、字幕和时间线；场景必须重写，否则就会退化成模板片。

## 🙏 与上游的关系

这个项目站在三个开源项目的肩膀上：

- [aliangSSS/aliang-knowledge-video](https://github.com/aliangSSS/aliang-knowledge-video)（MIT）：Remotion 引擎、BGM 分析、卡点 / 转场 / 混音、拟音库。`template/`、`scripts/` 和部分 `references/` 源自它。
- [andyhuo520/vibe-knowledge](https://github.com/andyhuo520/vibe-knowledge)（MIT）：44 款风格目录与规格。`styles/` 基于它重写整理，新增 house 与 `morph` / `render3d`。上游演示图与样片不在本仓库分发。
- [xiazhuo123456789/vibe-knowledge-video](https://github.com/xiazhuo123456789/vibe-knowledge-video)（MIT）：方法论启发；未复制其代码或 `docs/original-analysis/`。

差异：本项目的重点是**创作层的导演流程**——风格选择、事实门槛、BGM 为主的可选拟音、横竖双格式，以及把“每期重新设计”写成可执行的约束。逐项说明见 [docs/REPORT.md](docs/REPORT.md) 与 `NOTICE.md`。

## 🗺 Roadmap

- [x] 竖屏可执行场景包（1080×1920 / 24 秒 / 五场）
- [x] 英文版 README
- [ ] 更多 house 风格的可执行主题
- [ ] 封面帧自动导出 3:4

## 📝 更新日志

按版本记录在 [CHANGELOG.md](CHANGELOG.md)；每个版本的变更摘要见 [GitHub Releases](https://github.com/wangshuosss34/vibe-knowledge-director/releases)。

当前版本：**v1.1.0**（2026-11-29）——镜头语法、字幕文体、可执行竖屏样片，分镜后默认确认。

## ⚖️ 许可

代码与文档 MIT。拟音 CC0（Kenney）。字体 OFL（Noto Serif SC / Lora）。**不包含**任何商业音乐；用户提供的 BGM 只在本机做节拍分析，默认不进入成片。授权与来源见 `NOTICE.md` 与 `docs/SOURCE_AUDIT.md`。

---

<div align="center">

如果这个项目帮你省下了一期片子的时间，欢迎 <a href="https://github.com/wangshuosss34/vibe-knowledge-director">star</a>；有想加的 style 或格式，开 issue。

</div>