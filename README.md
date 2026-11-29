<div align="center">

<h1>Vibe 知识大赏 · 知识视频导演</h1>

<p><strong>给一个主题，做出一支能直接发布的中文知识短片。</strong></p>

<p>47 款视觉风格 · BGM 卡点 · 可选拟音 · 中文字幕烧录 · 横屏主片 + 竖屏衍生 · Remotion 渲染</p>

<p>
<a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-1.1.0-d4af37.svg" alt="version"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111.svg" alt="license"></a>
<a href="https://www.remotion.dev/"><img src="https://img.shields.io/badge/Remotion-4.0.533-0b84ff.svg" alt="Remotion"></a>
<a href="https://nodejs.org/"><img src="https://img.shields.io/badge/node-%E2%89%A518-339933.svg" alt="Node"></a>
<a href="docs/styles.html"><img src="https://img.shields.io/badge/styles-47-d4af37.svg" alt="styles"></a>
</p>

<p>
<a href="#看样片">看样片</a> ·
<a href="#快速开始">快速开始</a> ·
<a href="docs/styles.html">风格图鉴</a> ·
<a href="CHANGELOG.md">更新日志</a> ·
<a href="README.en.md">English</a>
</p>

</div>

![Vibe 知识大赏样片](docs/hero.jpg)

> 25 秒真实样片《遗忘的形状》：黑金编年 · 场景切在 downbeat · 音效只在数字落地时响。默认成片只含音效，发布时在抖音/剪映里加平台音乐。源码见 [`examples/blackgold-demo/`](examples/blackgold-demo/)。

