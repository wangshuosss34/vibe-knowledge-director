# 项目说明与上游借鉴报告

> 这份报告回答三个问题：**这个 skill 到底是什么、从三个 GitHub 项目里借鉴了什么、现在能不能发 GitHub。**
> 结论先说：代码与文档已经收口到 v1，并已发布到 GitHub；发布后还差你亲自跑一支真实片子、听一遍混音。

## 1. 一句话定位

**输入一个知识主题，输出一支可直接发布的「Vibe 知识大赏」风格中文知识短片。**
没有旁白；画面、字幕、BGM 卡点、可选拟音一起讲清一个点；横屏 2–3 分钟主片，竖屏 15–30 秒衍生；Remotion 渲染，帧号纯函数，可复现。

它不是一个“视频模板”，而是一套**导演流程 + 风格系统 + 确定性工具链**：

- 先把主题锐化成能画出来的洞见；
- 再选一种看世界的方法（47 款风格规格）；
- 用参考 BGM 的拍点排分镜，但不把 BGM 混进成片；
- 只在必要的地方加拟音，BGM 为主；
- build → preview → 看图改 → render → qc；
- 最后给出标题、简介、标签、封面帧和音频策略。

## 2. 从三个上游项目分别借鉴了什么

三个项目都是 MIT。**MIT 覆盖代码与文档，不覆盖作者的演示视频、海报、still.jpg、style wall 和默认 BGM。** 本仓库只借鉴可复用部分，演示素材一律不复制。

### 2.1 aliangSSS/aliang-knowledge-video

**借鉴的是“工程骨架”**：这是本 skill 能跑起来的地基。

| 借鉴内容 | 在本仓库的位置 | 说明 |
|---|---|---|
| Remotion 引擎、世界镜头、13 种转场、HUD、震屏、组件库 | `template/` | 保留引擎；场景全部由每期重新写，不提供现成场景 |
| storyboard → 帧级时间线、事件吸附、转场、混音 | `scripts/build.py` `events.py` `mix.py` `layout.py` `transitions.py` | 本地做了修改：静音底轨、`silence` 硬切、BGM 可选混入 |
| BGM 分析、时长适配、预览、渲染、自检 | `scripts/analyze.py` `prepare_bgm.py` `preview.py` `render.py` `qc.py` `stills.mjs` | 本地改为去掉默认 BGM 依赖；浏览器优先 Remotion Headless Shell，缺失时回退本机 Chrome/Edge |
| Kenney CC0 拟音 277 条 + 3 份许可 | `assets/sfx/` | 原许可 CC0，保留 License |
| 创作方法论文档 | `references/design.md` `narrative.md` `rhythm.md` `storyboard.md` `components.md` `qc.md` | 有改写，不是逐字复制 |
| 完整示例《墨菲定律》 | `examples/murphys-law/` | 只学写法，不套结构 |
| 合成音引擎 | `scripts/sfx.py` | **起初与上游逐字节相同**；本版增加 `rustle` 与出处注记 |

**没有拿的**：上游默认 BGM `assets/bgm/default.mp3`。它不在 MIT 范围内，本仓库不包含任何商业音乐。

### 2.2 andyhuo520/vibe-knowledge

**借鉴的是“风格库”**：这是本 skill 的视觉宽度。

| 借鉴内容 | 在本仓库的位置 | 说明 |
|---|---|---|
| 44 款风格元数据 | `styles/catalog.json` | 保留 key、名称、家族、适配题材、关键词、模板等字段 |
| 44 份风格规格 | `styles/<key>/STYLE.md` | 按本项目的写作结构重写整理，不是原样搬运 |
| 风格推荐思路 | `scripts/recommend_style.py` | 用户描述风格时，在 47 款里找最近的一款，以它为底改差异 |

**本地新增/重组**：

- `blackgold-chronicle` house style：唯一带 `overrides/` 的可执行主题（`theme.ts` + `chrome.tsx`）。
- `morph`、`render3d` 两款补齐规格。
- `styles/curated.json`：默认风格 + 11 款澄清候选池（不整张展示）。
- `styles/trends.json`：剪映 12 个热门说法作为**别名层**，映射到已有规格，不复制 12 套新皮。
- `scripts/build_style_gallery.py` + `gallery_content.py`：生成 `docs/styles.html` / `styles.md` / `style-wall.jpg` 风格图鉴。
- 最终 47 款 = 46 条 catalog + 1 款 house。

