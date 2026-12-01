# storyboard.json

全片唯一的真相来源。`tools/build.py` 把它和 `analysis/beats.json` 编译成帧级时间线 `src/data/timeline.json` 和混音 `public/audio/mix.wav`。构建也会输出 `storyboard.md`，固定五列为「位置｜字幕｜画面设计｜动效与转场感觉｜关键音效」。画面写物体、构图和可见证据，动效写先后、力度和镜头衔接，音效写材料和触点。表内每格用纯 Markdown 单行。已有手写 `storyboard.md` 时另写到 `out/storyboard.timeline.md`。需要保留成片上的指定秒数时，用场景 `anchor` 或事件 `at` 明确时间。完整示例：`<skill>/examples/murphys-law/storyboard.json`（结构只属于墨菲定律，看写法即可）。

```jsonc
{
  "meta": { "topic": "…", "insight": "…", "title": "…", "subtitle": "…", "en": "…",
            "sfxGain": 0,                 // 全部音效整体增减（dB）
            "style": "blackgold-chronicle", // 底层风格 key；apply_style.py 写入
            "trend": "trend-glass",        // 可选：剪映趋势说法，仅记录，不参与渲染分支
            "trendLabel": "弥散渐变 / 玻璃拟态",
            "bgmExport": "silent",        // 默认：参考 BGM 只卡点不混入；"include" = mp4 里带 BGM
            "autoDuck": true,             // 仅 include 时生效：重击自动压低 BGM 3 dB
            "sfxProfile": "bgm-led",      // 音效密度：bgm-led（默认，0–15/min，≤4/10s）/ standard / dense
            "maxZh": 22,                  // 单条字幕汉字/数字 token 上限；竖屏建议 12
            "bg": { "center": "#0b0a09", "edge": "#020202", "stars": 60, "grain": 0.6 } },  // 或 false：World 自己画底
  "scenes": [ { "id": "…", "type": "…", "in": "pan", "cam": {…}, "props": {…}, "subs": […], "events": […] }, … ]
}
```

**`bgmExport`**：`"silent"`（默认）导出只有音效的成片，发布时加平台音乐；`"include"` 把 `analysis/bgm.wav` 混入。命令行 `build.py --with-bgm` / `--no-bgm` 可临时覆盖。

**`style` / `trend`**：`style` 是实际执行的底层规格，由 `tools/apply_style.py` 写入；`trend` 只是用户说过的剪映趋势（如 `trend-glass`），用于备注与回看，渲染不看它。不要手写趋势名代替 `style`。

**`sfxProfile`**：音效密度档位，`bgm-led`（默认，BGM 为主、突出关键拟音：0–15 个/分钟，任意 10 秒 ≤4）、`standard`（8–30/分钟，≤8/10s）、`dense`（真正的混剪，≤45/分钟，≤12/10s）。`tools/qc_sfx.py` 读取它；命令行 `--profile` 可临时覆盖。有声版优先覆盖主动作，普通字幕和陪衬可留白。

## scene

| 字段 | 说明 |
|---|---|
| `id` / `type` | 唯一短名 / `src/scenes/index.ts` 里注册的组件名（省略 = 同 id） |
| `anchor` | `"title"` `"reveal"` `"twist"` `"end"`（beats.json 的 hits）或秒数：场景**开始**钉在这个音乐点上 |
| `anchorOffset` | 秒。负数 = 提前开始（揭晓前留几秒铺垫，主事件用 `"at": "@reveal"` 落在 drop 上） |
| `minSec` / `lead` / `tail` | 最短时长 / 第一条字幕前留白（默认 0.8）/ 最后一条后留白（默认 1.0） |
| `in` | 进场转场，见下表。默认：有 anchor 的 = `cut`，其余 = `fade` |
| `cam` / `camTo` | 世界镜头 `{x, y, z}`（见 components.md 的 World）。不写就继承上一场的 `cam`。`camTo` = 场景结束时的镜头 |
| `drift` | 没写 `camTo` 时镜头慢推的比例，默认 0.02；0 = 不动 |
| `fadeIn` / `fadeOut` | 额外淡入淡出（秒），默认 0；最后一场默认 fadeOut 1.2 |
| `direction` | 可选导演说明，出现在审阅表。填写 `purpose` 本镜作用、`visual` 主体、`action` 动作、`evidence` 画面证据、`handoff` 镜头衔接、`sound` 声音意图。关键镜头按需填写。 |
| `props` | 原样传给组件（`useScene().props`）。**场景里显示的所有中文都放这里**（字体预加载要用） |
| `subs` | `[{ "zh", "hl"?, "hlColor"?, "at"?, "hold"?, "gap"? }]`。`hl` = 要换色的关键词数组（必须是 `zh` 的子串），`hlColor` = `gold`（默认）/ `red` / `cyan`；`at` = 相对场景开始的秒数 |

