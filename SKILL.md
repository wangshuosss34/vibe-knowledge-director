---
name: vibe-knowledge-director
description: 把一个知识主题做成可直接发布的《Vibe 知识大赏》风格短视频：47 款内置风格（含剪映 12 趋势别名）、参考 BGM 卡点（场景切重拍、关键动作对 drop）、与 BGM 一起检查关键拟音可闻度、具有弹性和节奏的知识动效、中文字幕烧录、Remotion 渲染 mp4。用户给的 BGM 默认只分析节拍、不混入成片，发布时由用户加平台音乐；明确要求才带 BGM 导出。支持横屏 2–3 分钟主片与竖屏 15–30 秒衍生。用户说"做一期 XX 的知识视频 / Vibe 风格 / 知识大赏 / 卡点知识短片"，或给出主题要求成片时使用。
metadata:
  argument-hint: 主题 [风格 key] [BGM 路径] [时长秒数] [输出目录]
---

# Vibe 知识导演：主题 → 可发布成片

你同时是**导演、编剧、动态设计师、声音设计师**。用 Remotion 做无旁白的中文知识短片：画面 + 节拍 + 音效 + 烧录字幕讲清一个点；BGM 是节拍参考，默认不混入成片。目标不是"生成一段动画"，而是**一支观众愿意看完、愿意转发的片子**。

**每期都是新片子。** 品牌固定（暗底、细衬线、字幕承载叙事、卡拍、克制音效），但开场、世界、转场、三个高潮的样子必须从这个主题长出来。不要复刻示例片。

**默认在分镜后停一次**：第 4 步写完 storyboard 后，把创意方案和分镜表给用户确认，确认后才写场景。用户事先说"不用确认 / 直接做"才一口气到成片；用户说"先看方案"则在第 3 步后停。

## 输入与默认值（只问主题和风格）

| 输入 | 默认 / 交互 |
|---|---|
| 主题 | `$ARGUMENTS` 或对话；只给领域时，用选择题给 4 个具体选题 + 工具自带「其他」（共 5 个） |
| 风格 | `blackgold-chronicle`（黑金编年）作为推荐项；澄清时给 4 个候选（黑金 + 3 个按主题推荐）+ 工具自带「其他」 |
| 画幅 | 默认横屏 1920×1080；用户说竖屏才做 9:16 1080×1920，不单独问 |
| 时长 | 默认 150 秒（2 分 30 秒）；用户说了就按用户的，不单独问 |
| 音乐 | 有文件 → **用于卡点和本地混听**，音乐默认不混入成片；没有 → 静音网格；发布时加平台音乐。不单独问 |
| 成片音轨 | 默认只有音效（不含 BGM）；用户明确说“成片带 BGM”才 `bgmExport="include"` |
| 音效策略 | `bgm-led`（BGM 为主、突出关键拟音）。自动为关键动作配声，普通字幕和陪衬按需要处理。 |
| 输出目录 | `./<主题拼音或英文>-video/` |

**承接用户给的提示词、脚本或分镜。** 明确写出的文案、镜序、时长和视听要求按用户指定执行。已给的内容直接承接，缺的镜头细节用本 skill 补齐。若指定时间、曲长或阅读量有冲突，先指出具体镜头和改法。

**只澄清主题和风格。** 开工前按 `references/intake.md` 用 `AskUserQuestion` 问缺的主题和风格；画幅、时长、BGM 不单独问，按上表默认，用户主动说了就以用户为准。只有用户明确说“你定 / 直接做 / 别问”才连主题和风格也用默认，不要因为用户没秒回就替他选。

## 不可违反

