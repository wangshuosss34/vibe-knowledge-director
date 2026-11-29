# 来源审计

记录"用了什么、改了什么、为什么不用"，避免把上游的默认素材或不可分发内容混进仓库。

## 已使用

| 来源 | 许可 | 使用方式 | 本地修改 |
|---|---|---|---|
| aliangSSS/aliang-knowledge-video | MIT | 引擎、工具链、部分参考文档、示例片 | 新增风格 / 静音 / SFX 门禁 / 图鉴脚本；静音混音；浏览器回退；移除默认 BGM；`--style` |
| andyhuo520/vibe-knowledge | MIT | 44 款风格 catalog + 规格 | 重写为本地 `STYLE.md` 结构；新增 house、`morph`、`render3d` 与 12 趋势别名 |
| xiazhuo123456789/vibe-knowledge-video | MIT | 仅方法论参考 | 未复制代码/文档 |

## 明确未使用

| 内容 | 原因 |
|---|---|
| aliang 的 `assets/bgm/default.mp3` | 不属于 MIT 许可；仓库不附带商业音乐 |
| aliang 的 `node_modules`、`.cache`、示例渲染 | 体积/环境相关，不入库 |
| xiazhuo 的 `docs/original-analysis/` | 上游标注仅学习；不复制 |
| 上游 `styles/*/still.jpg`、`style-wall.jpg`、海报 | 作者演示素材，不在 MIT 代码/文档授权内；只外链 |
| 上游 Release 的风格合集 / 样片视频 | 作者演示素材，体积大且不可再分发 |
| 任何网上抓取的视频/音频/图片 | 版权与来源不可控 |
| 商业字体 | 只用 OFL 的 Noto Serif SC / Lora |

## 代码来源核对

- `scripts/` 的构建/分析/混音/渲染链路来自 aliang，保留 MIT 头注与 `NOTICE.md` 致谢。
- 本仓库新增：`apply_style.py`、`recommend_style.py`、`silence.py`、`qc_sfx.py`、`analyze_reference.py`、`build_style_gallery.py`、`gallery_content.py`；`references/audio-study.md`、`docs/REPORT.md`；`new_project.py` 的 `--style`/styles 复制；`mix.py` 的静音/参考 BGM 分支与 `bgmExport` 策略；`events.py` 的 `silence` 事件；`sfx.py` 的 `rustle` 音型与出处注记；`stills.mjs`/`render.py` 的浏览器回退；`prepare_bgm.py` 的无默认 BGM 提示。
- `template/` 来自 aliang；仅改 `package.json`（包名、显式声明 bundler/renderer）。
- `styles/blackgold-chronicle/overrides/` 为本项目原创（配色/版式取自作者此前的《练习的形状》《遗忘的形状》，未复制第三方模板）。
- `styles/morph/`、`styles/render3d/`、`styles/trends.json` 与 `styles/README.md` 为本项目新增。
- `docs/styles.html`、`docs/styles.md`、`docs/style-wall.jpg` 由 `scripts/build_style_gallery.py` 从本地 `STYLE.md` 生成；不使用上游演示图。

## 素材核对

- `assets/sfx/`：Kenney Impact/Interface/Sci-Fi，CC0；280 个文件，文件名保持原 alias。
- 字体：`@fontsource` 包随 npm 安装，OFL；渲染时本地加载。
- 示例/预览图：本项目渲染输出；不含音频。

## 分发清单

发布后核对（仓库已公开）：

- [x] 仓库无 `node_modules/`、`.cache/`、`out/*.mp4`、`analysis/bgm.wav`
- [x] 无用户 BGM 文件
- [x] `NOTICE.md` 与各上游 LICENSE 一致
- [x] `styles/` 内无上游未授权图片 / 样片
- [x] `docs/style-wall.jpg` 是本地生成，不是上游 style wall
- [x] 示例 `examples/murphys-law/` 保留 aliang 的 MIT 归属（见其 README）