**没有拿的**：上游的 `still.jpg`、海报、style wall、样片视频、Release 合集。它们属于作者演示素材，本仓库只在图鉴里给外链。

### 2.3 xiazhuo123456789/vibe-knowledge-video

**借鉴的是“质量门与数字纪律”**，不是代码。

| 借鉴内容 | 在本仓库的落点 | 说明 |
|---|---|---|
| 机器自检只能查规格，查不出观众是否看懂；必须看图改图 | `references/qc.md`、`SKILL.md` 第 6 步 | 预览必须打开 `out/preview.jpg` / contact sheet 逐张看 |
| 渲染 → 总览图 → 挑毛病 → 修复 → 重截同一时刻 → 确认没改坏别处 | `references/qc.md` | 写成可执行的人工检查清单 |
| 固定种子、同一帧重渲一致 | `SKILL.md` 不可违反第 7 条 | 禁止 `Math.random`、CSS transition、网络请求 |
| 模拟数据必须标注“模拟/示意” | `references/research.md`、`references/qc.md` | 数字要有来源，查不到不写 |
| 结论数字来自计算；文案与计算不符时改文案 | `references/research.md` | A/B/C 事实分级 + `notes/sources.md` |
| 交付时如实列出不满意之处、未逐帧检查的段落 | 交付说明、`notes/publish.md` | 不把“跑通”说成“好看” |

**没有拿的**：它的 `scripts/` 代码、`assets/template.html`、`docs/original-analysis/` 的 OCR 文本。只借鉴方法论，未复制。

## 3. 本项目的原创部分

这些不是三个上游现成的东西，是这次为“导演流程”新写的：

1. **统一的 47 款风格系统**：把 44 套上游规格 + house + morph/render3d 收进一份 catalog，再叠 12 个剪映趋势别名和 11 款常用展示；图鉴由本地脚本生成。
2. **`scripts/analyze_reference.py`**：numpy-only 逆向工具。量 BPM、16 秒拍网格、卡点率、事件前亮度/音量、音效频谱，并用“24 段对数频带 + 包络 + 波形旁证”判断两支片子是否同一首 BGM。
3. **`references/audio-study.md`**：对 8 支参考片的实测报告，包含卡点率、前摇、频谱、BGM 同一性、缺 BGM 的处理。
4. **A/B/C 三档卡点**：A 级（标题/揭示/反转/片尾）≤3 帧；B 级（结论/数字）落拍或半拍；C 级（线条/粒子/打字）跟内容走。不是“所有动作都 3 帧”。
5. **“静寂-爆发”事件字段 `silence`**：`storyboard.json` 里声明，`build.py` 写进时间线，`mix.py` 在 BGM 上做 0.10s 硬切，`qc_sfx.py` 限制全片 1–3 次。
6. **BGM 为主、拟音可选的密度档位**：`meta.sfxProfile` = `bgm-led`（默认，0–15 个/分钟，任意 10 秒 ≤4）/ `standard` / `dense`；0 拟音是合法选择。
7. **`rustle` 拟音**：纸/布质感，给线条生长用，不用 whoosh 冒充。
8. **横屏 + 竖屏双格式**：`formats/chronicle-16x9.md` 与 `formats/vertical-beat.md`，共用同一套风格与节拍网格。
9. **发布流程**：`notes/publish.md` 的 3 个标题、简介、5 标签、封面帧号、音频策略。
10. **中文文档与 5 行交付**：面向中文创作者，不是英文 README 的直译。

## 4. 结构上和那三个项目像不像？

**骨架像，内容不一样。** 这是有意的：skill 的通用解剖结构就是 `SKILL.md + references + scripts + template/assets + examples`，aliang 已经验证过这套结构；本项目在这套骨架上加了“风格库层”和“实测音频层”。