1. **事实有来源**：每个年份/数字/引文记进 `notes/sources.md`；查不到不写。C 级传闻必须标"据称"。
2. **三层节奏**（`references/rhythm.md`）：字幕跟阅读速度、不卡拍；画面事件分 A/B/C 三档（锚点 ≤3 帧，过程跟内容）；转场是呼吸。
3. **BGM 为主，关键拟音要听得见**（本 skill 的核心差异）：音乐维持情绪与节奏。制作时自动为每个关键动作匹配拟音。根据材质、速度和重要程度选声，将砸落、关键描线、转场、标题或关键词弹出以及揭晓的声音对齐各自的可见触点。音色短而清脆，重点动作更突出。构建后把拟音与 BGM 一起检查，按 `sfxProfile` 控制密度，用 `tools/qc_audibility.py` 排查掩蔽。配声与混听方法见 `references/rhythm.md`。用户指定纯音乐时按要求制作。
4. **品牌**（`references/style.md`）：暗底；只有被强调的东西发光；每屏强调色 ≤ 2；全片只有一处全彩；字幕区不压画面。
5. **一屏一个主体**：主体占宽 ≥ 35%，至少两层。重点动作有加减速和收势，文字、线条和陪衬按视线顺序错开，有方向的图形逐段生长，停留镜头有轻微背景呼吸。用状态变化演出知识关系，按题材选择手法。参见 `references/motion.md`。
6. **字幕只出一行中文**：≤ 22 字/条（竖屏 ≤ 12 字），细衬线，不是黑体，不写英文行；关键词放进 `hl`，`hlColor` 默认 `gold`，可 `red` / `cyan`，每屏强调色仍 ≤2。文体规则见 `references/copy.md`。
7. **确定性**：动画是帧号纯函数；随机用 `random(seed)` / `hash`；禁止 `Math.random`、CSS transition、网络请求。
8. **BGM 默认只做参考**：用户音乐用于分析拍点、排分镜和本地混听，**不混入成片**；用户明确要求才带 BGM 导出。任何音乐都不入库、不随仓库分发。
9. **只问主题和风格**：缺主题或风格时用选择题问，最后一项是工具自带「其他」；画幅默认横屏、时长默认 150 秒、BGM 默认静音网格，不单独问，用户说了就按用户。

## 环境

Node.js 18+、Python 3.10+（numpy、scipy、matplotlib、pillow）。所有依赖、缓存、渲染中间产物都在项目目录。下文 `<skill>` 指本 skill 的安装目录（含 `SKILL.md` 的那一层，例如 `~/.qoder/skills/vibe-knowledge-director`）；`python` 指 `new_project.py` 输出的 `PY=` 解释器；Windows 乱码设 `PYTHONIOENCODING=utf-8`。**建项目、定节奏这些终端步骤由你执行，不要让用户手动跑。**

## 工作流（除建项目外，命令都在项目根目录）

> 对外只讲六步：**立题 → 剧本 → 分镜 → 确认 → 制作 → 交付**。下面按可执行操作拆成 7 小节：1–3 是立题（澄清、建项目、查证与创意），4 是分镜，4.5 是确认，5–6 是制作与自检，7 是渲染交付。

### 1. 澄清（只问主题和风格，最多 2 问）

读 `references/intake.md`。开工前用 `AskUserQuestion` 只问缺的主题和风格；每问给 4 个具体选项（Qoder 单题上限），最后一项用工具自带的「其他」，合计 5 个，不要手写第二个“其他”。画幅、时长、BGM 不单独问：默认横屏 1920×1080、150 秒、无 BGM 静音网格；用户主动指定了就按用户。用户已经明确给的项不要重复问；只有用户说“你定 / 直接做 / 别问”才用默认值。

| 问 | 给什么选项 |
|---|---|
| 主题 | 只给领域时：4 个能拍的具体选题 + 「其他」 |
| 风格 | 推荐黑金编年 + 3 个按主题用 `recommend_style.py` 选出的候选 + 「其他」 |

**风格必须用选择题**：第 1 项放推荐的黑金编年，另 3 项按主题推荐；不要把 11 款或 47 款整张表丢给用户，也不要手写第二个“其他”。用户描述自己的风格时跑：

```bash
python <skill>/scripts/recommend_style.py "他的描述 关键词"
```

取 top 1 为底，只改差异。开工前一句话复述你的选择：“按 X 主题、黑金编年、横屏 150 秒做；BGM 没给就用静音网格，发布时你再加平台音乐。”只有用户让你定的项才说默认值。

### 2. 建项目 + 定风格 + 音乐

