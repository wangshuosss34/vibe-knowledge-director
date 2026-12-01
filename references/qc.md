# 自检

## 自动（`build.py` → `out/build_report.txt`，`qc.py` → `out/qc.txt`，`qc_sfx.py` → `out/sfx_report.txt`）

1. 卡拍事件的实际帧与目标拍点偏差 ≤ 1 帧（画面不晚于声音）
2. 字幕停留满足公式；中文 ≤ 22 字；不重叠、间隔够
3. 转场不过长；pan 的两个镜头不一样；同一时刻的音效不扎堆；限幅压得不多
4. **关键声效可闻且密度合适**：默认 `bgm-led` 任意 10 秒 ≤ 4 个（> 3 给 WARN）、0–15 个/分钟；`standard` ≤8/10s、8–30/分钟；`dense` ≤12/10s、≤45/分钟。留白按片长安排。同一时刻最多 2 种不同音效。加上参考音乐后，使用 `qc_audibility.py` 复查主落点
5. 成片尺寸 = `meta.width/height`（默认 1920×1080；竖屏 1080×1920）、30fps、h264 + aac、时长 = 参考音轨（±1 帧）、true peak ≤ -1 dBFS
6. **音频策略**：`bgmExport="silent"`（默认）时成片里不应听见原 BGM，只有音效；`include` 时 BGM 应可闻且被重击自动压低。交付说明里写清是哪一种

`[FAIL]` 必须修；`[warn]` 也都要处理，留着的在交付说明里写清楚为什么。`qc_sfx.py` 缺省读 `meta.sfxProfile`；命令行 `--profile bgm-led|standard|dense` 可覆盖。

**风格核对**：`storyboard.json` 的 `meta.style` 与 `notes/style.md` 一致；`theme.ts` 的 `W/H` 与 `meta.width/height` 一致（竖屏最容易错）；强调色 ≤ 2/屏；全彩只在反转。

## 人工（必须打开图看）

预览：`python tools/preview.py --scenes`（每场一帧），然后**专门抽这些帧**：
- 每个转场的中间（pan / zoom / wipe 一半的位置）：两个场景叠在一起时有没有错位、重影、露出黑底
- `python tools/preview.py --anchors` 输出每个音乐锚点前约 0.35 秒、前一帧、锚点帧、后一帧和后约 0.35 秒。中央 `*` 标的是计划锚点，检查实际动作首次可见的位置。自定义事件用帧号抽查。
- 每个场景的第一帧和最后一帧
- 字幕出现的帧（和画面元素撞没撞）

分镜构建只验证计划。用 `python tools/render.py --frames 340-450` 一类命令检查实际速度的短样，取开场钩子及核心机制或揭晓。先看最难讲清的一镜，遮住叙事字幕也应能追踪变化与证据。

逐张检查：

- [ ] **镜头选得对不对**：按 `camera.md` 对一遍场景角色——钩子是不是微距/数字，机制是不是剖面/线稿，揭晓是不是定帧；有没有整场都是"大字 + 淡入"。
- [ ] **字幕读不读得懂**：按 `copy.md` 读一遍——一条一个意思、没有填充词、数字和画面一致；改文案不改数据。
- [ ] **和别的片子像不像**：开场 / 标题 / 揭晓 / 反转 / 结尾 / 转场方式，有没有在复用示例片或以前的片子
- [ ] **主体够不够大**：有没有小图标居中、四周大片空黑的画面
- [ ] **层次**：有没有只有一层的画面
- [ ] **动作**：入场有加减速和收势吗？主体与反馈是否错落？线条是否沿方向发展？停留处是否有轻微背景呼吸？参见 `motion.md`
- [ ] 文字有没有出画、被裁、叠在别的东西上；同一个标签有没有出现两次
- [ ] 75% 高度以下有没有被画面压住；亮的画面上字幕能不能看清（不行就加底部暗渐变）
- [ ] 每屏强调色 ≤ 2 种；全彩只在反转
- [ ] 中文是不是细宋体（不是黑体 / 微软雅黑）
- [ ] 世界里的线 / 箭头有没有横穿卡片或文字
- [ ] 静态缩略图和场景动态版本交接时，有没有两份叠在一起

## debug.mp4（可选）

默认不渲染调试片。需要逐帧核对拍点时，加 `--debug` 重渲一版半尺寸 `out/debug.mp4`：右上角是帧号、最近拍点（±几帧）、当前场景、最近的 cue（刚触发时变黄）；拍点处闪圆点，downbeat 是大红点。拖着看：每个视觉动作都应该和圆点同时出现。

## 常见问题

| 现象 | 原因 / 修法 |
|---|---|
| 中文变成黑体 | 文字写死在 tsx 里没进 storyboard → 挪到 props |
| `No scene component "X"` / `has no event "y"` | 没注册 / storyboard 里没写这个事件（或用 `at("y", 秒)` 给默认值） |
| 角落标签跟着镜头飘走、出画 | 用 `<Meta>` 或 `<Hud>` 包起来 |
| pan 期间画面变黑 | World 的可见度要按"份额"算（pan 线性交接），不要用场景内容的不透明度 |
| 渲染报 Chrome out of memory | `python tools/render.py --concurrency 2`；减少大面积 blur / drop-shadow、上千个 DOM 元素（改用 canvas） |
| 首次渲染卡在下载 Chrome | 脚本会优先用已装的 Remotion Headless Shell，缺失时自动回退本机 Chrome/Edge。也可用 `VKV_BROWSER_FROM=<另一个 Remotion 项目>` 重跑 new_project，或用 `REMOTION_BROWSER_EXECUTABLE` 显式指定已有浏览器 |
| 并发升高后反而更慢 | 固定同一短样，优先用 Headless Shell，再分别测 `--concurrency 1` 和 `4`，结合实测决定整片并发 |
| 卡点"感觉"不对，但报告全过 | 事件挂错了拍：加 `--debug` 生成调试片，找到那一帧，改 `at` / `snap` |
| 音效太响 / 太轻 / 听不见 | 用 `qc_audibility.py` 定位落点。先换起音清楚或与音乐错开频段的素材，再调整单个 `gain`。整体都弱再调整 `meta.sfxGain`。在相同音乐电平复测 |
| 成片里意外有原曲 / 没有 BGM | 检查 `meta.bgmExport`：默认 `silent`；要带音乐用 `include` 或 `build.py --with-bgm` |
| 改了 skill 的引擎，项目里没生效 | `python <skill>/scripts/new_project.py <项目>` 刷新 tools 和 lib / components / Video.tsx（不动你的场景） |
