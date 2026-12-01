# 更新日志

本项目按语义化版本发布；每个版本对应一个 GitHub tag 与 Release。详细验证记录见 [`docs/REPORT.md`](docs/REPORT.md)。

## 未发布

- 分镜审阅表固定为位置、字幕、画面设计、动效与转场感觉、关键音效五列，支持按可见动作细分，保留手写分镜。
- 增加针对动作重量、错落节奏、图形生长、背景呼吸和视觉比喻的动效验收，并要求检查开场与核心机制的实际速度短样。
- 制作时自动为关键动作匹配拟音。硬切可配置落点音效，`qc_audibility.py` 支持用参考 BGM 模拟混听并标出掩蔽风险。
- 支持承接用户提供的脚本与分镜，补充动态讲解和配音效的写法。

- 横屏主片推荐时长从 100–150 秒调整为 2–3 分钟（120–180 秒），对齐抖音「Vibe 知识大赏」参考片体量；仍支持用户自定时长。
- README 改为“安装一次，然后对 Agent 说一句话”：建项目、定节奏、查证、分镜、渲染都由 Agent 完成，用户只确认分镜；手动建项目 / 卡点 / 构建命令移到可选附录，并说明“建项目”不是重复安装、“定节奏”是生成拍点表而非检查 BGM。英文 README 同步相同结构，并补全 Claude Code / Codex 的安装路径。
- BGM 默认取连续原曲片段，记录开始与结束时间。可用 `--mode splice` 显式启用小节线剪接。
- 关键机制镜头先写可观察的证据，再做短样。增加锚点五帧拼图，区分时间线计算与画面实际落点。
- 渲染优先用 Remotion 管理的 Chrome Headless Shell，缺失时自动回退本机 Chrome/Edge，首次运行不再卡在下载；`--frames` 单独写出短样，保留完整成片。
- BGM 连续选段被截掉超过 20% 或起点非 0 时，`prepare_bgm.py` 给出警告；发布时平台音乐需裁掉同一开头。

## 仓库迁移 — 2026-11-29

- GitHub 用户名迁移到 `@wangshuosss34`；`README.md`、`README.en.md`、`docs/REPORT.md` 与两个 Release 说明中的仓库链接已同步。
- 提交身份改为 `wangshuosss34 <wangshuosss34@users.noreply.github.com>`；`LICENSE` 版权署名改为 `Vibe Knowledge Director contributors`。
- 旧用户名仍存在于历史 commit 与旧 tag 的源码快照中；当前 `main` 与 Release 说明已不再包含旧链接。

## v1.1.0 — 2026-11-29

**一句话：从“能出片”到“知道为什么这样拍”。**

### 新增

- [`references/camera.md`](references/camera.md)：12 个镜头模式（微距证据、桌面俯拍、剖面推进、拉远揭晓、横向扫描、定帧硬切等），每个写明用途、画面做法、`cam` 配方、时长、落点和失败模式；附横屏 7 场 / 竖屏 5 场选镜表、转场配对规则、参考图用法。
- [`references/copy.md`](references/copy.md)：字幕文体。横屏 ≤22 字、竖屏 ≤12 字，五种句式，填充词删除清单，数字纪律，强调克制，画面字与字幕的分工，五组改写例子。
- [`examples/blackgold-vertical/`](examples/blackgold-vertical/)：可执行的 1080×1920 竖屏样片，24 秒 / 30fps / 5 场 / 4 条字幕 / 3 个拟音；含 `storyboard.json`、场景源码与说明。
- 分镜后默认停一次：先给创意方案摘要和分镜表，用户确认后再写场景；说“直接做”可跳过。
- `build.py` 支持 `meta.maxZh`，竖屏字幕按 ≤12 字强制检查。

### 改进

- `SKILL.md` 第 4 步读 `copy.md`，第 5 步先按 `camera.md` 选镜头再写组件；规则 6 指向字幕文体文档。
- `references/qc.md` 增加两项人工检查：镜头选得对不对、字幕读不读得懂。
- README 重写为中文优先，补 `README.en.md`、更新日志入口、Roadmap 状态与架构树。
- Python 版本说明统一为 3.10+（`apply_style.py` 使用 `str | None` 语法）。

### 明确不改动

- 横屏 16:9 仍是主格式；竖屏是可选衍生，不是每期必做。
- 默认成片仍只含音效，BGM 只做拍点分析；要带 BGM 必须显式 `meta.bgmExport="include"` 或 `--with-bgm`。
- 47 款风格数量与剪映 12 趋势别名层不变。
- `blackgold-chronicle` 仍是唯一带可执行 `overrides/` 的 house 风格。

### 验证

- 竖屏样片：`build.py` 0 警告（10 个卡点事件，偏差 >1 帧 0 个）；`qc_sfx.py` PASS（8 个/分钟，任意 10 秒最多 3 个）；`typecheck` 通过；`render.py` 产出 `final.mp4`（30.3 MB）与 `debug.mp4`（7.9 MB）；`qc.py` 七项全 PASS（峰值 −12.94 dBFS）。
- 本版文档改动未触及 Remotion 引擎，横屏示例无需迁移。

### 升级

```bash
git pull
```

已有项目不用改 `storyboard.json`；新项目按 `SKILL.md` 第 2 步重建即可。

## v1.0.0 — 2026-11-29

首个公开版本。

- 横屏 1920×1080 / 30fps / 100–150 秒主片；无旁白，中文字幕烧录。
- 47 款风格规格：44 套上游 + 黑金编年 house + 形变 / 3D 两款；剪映 12 趋势作为别名层。
- 参考 BGM 只分析 BPM / 拍点 / downbeat / drop；默认成片静音，发布时加平台音乐。
- BGM 为主、拟音可选：默认 `bgm-led` 0–15 个/分钟，任意 10 秒 ≤4，0 个也合法。
- A/B/C 三档卡点；`silence` 事件在关键句做 1–3 次留白硬切。
- Remotion 渲染、Chrome/Edge 浏览器回退、QC 与响度检查。
- 280 个 Kenney CC0 拟音；MIT 许可，上游归属见 `NOTICE.md`。