| 层 | aliang | xiazhuo | andyhuo | 本项目 |
|---|---|---|---|---|
| 入口 | `SKILL.md` + `README.md` | `SKILL.md` + `AGENTS.md` | 多 skill 单仓 | `SKILL.md` + `README.md` |
| Agent 文档 | `references/` | `references/` 13 篇 | 每个 skill 自带 | `references/` 12 篇 + `formats/` 2 篇 |
| 确定性工具 | `scripts/` 15 个 | `scripts/` 5 个 | 每个 skill 自带 engine/tools | `scripts/` 22 个 |
| 渲染 | Remotion `template/` | HTML Canvas + Playwright | 自研 engine + 浏览器 | Remotion `template/` |
| 视觉系统 | 一套品牌 + design.md | `style-guide.md` | 44 套风格 | 47 套规格 + 12 趋势别名 + 图鉴 |
| 音频 | BGM + 277 条拟音 | Python 合成 BGM | 每个 skill 自带 | 参考 BGM + 277 条拟音 + 可选拟音策略 + 逆向工具 |
| 示例 | `examples/murphys-law/` | `examples/README.md` | 多支样片 | `murphys-law/` + `blackgold-demo/` |
| 格式 | 16:9 | 16:9，2–2:45 | 多种 | 16:9 主片 + 9:16 衍生 |
| 发布说明 | README | `publish-guide.md` | README + 海报 | `notes/publish.md` + `docs/REPORT.md` |

差异一句话：**aliang 给了引擎，andyhuo 给了风格，xiazhuo 给了质量门；本项目把它们收成“每期重新设计”的导演流程，并把音频规则改成有实测依据的分档，而不是一刀切。**

## 5. 仓库里到底有什么

```text
vibe-knowledge-director/
├── SKILL.md                  Agent 操作手册（入口）
├── README.md                 给人看的项目说明
├── NOTICE.md                 第三方来源、许可与边界
├── LICENSE                   MIT
├── references/               12 篇创作规范
│   ├── intake.md             2 问澄清 + 风格卡 + 画幅时长默认
│   ├── research.md           事实分级、来源表、数字上屏
│   ├── design.md             世界、叙事、三个高潮、防套用
│   ├── narrative.md          知识叙事结构
│   ├── rhythm.md             三层节奏 + BGM 为主的声音设计
│   ├── audio-study.md        8 支爆款的实测报告
│   ├── storyboard.md         storyboard.json 全字段
│   ├── bgm.md                参考/无 BGM/带 BGM 三种策略
│   ├── style.md              品牌 + 47 款风格 + 12 趋势 + 应用规则
│   ├── components.md         引擎组件库
│   ├── qc.md                 自动/人工检查清单
│   └── publish.md            标题、简介、标签、封面、平台
├── formats/
│   ├── chronicle-16x9.md     横屏主格式与七场配方
│   └── vertical-beat.md      竖屏衍生与五场配方
├── styles/
│   ├── catalog.json          46 条风格元数据
│   ├── curated.json          11 款澄清候选池
│   ├── trends.json           剪映 12 趋势别名
│   ├── blackgold-chronicle/  house style（唯一带 overrides）
│   └── <44+2 款>/STYLE.md    风格规格
├── scripts/                  22 个工具
│   ├── new_project.py        建项目
│   ├── apply_style.py        应用风格
│   ├── recommend_style.py    按描述推荐风格
│   ├── prepare_bgm.py        BGM 分析/裁剪
│   ├── silence.py            无 BGM 时的静音网格
│   ├── analyze_reference.py  逆向参考片
│   ├── build.py              storyboard → timeline + mix
│   ├── preview.py            抽帧预览
│   ├── render.py             渲染 mp4
│   ├── qc.py                 成片自检
│   ├── qc_sfx.py             音效密度门禁
│   ├── build_style_gallery.py / gallery_content.py  风格图鉴
│   └── ...                   引擎/事件/混音/拟音等
├── template/                 Remotion 引擎 + 组件库（无现成场景）
├── assets/sfx/               277 条 CC0 拟音 + 3 份许可（Kenney）
├── examples/
│   ├── murphys-law/          完整示例（只学写法）
│   └── blackgold-demo/       25 秒最小样片源码
└── docs/
    ├── styles.html/.md       47 张风格卡 + 12 张趋势卡
    ├── style-wall.jpg        风格墙
    ├── demo.gif              25 秒样片 GIF
    ├── REPORT.md             本报告
    └── SOURCE_AUDIT.md       来源核查
```

一个项目生成后，还会多出 `notes/sources.md`、`notes/treatment.md`、`notes/style.md`、`storyboard.json`、`storyboard.md`、`out/` 等；这些是“每期片子”的产物，不进 skill 仓库。

## 6. 声音设计为什么改成“BGM 为主、拟音可选”

