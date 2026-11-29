# 示例：遗忘的形状（25 秒技术样片）

README 顶部那段 GIF 就是它。这不是模板，而是一次真实构建的最小切片：3 个场景、3 条字幕、5 个卡拍事件、7 个音效，`qc` 全过。

可以学的是：

- **只做三个场景也成立**：冷开场（年份 + 朱印 + 手绘曲线）→ 证据墙（三行保留率逐个落下）→ 结论卡（一个词 + 一枚章）。60 秒以内的短片不需要七幕。
- **字幕不卡拍，事件卡拍**：`sub0.in` 只决定事件序列的起点；`s2 = s1+2b`、`s3 = s2+2b` 让数字严格落在小节线上，字幕本身按阅读速度停留。
- **音效按材料选**：曲线是笔画出来的 → `scratch`；三行证据像木牌/铜牌/重物 → `wood` `knock` `thud`；结论盖章 → `stamp + sub` 叠层 + `shake` + `flash`。
- **锚点**：`wall` 挂 `title`，`close` 挂 `reveal`；柱子位置来自 `analysis/beats.json`，不是写死的秒数。
- **组件复用，场景重写**：`Chronicle.tsx` 只组合 `FilmChrome` / `ChronicleHeader` / `GoldText` / `Caption` 这些房子组件；所有中文都从 `props` 进来（换主题只改 storyboard）。

跑起来（需要改锚点，不能直接 build）：

```bash
cp examples/blackgold-demo/src/scenes/* <project>/src/scenes/
# 合并 index.ts 的注册；project 已 apply_style blackgold-chronicle（提供 film/chrome.tsx）
cp examples/blackgold-demo/storyboard.json <project>/storyboard.json
cd <project> && python tools/prepare_bgm.py <你的音乐> --target 26   # 或 silence.py
# 打开 analysis/beats.json 的 hits，把 wall 的 anchor="title"、close 的 anchor="reveal"
# 视为"在这首歌里重新挂一次"；再 build / qc
```

样片用 114.84 BPM 的临时 BGM 只做卡点参考（title 7.6s / reveal 16.2s），音乐不随仓库分发，成片默认静音、只有音效；发布时再加平台音乐。**换任何一首曲子或静音网格，锚点秒数都会变**：直接套这份 storyboard 会报 anchor 顺序和 "内容需要 Xs 但只有 Ys" 的警告——这正是三层节奏在提醒你按新音乐重新排版，而不是写死秒数。要 mp4 里就带这首 BGM，设 `meta.bgmExport="include"`。

数据口径：艾宾浩斯 1885 年自身实验的保留率约 58%（20 分钟）、44%（1 小时）、33%（1 天）；"20 分钟忘掉 42%" 是同一组数字的补数。