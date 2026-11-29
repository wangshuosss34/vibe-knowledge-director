# 示例：遗忘的形状 · 24 秒竖屏

这是 `formats/vertical-beat.md` 的可执行样片：**1080×1920 / 30fps / 24 秒 / 5 场 / 4 条字幕 / 3 个拟音**。它只讲横屏样片里的一个点——20 分钟忘掉 42%——不是把 25 秒横屏裁成竖屏。

可以学的是：

- **五场配方**：钩子（42%）→ 设定（无意义音节）→ 转折（保留率曲线）→ 爆点（间隔重复）→ 收束（跟它约时间）。
- **竖屏坐标**：所有位置按 1080 宽写；顶部 180px、底部 220px、右侧 120px 不放关键内容；字幕由全局字幕轨落在 y≈1600。
- **一屏一个主体**：每场只有一个大数字、一组卡片或一条曲线，没有堆信息。
- **拟音克制**：前 10 秒完全留白给 BGM/画面；曲线前两个点 + 揭晓印章共 3 个音效，`bgm-led` 档 PASS。
- **同一套 chrome**：`FilmChrome` / `GoldText` 与横屏样片共用；竖屏头部在场景文件里单独写，避免横屏的 110px 左边距在 1080 宽上太挤。

## 跑起来

```bash
# 先设一次 skill 目录（按你的安装位置改）
SKILL=~/.qoder/skills/vibe-knowledge-director
# Claude Code: SKILL=~/.claude/skills/vibe-knowledge-director
# Codex:       SKILL=~/.codex/skills/vibe-knowledge-director

python "$SKILL/scripts/new_project.py" ./forgetting-vertical --style blackgold-chronicle --venv
cd forgetting-vertical
cp "$SKILL"/examples/blackgold-vertical/src/scenes/* src/scenes/
cp "$SKILL"/examples/blackgold-vertical/storyboard.json ./storyboard.json
python tools/apply_style.py blackgold-chronicle   # 把 theme.ts 的 W/H 同步成 1080/1920
python tools/silence.py --seconds 24 --bpm 90     # 没有 BGM 时；有 BGM 用 prepare_bgm.py --target 24
python tools/build.py
python tools/preview.py --scenes
python tools/render.py
python tools/qc_sfx.py
```

有 BGM 时用 `tools/prepare_bgm.py <你的音乐> --target 24`。**成片默认不混入 BGM**；画面卡在拍点上，发布时再加平台音乐。换一首曲子后 `analysis/beats.json` 的 `hits` 会变，按新的 `reveal` / `end` 重新挂锚点，不要直接套这份 storyboard。

## 数据口径

艾宾浩斯 1885 年自身实验的保留率约 58%（20 分钟）、44%（1 小时）、33%（1 天）；“20 分钟忘掉 42%”是同一组数字的补数。竖屏只保留这一组数字，不引入新事实。