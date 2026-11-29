# 设计说明

## 目标

把"做一期 Vibe 知识大赏"从一次性手艺，变成可重复的导演流程：**主题进，可发布成片出**。不是模板填空，也不是纯代码库——是给 coding agent 的操作系统。

## 非目标

- 不做自动选题机。主题的锐化由人和 agent 在澄清阶段完成。
- 不做自动事实核查。查证是流程的一等公民，不是模型自觉。
- 不做自动配乐。音乐版权不可控；用户文件默认只做节拍参考，成片静音，发布时用平台曲库；只有用户明确要求且确认授权，才把 BGM 混入 mp4。
- 不追求"全自动无人值守"。每期都需要看预览、改场景。

## 四层结构

```
SKILL.md            导演手册：默认值、不可违反、7 步工作流
references/         领域知识：查证、方案、叙事、节奏、分镜、风格、qc、发布
styles/             风格库：47 份规格（44 上游 + house + 2 款补齐），12 趋势别名，1 份可执行主题
template/ + scripts/ 引擎：storyboard → 帧级时间线 + 混音 → mp4
```

Agent 只读 `SKILL.md` 就能开工；需要细节时按链接下钻，避免一次性塞满上下文。

## 单一真相源

`storyboard.json` 是唯一需要手写的时间/声音数据：

```
storyboard.json ─┐
analysis/beats.json ─┴→ build.py → src/data/timeline.json  (帧级时间线)
                              └→ public/audio/mix.wav      (SFX；meta.bgmExport="include" 时才叠 BGM)
                              └→ out/build_report.txt      (时间/字幕/音量警告)
```

场景代码只读 `useScene()` 的帧与事件，不自己算绝对时间；改一句字幕或挪一个事件，重跑 `build.py` 即可，不用改 tsx。

## 三层节奏

| 层 | 驱动 | 规则 |
|---|---|---|
| A 叙事 | 字幕 | 停留 = max(3.5s, 字数×0.22+1)；不卡拍 |
| B 事件 | 音乐 | 场景切 downbeat；主事件对 drop；重复动作锁拍 |
| C 呼吸 | 转场 | 落在拍上；drop 前收紧，drop 上硬切 |

把三层混在一起（字幕也卡拍、每个动作都配音效）是多数知识视频"吵且机械"的根源。

## BGM 为主，拟音可选（核心差异）

上游默认"每个视觉事件都有音效"。本项目改成：**音乐负责情绪，拟音只给必须被听见的关键动作**。

- 只在材质、重量、揭晓、重大转场出声；纯文字/纯色块/数据刷新通常不配音。
- 默认 `bgm-led`：0–15 个/分钟，任意 10 秒 ≤ 4；至少 3 段 10 秒只有 BGM/画面；**0 拟音合法**。
- 信息密集但仍要拟音用 `standard`（8–30/分钟，≤8/10s）；真正的混剪用 `dense`（≤45/分钟，≤12/10s）。
- 同一时刻 ≤ 2 种不同音效；BGM 已有重音的拍点不要双打。
- `qc_sfx.py` 读取 `out/sync_checks.json` 与 `meta.sfxProfile` 做门禁，FAIL 必须改。

为什么：知识片的注意力在字幕、画面和音乐上；每个动作都配音会把"标点"变成"噪音"。实测有完全 0 拟音的爆款（35s 参考：134 个 onset 全部在 1/8 拍网格上，低频无冲击），见 `references/audio-study.md`。

## 三种音频策略

| 模式 | 产物 | 适用 |
|---|---|---|
| **参考 BGM（默认）** | 分析拍点/段落；成片只混 SFX，不混 BGM | 用户给音乐只为卡点，发布时自己加平台曲库 |
| **静音网格** | 按 BPM 生成拍点 + 静音底轨；只混 SFX | 用户没给文件 |
| **带 BGM 导出** | 分析拍点 + 混入 BGM（可 `--target` 裁/循环） | 用户明确要 mp4 里有这首音乐，并确认授权 |

三种模式产出同一结构的 `beats.json`，下游无感知。静音导出时 SFX 自动 +4 dB，给发布时加的平台音乐留掩蔽余量。仓库不附带商业音乐，用户文件也不入库。

## 风格系统

- **品牌层**固定：暗底、细衬线、字幕承载叙事、卡点、克制音效。
- **风格包**提供性格：配色、字体、版式、动效、转场语法、场景配方。
- 47 份 `STYLE.md` 是设计规格；`overrides/` 是可执行主题（目前 1 份）。
- `apply_style.py` 负责落地：复制 overrides、写 `meta.style`、同步 `theme.ts` 的 `W/H` 与画幅一致。
- 用户自定义风格：`recommend_style.py` 在 47 款里找最近，以它为底改差异，不从零发明。
- **剪映 12 趋势是别名层**：`trends.json` 把“逐帧手绘 / 等轴 2.5D / 玻璃拟态 / 包豪斯…”映射到已有规格；`apply_style.py` 写 `meta.trend`，渲染仍走底层 `STYLE.md`。不复制 12 套新主题，避免维护两份视觉。
- **图鉴**：`scripts/build_style_gallery.py` 从 `STYLE.md` 解析配色 / 字体 / 动态，生成自包含的 `docs/styles.html` 与 `docs/styles.md`；47 张风格卡 + 12 张趋势卡，可搜索与按家族筛选。预览是代码生成的风格卡，不搬运上游演示图。

## 横竖双格式

- 横屏 1920×1080：主片，2–3 分钟（120–180 秒），七场配方。
- 竖屏 1080×1920：单点衍生，15–30 秒，五场配方。
- 引擎通过 `meta.width/height` 支持任意画幅；`theme.ts` 的 `W/H` 必须同步（`apply_style.py` 会改），否则 HUD/字幕会落到画外。
- 竖屏场景必须按 1080 宽重新布局，不能缩放横屏场景。

## 确定性与性能

- 动画是帧号的纯函数；随机用 `random(seed)` / `hash`；无 `Math.random`、无 CSS transition、无网络请求。
- 字体从 `node_modules` 加载，`build.py` 收集全片字形，避免 CJK 分片漏字。
- 渲染默认 3 个并发标签；大面积 blur / drop-shadow 会拖慢，光晕用径向渐变。
- 浏览器：优先 Remotion 自带 headless shell；缺失时自动回退本机 Chrome/Edge（省 150 MB 下载）。

## 已知限制

1. Agent 听不到声音：混音电平与听感需要用户确认；QC 只能检查密度/峰值/时长。
2. 竖屏只提供规格与主题同步，没有预置竖屏场景；每期需重写 5–6 场。
3. 47 款风格中只有 1 款带可执行主题；其余按 `STYLE.md` 实现，质量取决于 agent 的场景设计。趋势别名不改变这一点。
4. 首次安装约 600 MB；无网络时无法拉取 npm 依赖。
5. 事实准确性依赖来源表与人工复核；`sources.md` 是底线，不是证明。

## 扩展点

- **加风格**：`styles/<key>/STYLE.md` + 可选 `overrides/`；登记 `catalog.json` / `curated.json`，再跑 `build_style_gallery.py`。
- **加趋势别名**：在 `trends.json` 加 `key / label / maps_to / keywords / preview`；不需要新目录。
- **加格式**：`formats/<name>.md` + `meta.width/height`；场景按新画幅重写。
- **加声音**：`scripts/sfx.py` 的合成音表 / `assets/sfx/` 的 CC0 采样；事件里用 alias。
- **加检查**：`scripts/qc*.py` 读 `sync_checks.json` / `timeline.json`，失败返回非零。