**字幕只出一行中文，不写英文行。** 要强调的词放进 `hl`，只给这条字幕生效；同一屏的强调色总数仍 ≤2。例：

```jsonc
{ "zh": "未走的路之所以完美，是因为它没有被生活磨过。", "hl": ["完美", "生活"], "hlColor": "gold" }
```

**时间怎么算**：字幕停留 = max(3.5, 中文字数 × 0.22 + 1.0) 秒；场景需要 = lead + 停留 + 间隔 + tail（或 minSec）。anchor 是固定点，其余场景按需要的时长分配，切点吸到 downbeat。

## 分镜怎么写进代码

例子用一个累积镜头。字幕先提出问题，观众跟着读数看完一轮，再在重拍停住读到结果。

```json
{
  "direction": {
    "purpose": "让观众看出进度来自同一规则反复执行",
    "visual": "主曲线、次数大字、固定横纵轴",
    "action": "同一个次数变量驱动光标、曲线末端和读数，最后停在第 100 次",
    "evidence": "累积轨迹与起点同屏，百分比和次数同步",
    "handoff": "曲线末端的亮点接成下一镜的圆点",
    "sound": "中间只留音乐，最终读数落定时响一次短钟声"
  },
  "events": [{"name": "finish", "at": "@reveal", "snap": "none", "sfx": "chime"}]
}
```

`direction` 写镜头意图。场景组件用 `props` 和 `ev()` 实现动作。`out/sync_checks.json` 里有可核对的事件记录，成片动作通过短样或锚点预览复核。

## 转场 `in`

`"pan"` 或 `{ "type", "dur", "align", "dir", "axis", "at", "bow", "sfx" }`

| type | 效果 | 默认时长 / 对齐 | 自动音效 |
|---|---|---|---|
| `cut` | 硬切（drop 上用） | — | — |
| `flash` | 硬切 + 2–3 帧暖白闪 | — | — |
| `fade` / `black` / `blur` | 交叉淡化 / 经过黑场 / 模糊交叉 | 0.5 / 0.8 / 0.6，居中 | — |
| `pan` | **镜头在 World 里飞到下一场的 `cam`**；`bow` 0–1 = 中途拉远多少 | 1.2，落在拍上 | swish（随方向声像） |
| `push` | 新画面把旧画面推出去（`dir` `axis`） | 0.7，落在拍上 | swish |
| `whip` | 极快甩镜 + 运动模糊 | 0.35 | swish |
| `zoom` | 冲进镜头：旧的放大飞过，新的从远处来（`at` 原点） | 0.6 | suck |
| `wipe` | 带金色光边的划变（`dir` `axis`） | 0.6 | swish |
| `iris` | 从一点圆形展开（`at`） | 0.8 | — |
| `rise` | 旧的上移淡出、新的从下面升起 | 0.6 | — |
| `glitch` | 抖动 + 色差，中点硬切 | 0.35，居中 | glitch |

"落在拍上" = 转场在场景开始那一帧（downbeat）完成。`"sfx": false` 关掉自动音效，`"sfx": "whoosh"` 或 `{type, gain, pan}` 换掉。硬切等无默认拟音的转场也支持显式 `in.sfx`，默认对齐切点。build 会提醒：pan 但两个镜头一样、转场比相邻场景的一半还长。

`direction.beats` 可选。用 `[{"at": 0, "visual": "…", "action": "…", "handoff": "…", "sound": "…"}]` 按本场相对秒数标记同一场的画面变化。它只影响审阅表。未写细分时，表格从第二条字幕起逐条拆分，同一画面可沿用。若要让回忆或阅读停顿单独成行，为该段补一个拍点和视听描述。

## event

场景里的命名时刻。组件用 `ev("name")` / `at("name")` 读，音效、闪白、震屏、压低 BGM 都挂在它上面，所以画面和声音永远同一帧。静音导出时 `duck` / `silence` 不产生听感，保留即可。

