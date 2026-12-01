<div align="center">

<h1>Vibe 知识大赏 · 知识视频导演</h1>

<p>给一个主题，用 Remotion 做成一支有分镜、中文字幕和音乐卡点的知识短片。</p>

<p><strong>默认横屏 1920×1080 · 30 FPS · 2 分 30 秒 · 无旁白</strong></p>

<p>
<a href="#快速开始">快速开始</a> ·
<a href="#样片">看样片</a> ·
<a href="#交付文件">交付文件</a> ·
<a href="docs/styles.md">风格图鉴</a> ·
<a href="README.en.md">English</a>
</p>

</div>

## 快速开始

### 1. 安装 Skill

以 Codex 为例，在终端执行以下命令。安装后重新打开 Agent 会话。

```bash
git clone https://github.com/wangshuosss34/vibe-knowledge-director.git "$HOME/.agents/skills/vibe-knowledge-director"
```

| Agent | 安装目录 |
|---|---|
| Codex | `~/.agents/skills/vibe-knowledge-director` |
| Claude Code | `~/.claude/skills/vibe-knowledge-director` |
| Qoder | `~/.qoder/skills/vibe-knowledge-director` |

使用 Claude Code 或 Qoder 时，替换命令末尾的目录即可。同一条命令适用于 Bash 和 PowerShell。电脑需要有 Git、Node.js 18+（建议 20+）和 Python 3.10+。Agent 会为本期项目安装 npm 依赖，渲染优先使用已安装的 Remotion Headless Shell，也可使用本机 Chrome 或 Edge。

### 2. 给主题和风格

> 用 `vibe-knowledge-director` 做一期《咖啡为什么不会自己变热？》，风格你定。

主题和风格就能开工。时长、画幅、BGM 可选。已有脚本或分镜时可以直接附上，Agent 会沿用你指定的字幕、镜序和时间，并补齐未指定的画面和声音。

> 用 `vibe-knowledge-director` 做一期熵增定律，黑金编年，横屏两分钟。用我上传的音乐排卡点，先给我看分镜。

### 3. 确认分镜，收成片

Agent 会查证、写脚本和分镜，然后交创意方案与 `storyboard.md` 给你看。回复「按这版继续」后，它会制作场景、预览关键镜头、渲染并质检。想先看开场或最难讲清的一镜，可以指定先出短样。已确定方案时，可以说「直接做」跳过分镜确认。

## 样片

![《遗忘的形状》黑金编年样片截图](docs/hero.jpg)

《遗忘的形状》是约 25 秒的横屏样片，展示数字入场、切镜和字幕排版。 [看动图](docs/demo.gif) · [横屏源码](examples/blackgold-demo/) · [竖屏示例](examples/blackgold-vertical/)

## 规格与配乐

| 画幅 | 输出规格 | 时长 |
|---|---|---|
| **横屏主片**（默认） | **1920×1080，16:9，30 FPS** | 默认 2 分 30 秒，推荐 2–3 分钟 |
| 竖屏切条 | 1080×1920，9:16，30 FPS | 推荐 15–30 秒 |

可以在需求里指定其他时长。字幕按阅读速度停留，标题、揭晓、反转等关键画面动作按音乐锚点编排。

| 你的需求 | Skill 怎么处理 |
|---|---|
| 有 BGM，发布时在抖音或剪映添加 | 从参考曲取连续片段，分析拍点。成片保留已设计的音效，发布时按同版曲目和时间码对齐。 |
| 要把音乐导进 MP4 | 说「成片带 BGM」，Agent 会将参考曲与音效一起混入。 |
| 手头没有 BGM | 用静音节拍网格排时间线，关键动作仍可配音效。 |

选段起点、改变片长和小节剪接见配乐指南。 [配乐与卡点](references/bgm.md)

## 交付文件

| 文件 | 用途 |
|---|---|
| **`out/final.mp4`** | 带中文字幕的成片。 |
| **`storyboard.md`** | 分镜审阅表，含每场画面动作、字幕、时间、入场和音效。用户已有手写 `storyboard.md` 时，编译后的审阅表另存为 `out/storyboard.timeline.md`。 |
| `storyboard.json` | 可编辑的分镜源文件。改字幕和卡点后可重新构建。 |
| `out/contact_sheet.jpg`、`out/qc.txt`、`out/sfx_report.txt` | 全片缩略图、规格与时间线检查、音效密度报告。 |
| `notes/publish.md` | 候选标题、简介、标签、封面帧号和加曲对齐说明。 |
| `notes/treatment.md`、`notes/style.md`、`notes/sources.md` | 创意方案、画面风格和事实来源。 |
| `out/sample.mp4` | 按需导出的镜头短样。 |

## 风格图鉴

可以点名「黑金编年」「蓝图」「星空」，也可以描述你想要的感觉。黑金编年带可运行的主题覆盖，其余风格由 Agent 按规格实现。风格库共 47 份设计规格，可通过剪映趋势别名筛选。 [风格表](docs/styles.md) · [可搜索的图鉴](docs/styles.html)

<details>
<summary>手动构建与渲染</summary>

从 Skill 仓库目录创建一期项目。若生成脚本输出了 `PY=`，后续 `python` 命令使用该解释器。

```bash
python scripts/new_project.py ../my-film --style blackgold-chronicle --venv
cd ../my-film
```

有参考曲时用 `python tools/prepare_bgm.py "my-track.mp3" --target 150`。没有参考曲时用 `python tools/silence.py --seconds 150 --bpm 90`。

写好 `storyboard.json` 后，先执行 `python tools/build.py --no-audio` 生成审阅表。实现场景并在 `src/scenes/index.ts` 注册后，运行以下命令。

```bash
python tools/build.py
python tools/preview.py --scenes
python tools/preview.py --anchors
python tools/qc_sfx.py
python tools/render.py
python tools/qc.py
```

遇到 FFmpeg 或 FFprobe 缺失时，可以安装系统版本，再重试构建。 [制作流程](SKILL.md) · [分镜字段](references/storyboard.md) · [质检手册](references/qc.md)

</details>

## 许可与更新

代码与文档使用 MIT 许可。拟音、字体和其他第三方内容的来源与许可见 `NOTICE.md`。 [LICENSE](LICENSE) · [NOTICE](NOTICE.md) · [更新日志](CHANGELOG.md)