> **第一次用？** 直接跳到 [快速开始](#快速开始)：安装一次 skill，然后对 Agent 说一句话；建项目、定节奏和渲染都由它完成。

## 它是什么

输入一个知识主题，输出一支能直接发布的中文知识短片：

| 你给 | 它做 |
|---|---|
| **主题 + 一句说明** | 查 3–6 个事实点，写进 `notes/sources.md`，标 A/B/C 级 |
| **风格**（或“你定”） | 从 47 款规格里选一套，按主题重写世界、道具和三个高潮 |
| **时长 + 画幅** | 横屏主片推荐 2–3 分钟（120–180 秒）；竖屏衍生推荐 15–30 秒；时长可指定 |
| **BGM**（可选） | 只分析 BPM / 拍点 / drop，用来排分镜；默认不混入成片 |

**最少 4 项就能开工**：主题、风格、时长、画幅；BGM 没有就用静音网格。缺什么，Agent 会按默认值补齐，或最多问你 4 个问题。

| 格式 | 分辨率 | 推荐时长 | 定位 | 状态 |
|---|---|---|---|---|
| 横屏 16:9 | 1920×1080 / 30fps | 2–3 分钟（120–180 秒） | 主片 | 可用 |
| 竖屏 9:16 | 1080×1920 / 30fps | 15–30 秒 | 衍生 / 切条 | 可用，有 24 秒五场样片 |

**“推荐时长”不是写死的。** 开工时可以直接指定，比如横屏 120 秒、竖屏 24 秒；超出区间也能做，但要同步重排场次、字幕密度和卡点。最终长度以 `storyboard.json` 排出的时间线为准。

它省的是工程和规范，不是判断力：分镜会先给你确认，预览图要逐张看，事实查不到就不写。

### 适合谁

- 做中文知识科普、科学史、商业解释、人物决策类视频的创作者；
- 希望每期内容不同，但视觉语言统一的个人或小团队；
- 愿意先看分镜和预览图，再改画面的人。

### 不适合谁

- 想输入一个主题就自动出片的“一键生成器”用户；
- 不愿查证事实、不愿看图改、不愿为节奏重写场景的人；
- 需要 47 套一键模板的人——目前只有黑金编年带可执行的 `overrides/`。

## 看样片

![demo](docs/demo.gif)

![preview](docs/preview.jpg)

> 不是“黑底 + 一句话 + 小图标”的模板片。每期都要重新设计开场、世界、转场和三个高潮；风格库只提供性格，不替你讲内容。

## 快速开始

装好 skill 后，平时做片只需要**说一句话**；第一次先确认环境。建项目、分析 BGM、查资料、写分镜、渲染都由 Agent 按 `SKILL.md` 自己完成，你只在分镜确认时做决定。

| 谁做 | 做什么 |
|---|---|
| 你 | 安装 skill、检查环境、给一句需求、确认分镜 |
| Agent | 建项目、定拍点、查证、写方案/分镜、写场景、build / preview / render / qc |

两个容易误会的地方：

| 看起来像 | 实际是 |
|---|---|
| 建项目 | 为这一期复制一份工作目录（模板 + 风格 + 工具 + 成片输出），不是再安装一次 skill |
| 定节奏 | 生成 `analysis/beats.json` 拍点表；有 BGM 就分析，没有就静音网格。两种都不把 BGM 混进成片 |

这个仓库本身是一个 Agent skill：里面是操作手册、Remotion 模板和脚本。所谓“安装”，就是把整个仓库放进 Agent 能读取的 skills 目录；做片时由 Agent 按 `SKILL.md` 调用这些脚本。

### 1. 安装 skill（只需一次）

把仓库克隆到你用的 Agent 的 skills 目录，按你用的 Agent 选一个：

**Qoder**

```bash
mkdir -p ~/.qoder/skills
git clone https://github.com/wangshuosss34/vibe-knowledge-director.git \
  ~/.qoder/skills/vibe-knowledge-director
```

**Claude Code**

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/wangshuosss34/vibe-knowledge-director.git \
  ~/.claude/skills/vibe-knowledge-director
```

**Codex**

```bash
mkdir -p ~/.codex/skills
git clone https://github.com/wangshuosss34/vibe-knowledge-director.git \
  ~/.codex/skills/vibe-knowledge-director
```

也可以装到项目里：把目标路径换成项目根目录下的 `.qoder/skills/`、`.claude/skills/` 或 `.agents/skills/`。装完重启会话。

Qoder 和 Codex 也支持 `.agents/skills/`；这两个 Agent 想共用一份，就装到 `~/.agents/skills/vibe-knowledge-director`。Claude Code 仍用 `~/.claude/skills/`。

> Windows 请用 Git Bash 执行上面的命令（`mkdir -p` 和续行符是 bash 写法，不能直接贴进 PowerShell）。已经 clone 过本地目录，就直接把它放到上面的路径，不用重复下载。

### 2. 检查环境

| 工具 | 版本 | 用途 |
|---|---|---|
| Git | 任意较新版本 | 克隆仓库 |
| Node.js | 18+（建议 20+） | 跑 Remotion、装 npm 依赖 |
| Python | 3.10+ | 建项目、分析 BGM、构建时间线 |
| ffmpeg | 任意较新版本 | 合成 mp4；没有则装系统 ffmpeg 或 `pip install imageio-ffmpeg` |
| Chrome / Edge | 任意较新版本 | 渲染时截图，避免下载 Chromium |

Remotion 对个人和 3 人及以下公司免费；更大规模商用先读 [Remotion 许可](https://www.remotion.dev/license)。

命令里的 `python` 如果指向 Python 2 或 3.9，换成 `python3` 或你的 3.10+ 解释器。

### 3. 对 Agent 说一句话

在任意工作目录打开 Qoder / Claude Code / Codex（能执行终端命令的 Agent），然后说：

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

这句话说完，Agent 会自己完成：

1. 建本期项目目录：复制 Remotion 模板、47 款风格和工具，装一次 npm 依赖（第一次约 600 MB，5–10 分钟）；
2. 定节奏：有 BGM 就分析 BPM / 拍点 / drop，没有就生成静音网格；
3. 查 3–6 个事实点写 `notes/sources.md`，再写创意方案 `notes/treatment.md`；
4. 写分镜 `storyboard.json` + `storyboard.md`；
5. **停下来，把方案和时间表给你确认**；
6. 你确认后写场景、build、preview、render、qc。

你不需要自己敲 `new_project.py`、`prepare_bgm.py` 或 build / render。字幕、卡点、拟音和静音导出的默认规则都写在 [`SKILL.md`](SKILL.md)，不用每次重复。缺风格、时长、画幅或主题时，Agent 会按默认值或最多 4 个澄清问题补齐；缺 BGM 不追问，直接用静音网格。

BGM 只影响拍点分析，默认不混入成片；要成片里带 BGM，就在需求里明确说「成片里要带这首歌」。三种模式的对照见下面的「BGM 怎么处理」。

触发词：「做一期 XX 的知识视频」「Vibe 知识大赏」「卡点知识短片」「知识科普视频」。

### 4. 确认分镜，拿成片

Agent 会在分镜后停一次，给你创意方案、时间表和需要看的预览图。确认后它继续渲染，最终交付：

```text
<本期项目目录>/out/final.mp4          成片
<本期项目目录>/out/contact_sheet.jpg  全片缩略图
<本期项目目录>/out/qc.txt             自动检查
```

想改的时候直接说「第 3 场数字再大一点」「字幕太密」「换成玻璃拟态」，Agent 会改 `storyboard.json` 或 `src/scenes/` 后重跑。分镜确认是唯一强制停点；想跳过就说「直接做」。

## 手动模式（可选）

只有想自己控制每一步、或调试脚本时才需要下面这些命令；Agent 做片时不要求你执行。

### 建项目

```bash
# 路径按你的安装位置改：
# Claude Code 把 .qoder 换成 .claude；Codex 换成 .codex；
# 共用安装用 ~/.agents/skills/...；项目级安装用 .qoder/skills/... 或 .agents/skills/...
python ~/.qoder/skills/vibe-knowledge-director/scripts/new_project.py \
  ./my-film --style blackgold-chronicle --venv
cd my-film
```

这一步不是“再安装一次 skill”，而是给这一期复制一份独立工作目录：

- 把 Remotion 模板、47 款风格和工具复制到 `./my-film`；
- 按 `--style` 应用主题（这里是黑金编年）；
- 缺 Python 包时，在项目里建 `.venv` 并安装；
- 执行 `npm install`（第一次约 600 MB，几分钟；同一个项目之后不用再装，新项目会再装一次）。

`./my-film` 就是你的片子目录，后面所有命令都在它里面运行。

> 建项目最后会打印 `PY=...`。如果后面报 `ModuleNotFoundError`，把 `python` 换成那行 `PY=` 的路径；也可以先激活项目里的 venv（Windows Git Bash：`source .venv/Scripts/activate`，macOS / Linux：`source .venv/bin/activate`）。
>
> npm 慢：`npm config set registry https://registry.npmmirror.com` 后重跑。
>
> 第一次渲染卡在下载 Chrome：脚本会自动用本机 Chrome / Edge；也可以设 `REMOTION_BROWSER_EXECUTABLE` 指向浏览器可执行文件。

### 定节奏

这不是“检查有没有 BGM”，而是生成这一期的拍点表 `analysis/beats.json`。Agent 排分镜时用它对齐场景切换和关键动作。

```bash
# 有参考曲：把文件放到项目根目录（或写绝对路径），只分析 BPM / 拍点 / drop；成片默认不混入
python tools/prepare_bgm.py my-track.mp3 --target 150

# 没有参考曲：生成 150 秒静音网格
python tools/silence.py --seconds 150 --bpm 90
```

`150` 是示例片长（2 分 30 秒）；要 2 分钟写 `120`，3 分钟写 `180`。两种方式都会生成 `analysis/beats.json`；有参考曲时还会生成拍点图 `analysis/bgm_map.png`。

### 手动构建和渲染

```bash
python tools/build.py              # storyboard.json → 帧级时间线 + mix.wav
python tools/preview.py --scenes   # 生成预览图
python tools/preview.py 340 352 676  # 看指定帧
python tools/render.py             # → out/final.mp4 + out/debug.mp4
python tools/qc.py                 # → out/qc.txt + out/contact_sheet.jpg
python tools/qc_sfx.py             # 音效密度检查
```

改片时改哪里：

- 文案 / 卡点 → `storyboard.json`，再跑 `build.py`
- 画面 → `src/scenes/`
- 音量 → `gain` / `meta.sfxGain`
- 换风格 → 先 `python tools/apply_style.py --list`，再 `python tools/apply_style.py 玻璃拟态`

## 工作流与节奏

```text
澄清(4问) → 查证 → 创意方案 → 分镜(storyboard.json) → 你确认
      → 场景(Remotion tsx) → build → preview(看图改) → render → qc
```

分镜确认是唯一强制停点；想跳过就说“直接做”。

三层节奏，各管各的：

1. **字幕**：跟阅读速度，不卡拍。横屏 ≤22 字/条，竖屏 ≤12 字/条。
2. **画面事件**：A/B/C 三档。标题/揭示/反转/片尾 ≤3 帧；语义点落拍或半拍；过程动画跟内容走。
3. **呼吸**：转场与留白；drop 前收紧，drop 上硬切。

每场先按 [`references/camera.md`](references/camera.md) 选镜头（微距证据 / 桌面俯拍 / 剖面推进 / 拉远揭晓…），再写组件；字幕按 [`references/copy.md`](references/copy.md) 删字。

## BGM 怎么处理

参考 BGM 是节拍器，不是背景音乐。三种模式只改变成片音轨，分镜时间线都来自同一份 `analysis/beats.json`：

| 模式 | 适合 | 怎么做 | 成片音轨 |
|---|---|---|---|
| 无 BGM 网格 | 没有音乐文件 | `python tools/silence.py --seconds 150 --bpm 90` | 只有音效 |
| 参考 BGM（默认） | 有音乐，只想用它卡点 | `python tools/prepare_bgm.py my-track.mp3 --target 150` | 只有音效；**BGM 不混入** |
| 带 BGM 导出 | 明确要 mp4 里就有这首歌 | 先 `prepare_bgm.py ... --target 150`，再 `build.py --with-bgm` 或 `meta.bgmExport="include"` | BGM + 音效 |

**默认是“参考 BGM”，不是“带 BGM 导出”。** 只跑 `prepare_bgm.py` 不会把歌混进 mp4；要让成片自带音乐，必须再加 `--with-bgm` 或 `"bgmExport": "include"`。`build.py --no-bgm` 可以反过来临时强制静音。

**BGM 会按实际片长裁剪或循环。** `--target` 就是成片长度（例如 150 秒）：歌更长就在小节线上剪掉多余部分，歌更短就在小节线上循环接上，让音乐继续对齐拍点。分镜改长或改短后，用新的 `--target` 重跑 `prepare_bgm.py` 再 build，不要沿用旧拍点；没有 BGM 时，`silence.py --seconds` 同样按实际片长写。`--target` 和音乐差太远时脚本会警告并保持原长，这时优先改内容，或先在剪辑软件里把音乐裁到片长。

**发布时加平台音乐**：默认静音导出只留音效，并自动 +4 dB，给平台音乐留掩蔽余量。在抖音/剪映的曲库里选一首，再把第一句 drop 对到 `out/debug.mp4` 的拍点；若平台音乐盖住音效，把 `meta.sfxGain` 调到 +2~+4 重导。

**带 BGM 导出时**：BGM 归一到 −19.5 dBFS，重击处自动压低 3 dB（`meta.autoDuck`）；混音要自己听一遍，模型听不到声音。参考曲只在本机使用，不随仓库分发。

## 它产出什么

以下文件都在本期项目目录里：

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

## 风格：47 款 + 剪映 12 趋势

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

全部 47 款：`styles/catalog.json` 与 `python tools/recommend_style.py --list`。

![style wall](docs/style-wall.jpg)

### 47 款怎么来的

44 套上游规格 + 黑金编年 + 形变 / 3D 两款补齐；剪映 12 趋势是**别名层**，映射到已有规格，不复制 12 套新皮：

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

在本期项目目录里执行：

```bash
python tools/apply_style.py 玻璃拟态
python tools/apply_style.py trend-3d
```

浏览全部风格：[docs/styles.html](docs/styles.html)（47 张风格卡 + 12 张趋势卡，可搜索 / 筛选 / 点开看规格） · [Markdown 版](docs/styles.md)

## 为什么做它

市面上已经有三类知识视频工具：一类有 40+ 风格但不管卡点；一类能卡 BGM 但每支片子长得一样；一类方法论很好但工程不可复用。这个项目把三者拆开重组：

| 能力 | 做法 |
|---|---|
| **47 款风格规格** | 44 套上游 + 黑金编年 + 形变 / 3D 两款补齐；剪映 12 热门是别名层。澄清时只展示常用的 11 款，用户描述风格时自动找最近的一款 |
| **真正的卡点** | 分析 BGM 的 BPM / 拍点 / downbeat / drop，场景切在小节线，关键动作落在 drop，转场在拍上“落地” |
| **BGM 为主，拟音可选** | 音乐负责情绪；拟音只在材质、重量、揭晓、重大转场出声；默认 0–15 个/分钟、任意 10 秒 ≤4；0 拟音也合法，`qc_sfx.py` 按 `sfxProfile` 检查 |
| **字幕承载叙事** | 无旁白；中文 ≤22 字/条，按阅读速度停留，**不**跟着拍子走 |
| **风格图鉴** | 47 张风格卡 + 12 张趋势卡，可搜索、按家族筛选、看规格；`docs/styles.html` 自包含，无外部依赖 |
| **BGM 只做参考** | 分析用户音乐的 BPM/拍点/drop 来排分镜和动画，**默认不混入成片**；发布时加平台音乐 |
| **要音乐也能给** | 用户明确要求时，`bgmExport="include"` 或 `build.py --with-bgm`，可用 `--target` 在小节线上裁/循环 BGM |
| **横 + 竖** | 横屏主片推荐 2–3 分钟（120–180 秒）；竖屏 15–30 秒单点衍生；时长可指定，共用同一套风格与节拍网格 |
| **事实有来源** | A/B/C 三级事实表；每个数字、年份、引文进 `notes/sources.md` |
| **逆向爆款** | 给定参考片，量出 BPM、16s 拍网格、卡点率、前摇与音效频谱，并判断是否有独立拟音；卡点分 A/B/C 三档，静默只给 1–3 个锚点 |

## 架构

```
vibe-knowledge-director/
├── SKILL.md                 Agent 的操作手册（入口）
├── CHANGELOG.md             版本更新日志
├── README.en.md             英文说明
├── references/              查证、方案、叙事、节奏、分镜、镜头、字幕文体、风格、qc、发布
├── formats/                 横屏主格式 / 竖屏衍生规格
├── styles/                  47 份 STYLE.md（含 house）+ 12 趋势别名 + catalog
├── scripts/                 建项目、风格、音乐、构建、预览、渲染、qc
├── template/                Remotion 引擎 + 组件库（无现成场景）
├── assets/sfx/              277 条 CC0 拟音 + 3 份许可（Kenney）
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

差异：本项目的重点是**创作层的导演流程**——风格选择、事实门槛、BGM 为主的可选拟音、横竖双格式，以及把“每期重新设计”写成可执行的约束。逐项借鉴与原创说明见 [docs/REPORT.md](docs/REPORT.md) 与 `NOTICE.md`。

## 常见问题

**为什么不直接带 BGM？**  
见上面的「BGM 怎么处理」。用户给的 BGM 通常只适合做卡点参考，而且平台发布时本来就要加音乐。默认导出只有画面 + 可选拟音，避免版权和二次混音问题；需要带 BGM 的版本时用 `--with-bgm`，参考曲不会被打进仓库。

**真的可以一个拟音都不加吗？**  
可以。BGM 已经承担情绪和重音时，0 拟音是合法成片，`qc_sfx.py` 会 PASS。需要加时，只加在材质、重量、揭晓、重大转场上，不铺满。

**竖屏怎么做？**  
横屏主片之外，`examples/blackgold-vertical/` 是一个 1080×1920 的五场骨架：复制场景、改 `storyboard.json`、`apply_style.py` 同步 theme 的 W/H、`silence.py --seconds 24 --bpm 90`，再 build → preview → render。竖屏字幕按 `meta.maxZh: 12` 检查，安全区见 `formats/vertical-beat.md`。竖屏是可选切条，不是每期必做。

**47 款风格都能直接渲染吗？**  
47 份是风格规格；目前只有 `blackgold-chronicle` 带可执行的 `overrides/`（`theme.ts` + `chrome.tsx`）。其余风格需要按规格写场景，或先 `apply_style.py` 再改场景。这不是“47 个一键模板”。

**为什么不提供一个万能场景？**  
因为每期主题的世界、道具、三个高潮都不同。引擎提供镜头、转场、HUD、字幕和时间线；场景必须重写，否则就会退化成模板片。

## Roadmap

- [x] 竖屏可执行场景包：`examples/blackgold-vertical/`（1080×1920 / 24 秒 / 五场）
- [x] 英文版 README：`README.en.md`
- [ ] 更多 house 风格的可执行主题（现有 47 份规格，只有 1 份带 overrides）
- [ ] 封面帧自动导出 3:4
- [ ] 英文字幕轨

## 更新日志

- [CHANGELOG.md](CHANGELOG.md)：按版本记录新增、改动与验证。
- [GitHub Releases](https://github.com/wangshuosss34/vibe-knowledge-director/releases)：每个版本的变更摘要与升级说明。

当前版本：**v1.1.0**（2026-11-29）——镜头语法、字幕文体、可执行竖屏样片，分镜后默认确认。

## 许可

代码与文档 MIT。拟音 CC0（Kenney）。字体 OFL（Noto Serif SC / Lora）。**不包含**任何商业音乐；用户提供的 BGM 只在本机做节拍分析，默认不进入成片。风格画廊里的预览卡由本仓库的脚本生成，不使用上游演示图；授权与来源见 `NOTICE.md` 与 `docs/SOURCE_AUDIT.md`。

---

<div align="center">

如果这个项目帮你省下了一期片子的时间，欢迎 <a href="https://github.com/wangshuosss34/vibe-knowledge-director">star</a>；有想加的 style 或格式，开 issue。

</div>