| 字段 | 说明 |
|---|---|
| `audioFocus` | `true` 表示这是必须听清的主动作。`qc_audibility.py` 优先检查这些事件。标在有拟音的事件上；转场拟音可在 `in.sfx` 对象上标 `audioFocus: true`。 |
| `at` | 数字 = 相对场景开始的秒数；或 `"start"` `"end"` `"sub1.in"` `"sub1.out"` `"@reveal"`（音乐锚点）/ 前面某个事件名；可接 `"+0.5"`（秒）或 `"-2b"`（拍）。例：`"end-2b"` `"steps+14b"` |
| `snap` | `beat`（默认）/ `half` / `quarter` / `downbeat` / `accent` / `none` |
| `repeat` | `{ "count": 10, "every": 0.5 }`：每 0.5 拍一次 → `ev().fs`，音效每次都响 |
| `roll` | `[1, 1, 0.5, 0.5, 0.25, 0.25]`：加速滚动，**落在 at 上** → `ev().ticks`，`ev().f` = 落点 |
| `sfx` / `tickSfx` | `"stamp"` 或 `{ "type", "gain", "pan", "variant", "offset", "note", "dur" }` 或数组（同时响 = 一个设计好的复合声） |
| `shake` | `true` / 像素幅度 / `{ "amp", "n" }`：从这一帧开始震屏 |
| `flash` | `true`（3 帧）或帧数：全屏暖白闪 |
| `duck` | `true` 或 `{ "pre", "post", "db" }`：BGM 在事件前压低（若曲子 drop 前已自带真空，一般不用） |
| `silence` | `true` 或 `{ "pre", "post", "db" }`：重拍前硬切 BGM（默认前 0.10s / 后 0.03s / −30dB），做“静寂-爆发”。全片 1–3 次，只给 A 级锚点；无 BGM 导出时靠重拍前留空实现 |

画面帧取 floor：画面最多比声音早不到 1 帧，永远不会晚。

## 音效

**真实拟音**（Kenney CC0，`tools/samples.py`，每个约 5 个变体，重复使用时自动轮换）：

| 材料 | alias |
|---|---|
| 重击 / 印章 | `stamp` `punch` `thud` `soft` `explosion` `boom_low` |
| 木 / 纸 / 板 | `knock` `wood` `plank` `tap` |
| 金属 / 玻璃 / 瓷 | `metal` `metal_light` `metal_heavy` `metal_sci` `clink` `glass` `shatter` `plate` `tin` `bell_hit` `pick` |
| 脚步 | `step` `step_wood` `step_soft` `step_grass` `step_snow` |
| 界面 / 电子 | `click` `select` `switch` `toggle` `ui_tick` `confirm` `error` `question` `glitch` `scratch` `scroll` `pluck` `drop` `bong` `open` `close` `maximize` `minimize` `back` `ui_glass` `computer` |
| 科幻 / 机械 | `thruster` `forcefield` `laser` `laser_big` `laser_retro` `door_open` `door_close` |

**合成**（按 BGM 调性的五声音阶）：`bell` `chime`（`note` = 级数，`"up"`/`"down"` + `base` 逐级上行）、`pop` `glide`（`note`→`to`）、`tick` `riser`（在事件处结束）、`hit`（低频 + 和弦长尾）、`sub`（纯低频）、`swish`（气流，转场）、`suck`（反向吸入，在事件处结束）、`noise` `whoosh` `rain`。

响度按"假定 BGM 在 −19.5 dBFS"校准；静音导出时混音器会自动给音效 +4 dB，给后期平台音乐留余量。单个用 `gain`（dB），整体用 `meta.sfxGain`（平台音乐太响时可 +2~+4）。`pan` -1（左）… 1（右），或 `[a, b]` 从 a 扫到 b。

**选声音的原则**：按画面里东西的材料选（纸 → scratch / tap，木 → knock，金属 → metal，按钮 → click），重要时刻叠两三层（`["stamp", {"type": "sub"}]`），同一时刻最多两个"不同的"声音。

## build_report 里的警告怎么修

| 警告 | 修法 |
|---|---|
| `A…B 需要 Xs 但只有 Ys` | 两个音乐锚点之间塞太多：删字幕、合并场景，或挪到下一个锚点之后 |
| `内容偏少` | 加字幕 / 场景，或给场景加 `minSec` |
| `字幕只停 Xs` / `超过 22 字` / `间隔只有 Xs` | 场景被挤 / 拆成两条 / 挪开 `at` |
| `有帧落在场景外` | repeat 的 count / every 太大，或 at 太靠后 |
| `被挪了 Xs` | 拍子网格和你想的不一样，改 `at` 或换 snap |
| `转场太长` / `pan 但两个镜头一样` | 缩短 `dur` / 给 cam 不同位置或改用 push |
| `0.1s 内有 3 个以上音效` | 删一个，或挪半拍 |