你最新给的 35 秒参考片很关键：它听起来几乎没有独立拟音，只有 BGM。实测也支持这个判断：

| 指标 | 结果 | 读法 |
|---|---|---|
| 时长 / BPM | 35.0s / 136.3 | 1 拍 440ms，1 小节 1.76s |
| 12 个强画面卡点 | 100% 在 ±3 帧内，中位 15ms | 画面几乎钉死在拍上 |
| onset 数量 | 134 个，3.83 个/秒 | 密度不低，但全部是音乐事件 |
| onset 与 1/8 拍网格 | 100% 在 30ms 内，中位 14ms | 没有“离拍”的独立拟音 |
| 低频 30–120Hz | 事件处 +0.01 | 没有 impact / thud |
| 高频 4–8kHz | 事件处 +1.11，+0.1s 已回落 | 像 BGM 的鼓/镲，不是长 whoosh |
| 事件前音量 | 0.43–1.90，多数 >1.5 | 不静音，后段反而渐强 |
| 立体声 | L/R 相关 1.00 | 双声道同源，没有声像分离的拟音层 |

所以规则改成：

- **先问“这个动作需要被听见吗”**。纯文字、纯色块、数据刷新、装饰闪烁，默认不配音。
- **BGM 已有重音的拍点，不要双打**。要补就补 BGM 没有的频段：低频重量、纸布质感。
- **默认 `bgm-led`**：0–15 个/分钟，任意 10 秒 ≤4，至少 3 段 10 秒只有 BGM/画面。
- **信息密集但仍要拟音**：`standard`（8–30/分钟，≤8/10s）。
- **真正的混剪**：`dense`（≤45/分钟，≤12/10s）。
- **0 拟音是合法成片**，`qc_sfx.py` 会直接 PASS。

同时保留“静寂-爆发”，但它是稀缺动作：全片 1–3 次，0.10s 硬切，只给最重要的揭示；不是每个 drop 前都静 3 帧。

## 7. 实测语料与结论

| 片子 | 时长 | BPM | ±3 帧内 | 中位偏差 | 声音特征 |
|---|---|---|---|---|---|
| 15024 | 118.4s | 85.2 | 25% | ~190ms | 低频撞击；用提供的参考曲 |
| 217d | 146.4s | 112.8 | 50% | 114ms | 清脆点击/敲击 |
| 913785 | 133.0s | 112.8 | 41.7% | 106ms | 与 217d 几乎同一音轨 |
| 661604 | 152.5s | 112.8 | 58.3% | 76ms | 同一首曲目 A，混音不同；风声/上升 |
| cc381 | 194.0s | 112.8 | 100% | 4ms | 另一首 112.8 曲；点击/敲击 |
| afc | 209.1s | 65.8 | 66.7% | 29ms | 明显前摇；缺原始 BGM |
| 161224 | 56.0s | 67.9 | 17% | 215ms | 金色生命曲线；缺原始 BGM |
| 新增 35s | 35.0s | 136.3 | 100% | 15ms | 纯 BGM，无独立拟音；缺原始 BGM |

BGM 同一性不是靠 BPM 猜的：用 24 段对数频带（对混音/母带稳健）+ 包络 + 波形旁证。结论：

- 217d / 913785 / 661604 共用同一首 112.8 BPM 曲目 A；
- cc381 是另一首同 BPM 曲；
- 15024 用你给的 85.2 BPM 参考曲，偏移 +0.12s；
- afc、161224、新增 35s 三支都没有匹配到原始曲。

## 8. 验证状态

**已做**：