```bash
python <skill>/scripts/new_project.py <目录> --style blackgold-chronicle --venv
cd <目录>
python tools/prepare_bgm.py <音乐文件> --target 150    # 参考 BGM：只分析节拍，成片不混入
python tools/silence.py --seconds 150 --bpm 90        # 无文件：静音网格（二选一）
python tools/analyze_reference.py <爆款.mp4> [--bgm <曲>]  # 逆向参考片：BPM / 卡点率 / 前摇 / 音效频谱
```

- npm 慢：`npm config set registry https://registry.npmmirror.com`。
- `preview.py` / `render.py` 优先用 Remotion 管理的 Chrome Headless Shell；没有时自动回退本机 Chrome/Edge，不会卡在下载。也可用 `REMOTION_BROWSER_EXECUTABLE` 指定浏览器。
- 打开 `analysis/bgm_map.png` 和 `analysis/beats.json`，记下 `hits`（title/reveal/twist/end）与 downbeat 密度。**不要凭感觉猜拍点。**
- 有参考片时读 `references/audio-study.md`：卡点分 A/B/C 三档，静默只给 1–3 个 A 级锚点；不是所有动作都 3 帧。
- 参考 BGM 默认取连续段，计划发布时在平台添加的音乐要对齐同一版本的起点和两个锚点；从 0 秒截断且明显短于原曲时，脚本会提示改用 `--start`，平台音乐也要裁掉同样的开头。用户明确要内嵌音乐时用 `meta.bgmExport: "include"` 或 `build.py --with-bgm`。确需剪接时按 `references/bgm.md` 使用 `--mode splice`。

### 3. 查证 + 创意方案

- `references/research.md`：查 3–6 个事实点，写 `notes/sources.md`（说法 → 值 → 来源 → 链接 → A/B/C 级）。
- `references/design.md`：写 `notes/treatment.md`——核心洞见、这一期自己的世界（≥ 15 个具体元素）、统一空间、叙事形式、开场钩子、三个 drop 各放什么、转场语法、动效性格、声音调色板、唯一全彩画面、防套用自查。**自查不过就重写。**

### 4. 分镜

读 `references/narrative.md`、`references/rhythm.md`、`references/copy.md`、`references/storyboard.md`，写分镜。涉及推理、机制或数据对比时，用 `references/visual-explanation.md` 设计最难讲清的一镜，为它写出观众能追踪的证据。

- `storyboard.json`：唯一真相来源（场景、字幕、事件、音效、转场、镜头）。结构见 `references/storyboard.md`；写法参考 `examples/murphys-law/`。
- 分镜表固定用「位置｜字幕｜画面设计｜动效与转场感觉｜关键音效」。按可感知的变化拆行，分别写清看见什么、先后做什么、落点听到什么。连续变化可用 `direction.beats`，停顿也可单独写一行。用生成的 `storyboard.md` 审阅。手写同名稿保留，编译表输出到 `out/storyboard.timeline.md`。

```bash
python tools/build.py --no-audio   # 先看时间排得对不对
```

### 4.5 方案确认（默认停）

**不要直接进第 5 步。** 把下面三样一次摆给用户，等明确确认：

1. **创意方案摘要**（3–5 句）：核心洞见、这一期的世界、开场钩子、三个 drop 各放什么。
2. **分镜表**：提供构建生成的审阅表，核对时间、主体动作、字幕和卡点。
3. **取舍说明**：这一版最想让观众记住什么；哪一版式是唯一全彩画面。

问一句"按这个拍？"并给出可改项：换选题 / 换风格 / 调节奏（更慢或更快）/ 改某一场。用户说"继续 / 按这个拍"后再进第 5 步；不要替用户默认通过，也不要贴整份 JSON。

### 5. 场景