- 全部脚本 `py_compile` 通过（系统 Python 与临时 venv）。
- `analyze_reference.py` 在 8 支参考片上跑通；新增 35s 的 BPM、卡点率、onset 网格、频带数据已写入 `audio-study.md`。
- 在 `projects/engine-baseline` 上跑过 `build.py --with-bgm` + `silence`：时间线写入、`mix.wav` 生成、`qc_sfx.py` PASS/WARN 正常。
- `qc_sfx.py` 新增 `bgm-led/standard/dense` 三档，读 `meta.sfxProfile`，命令行可覆盖；在 baseline 上实测三种档位输出不同判定。
- 风格计数一致性检查：47 = 46 catalog + house；修正了 `trends.json` 里“45 款原有”的旧计数。
- 已发布到 GitHub（public，MIT）：<https://github.com/wangshuosss34/vibe-knowledge-director>；README 的 demo GIF、预览图、风格墙均为本地生成。
- 已创建 `v1.0.0` tag 与 GitHub Release：<https://github.com/wangshuosss34/vibe-knowledge-director/releases/tag/v1.0.0>。
- 已创建 `v1.1.0` tag 与 GitHub Release（镜头语法、字幕文体、可执行竖屏样片、分镜确认）：<https://github.com/wangshuosss34/vibe-knowledge-director/releases/tag/v1.1.0>。
- 竖屏示例包 `examples/blackgold-vertical/` 已完成并实测：1080×1920 / 30fps / 24s / 5 场 / 4 条字幕 / 3 个拟音；`build.py` 0 警告（10 个卡点事件，偏差 >1 帧 0 个），`qc_sfx.py` PASS（8/min，最密 10 秒 3 个），`typecheck` 通过，`render.py` 出 `final.mp4`（30.3 MB）+ `debug.mp4`（7.9 MB），`qc.py` 七项全 PASS（峰值 −12.94 dBFS）。`build.py` 新增 `meta.maxZh`，竖屏字幕按 ≤12 字强制检查。
- 补充 `references/camera.md`（12 个镜头模式、场景选镜、转场配对）与 `references/copy.md`（字幕文体、删字、数字纪律）；`SKILL.md` 第 4/5 步与 `qc.md` 已挂接。分镜后默认停一次等用户确认。

**未做 / 需要你确认**：

- 这一轮没有重跑 Remotion 完整渲染（改的是分析、混音、QC 和文档；引擎未动）。
- 没有真人听感测试；拟音是否“必要”、BGM 是否盖住拟音，需要你戴上耳机听一遍。
- 竖屏独立场景包已在 `examples/blackgold-vertical/` 提供可执行骨架（五场配方、安全区、`maxZh: 12`），但它是**可选衍生**，不是每期必做。抖音知识区仍以横屏 16:9 长片为主；竖屏切条按 `formats/vertical-beat.md` 另建 1080×1920 项目。

## 9. GitHub 发布记录

**仓库**：<https://github.com/wangshuosss34/vibe-knowledge-director>

**About**：
> 把一个知识主题做成可直接发布的《Vibe 知识大赏》中文知识短片：47 款风格、BGM 卡点、可选拟音、中文字幕、Remotion 渲染，支持横屏主片与竖屏衍生。

**Topics**（17 个）：
`claude-code` `qoder` `skill` `remotion` `knowledge-video` `douyin` `video-generation` `storyboard` `motion-graphics` `chinese` `ai-video` `short-video` `knowledge` `typescript` `video` `prompt-engineering` `content-creation`

**版本**：`v1.1.0` tag 已推送；Release 页：<https://github.com/wangshuosss34/vibe-knowledge-director/releases/tag/v1.1.0>。Release 不含视频/音频，只提供 GitHub 自动生成的源码包。`v1.0.0` 保留为首个公开版本。

**发布后检查**：

- [x] `README.md` 的演示 GIF / 预览图是本仓库自己生成的，不包含上游演示素材。
- [x] `NOTICE.md` 保留 aliang / andyhuo / xiazhuo 的 MIT 声明与“未包含默认 BGM / 演示素材”的边界。
- [x] 未提交 `node_modules/`、`.venv/`、`out/`、`analysis/bgm.wav`、`assets/bgm/`、参考视频、参考曲、`docs/original-analysis/`。
- [ ] 如果要给 Release 加样片：用**只有音效**的版本，或使用已获授权的音乐；不要把用户参考曲、抖音参考片、上游样片打进 Release。
- [ ] 跑一支真实主题，按 `references/qc.md` 看图改两轮，再决定是否把成片放进 README。
- [x] README 已明确“这是 skill，不是一键生成器；每期都要重新设计”。

## 10. 最后一句

这个仓库的价值不在“47 个风格”这个数字，也不在“能渲染 mp4”，而在于把**每期重新设计**写成了可执行的约束：事实要有来源、卡点要分档、拟音要可选、画面要看图改、交付要说清哪里没验证。

如果只把它当模板套，它会退化成“黑底 + 一句话 + 小图标”；如果按 `SKILL.md` 走完澄清、查证、方案、分镜、预览、自检，它才是一支能发的片子。