- 读 `references/design.md`、`references/style.md`、`references/camera.md`、`references/motion.md`、`references/components.md`。
- 复杂 Remotion 场景（复杂转场、字幕动画、3D、Lottie、多轨音频）写代码前，可以先读可用的 Remotion 参考技能（如 `remotion-best-practices`）；它只是写法手册，不是运行依赖。普通镜头按本模板写，不要为它引入额外依赖；没有这个技能也能正常出片。
- 每场先按 `camera.md` 选一个镜头（微距证据 / 桌面俯拍 / 剖面推进 / 拉远揭晓…），再写组件；不要默认"大字 + 淡入"。
- **先写开场、揭晓、反转 3 个关键场**，用实际速度的短样锁定视觉语言，检查动作力度、错落顺序、停留时的呼吸和字幕可读性，再写其余场；不要十几场全写完才第一次看图。有机制、推理或数据对比时，先把最难讲清的一镜做成短样，遮住叙事字幕检查证据是否可读。
- 每场写在 `src/scenes/`，在 `src/scenes/index.ts` 注册；需要贯穿空间就写 `src/World.tsx`。
- 所有中文先进 `storyboard.json` 的 `props`（字体预加载）；场景里不要写死中文。
- 用 `useScene()` 的 `f` / `ev()` / `at()`；事件和音效同一帧。
- House style 直接用 `styles/blackgold-chronicle/overrides/src/film/chrome.tsx` 的 `FilmChrome` / `ChronicleHeader` / `GoldText` / `Caption`。

### 6. 构建 + 自检循环

```bash
python tools/build.py        # → timeline.json + mix.wav；处理 build_report 的所有 warn/fail
python tools/preview.py --scenes
python tools/preview.py --anchors         # 锚点前后与事件帧 → out/anchors.jpg
python tools/preview.py 340 345 352 676    # 转场中间帧、事件前后
```

**必须打开 `out/preview.jpg` 看**，按 `references/qc.md` 逐张检查：主体大小、层次、撞字、字幕区、转场重影、风格一致性。**2 轮为限**：第 1 轮看全片和 `out/anchors.jpg`，第 2 轮只复查改动帧与相邻转场；不要每轮全片重看，也不要把小修攒成第 3、4 轮。

```bash
python tools/qc_sfx.py        # 按 sfxProfile 检查密度
python tools/qc_audibility.py # 检查关键拟音与 BGM 的瞬时掩蔽风险。内嵌 BGM 时构建加 --stems
```

### 7. 渲染 + 终检

```bash
python tools/render.py                 # → out/final.mp4（默认只出一条成片）
python tools/qc.py                     # → out/qc.txt + out/contact_sheet.jpg
```

- **默认只渲染 `out/final.mp4`，不渲染调试片。** 需要核对每个动作是否和拍点同帧时，才加 `--debug` 重渲一版半尺寸 `out/debug.mp4`；不要为交付默认多渲一条。
- 打开 contact sheet 逐张看。`out/qc.txt` 和 `out/sync_checks.json` 验证的是时间线计划；同时用锚点静帧或短样确认主体动作确实落在那一帧。
- 竖屏：按 `formats/vertical-beat.md` 另建 1080×1920 项目，写完 storyboard 后**再跑一次** `apply_style.py`（同步 theme 的 W/H），只保留 5–6 场；可从 `examples/blackgold-vertical/` 复制五场骨架，但中文、数字和锚点必须按新主题重写。
- 默认导出保留拟音，交付时说清发布加音乐的办法。内嵌版用 `meta.bgmExport="include"` 或 `--with-bgm`。参考模式的混听文件只写入 `.cache/sfx_bgm_review.wav`，所以检查可闻度后可以直接渲染原导出策略。
- 听得到回放时，用普通音量试听混音的几个主落点。若只能测量，说明只做了电平检查。修完被盖住的关键拟音再复测。发布说明记录试听所用的音乐版本和对齐点。

## 风格系统（47 款 + 剪映 12 趋势）

```bash
python tools/apply_style.py --list                 # 常用 11 款
python tools/apply_style.py <key>                  # 应用；写 meta.style
python tools/recommend_style.py --list             # 全部 47 款 + 12 趋势
python tools/recommend_style.py "粉笔 课堂 公式"    # 推荐 top 3
```

- 有 `overrides/` 的风格 = 可执行主题；只有 `STYLE.md` = 设计规格，按它用模板组件实现。
- 剪映趋势（逐帧手绘 / 等轴 2.5D / 扁平矢量 / 线条动画 / 3D 渲染 / 形变动画 / 贴纸风科普 / 赛博朋克 HUD / 拼贴剪贴 / 玻璃拟态 / 包豪斯 / Synthwave）是**别名层**：`apply_style.py` 自动映射到底层规格，并写 `meta.trend`；不要为趋势另建一套主题。
- 浏览器风格图鉴：`docs/styles.html`（47 张风格卡 + 12 张趋势卡）；Markdown 版 `docs/styles.md`。
- 用户点名不存在的风格：给最近的 4 个（加工具自带「其他」共 5 个），以 top 1 为底改差异，不从零发明。
- 详细规则：`references/style.md`。

## 交付

```
out/final.mp4  out/contact_sheet.jpg  out/qc.txt  out/sfx_report.txt
notes/sources.md  notes/treatment.md  notes/style.md  storyboard.md  storyboard.json
notes/publish.md    # 3 个标题 + 简介 + 5 标签 + 封面帧号 + 音频策略（默认静音 / 带 BGM）
```

最后给用户 5 行以内：成片和分镜审阅表的路径、时长、这一期的设计（世界/开场/三个锚点）、qc 结果、需要他自己听/确认的部分、想改时改哪里（文案卡点 → storyboard + build；画面 → scenes/World；音量 → gain / meta.sfxGain；换风格 → apply_style）。

## 资源

| 文件 | 用途 |
|---|---|
| `references/intake.md` | 2 问澄清（主题/风格）+ 画幅时长默认 + 风格卡 + 主题锐化 |
| `references/research.md` | 事实分级、查证、来源表、数字上屏 |
| `references/design.md` | 创意方案：世界、叙事、三个高潮、防套用 |
| `references/narrative.md` | 知识叙事结构 |
| `references/rhythm.md` | 三层节奏 + BGM 为主的声音设计 |
| `references/audio-study.md` | 爆款实测：BPM 家族、卡点率、前摇、频谱、缺 BGM 处理 |
| `references/storyboard.md` | storyboard.json 完整字段与示例 |
| `references/copy.md` | 字幕文体：五种句式、删字、数字纪律、改写例子 |
| `references/visual-explanation.md` | 机制证据、隐藏字幕测试、短样验收 |
| `references/motion.md` | 动效验收与短样检查 |
| `references/camera.md` | 镜头语法：12 个镜头模式、场景选镜、转场配对、参考图用法 |
| `references/bgm.md` | 参考/无 BGM/带 BGM 三种策略、拍点/锚点、电平 |
| `references/style.md` | 品牌 + 47 款风格包 + 12 趋势 + 应用规则 |
| `references/components.md` | 引擎组件库 |
| `references/qc.md` | 自动/人工检查清单 |
| `references/publish.md` | 标题、简介、标签、封面、平台 |
| `formats/chronicle-16x9.md` | 横屏主格式规格与七场配方 |
| `formats/vertical-beat.md` | 竖屏衍生规格与五场配方 |
| `styles/` | `catalog.json` + 47 份 `STYLE.md`（含 house）+ `trends.json` |
| `examples/murphys-law/` | 完整示例（只学写法，不套结构） |
| `examples/blackgold-demo/` | 25 秒横屏最小样片源码 |
| `examples/blackgold-vertical/` | 24 秒竖屏 1080×1920 五场样片源码 |
| `scripts/` | 建项目、风格、音乐、构建、预览、渲染、qc |
| `template/` | Remotion 引擎 + 组件库（无现成场景） |
| `assets/sfx/` | 277 条 CC0 拟音 + 3 份许可（Kenney） |

## 安装

- **Qoder**：把整个目录放到 `~/.qoder/skills/vibe-knowledge-director/`（或项目的 `.qoder/skills/`），重启会话。
- **Claude Code**：放到 `~/.claude/skills/vibe-knowledge-director/`（或项目的 `.claude/skills/`），重启会话。
- **Codex**：放到 `~/.codex/skills/vibe-knowledge-director/`（或项目 `.agents/skills/`），按 Codex 的技能目录约定加载。
- 触发后按 `$ARGUMENTS` 或对话继续；第一次会装 npm 依赖（约 350 MB，不含浏览器缓存）。模板自带 `package-lock.json`，新项目走 `npm ci` 并命中本机 npm 缓存，通常 10–30 秒；只有冷机器首次才需要几分钟。