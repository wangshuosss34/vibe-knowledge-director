# 风格库

**47 款规格，先选一种看世界的方法。** 其中 44 款整理自 [andyhuo520/vibe-knowledge](https://github.com/andyhuo520/vibe-knowledge)，`blackgold-chronicle` 是本 skill 的 house style，`morph` 与 `render3d` 为补齐剪映趋势新增。

- 常用 11 款：见 [docs/styles.md](../docs/styles.md#常用-11) 与 `curated.json`
- 剪映热门 12 款：别名层，映射到已有规格，不复制 12 套新皮
- 可执行主题：只有 `blackgold-chronicle/overrides/`；其余按 `STYLE.md` 在项目里实现

## 怎么选

```bash
# 按主题找最近的一款（47 款 + 12 趋势一起打分）
python scripts/recommend_style.py "为什么越努力越焦虑"

# 看全部风格 / 常用 / 剪映趋势
python scripts/recommend_style.py --list

# 在项目里落地，写进 storyboard 的 meta.style
python scripts/apply_style.py trend-glass --project ./my-film
python scripts/apply_style.py 玻璃拟态 --project ./my-film
```

`apply_style.py` 会解析中文名、英文名、趋势 key 和常见别名；趋势会同时写入 `meta.trend` 与 `meta.trendLabel`，渲染时仍按底层规格执行。

## 剪映 12 趋势

| 趋势 | key | 底层规格 |
|---|---|---|
| 逐帧手绘 | `trend-handdrawn` | `sketch` |
| 等轴 2.5D | `trend-isometric` | `isometric` |
| 扁平矢量 | `trend-flat` | `memphis` |
| 线条动画 | `trend-line` | `darkgold` |
| 3D 渲染 | `trend-3d` | `render3d` |
| 形变动画 | `trend-morph` | `morph` |
| 贴纸风科普 | `trend-sticker` | `collage` |
| 赛博朋克 HUD | `trend-hud` | `neon` |
| 拼贴剪贴 | `trend-collage` | `ransom` |
| 弥散渐变 / 玻璃拟态 | `trend-glass` | `aurora` |
| 几何构成 / 包豪斯 | `trend-bauhaus` | `constructivist` |
| 复古 Synthwave | `trend-synthwave` | `vapor` |

趋势只改「用户怎么说」，不改规格本身。底层规格仍是唯一执行依据，避免同一视觉维护两份。

## 文件

| 文件 | 作用 |
|---|---|
| `catalog.json` | 46 条目录：key / 名称 / 分类 / 家族 / 适用 / 关键词 / 档位 / 模板 |
| `curated.json` | house 指向与常用 11 的展示顺序、推荐理由 |
| `trends.json` | 12 个剪映趋势别名：中文名、映射、关键词、预览类型 |
| `<key>/STYLE.md` | 单款规格：配色、字体、动态、镜头语法、声音、标志镜头、不能改 |
| `<key>/overrides/` | 可执行主题（目前仅 house）：组件与 token |

`catalog.json` 不含 house；画廊与列表会把 house 插到最前面，所以最终是 **46 + 1 = 47**。

## 规格怎么读

每份 `STYLE.md` 都按同一顺序回答：

1. **一句话 / 适合**：什么时候选它
2. **配色逻辑 / 字体 / 材质**：画面性格
3. **动态 / 镜头语法 / 声音**：怎么动、怎么切、什么时候出声
4. **标志镜头**：至少一个只属于它的镜头
5. **不能改 / 放心改**：守住识别点，别把风格做成滤镜
6. **上游演示**：作者风格图与样片源码的外链

写场景时先实现「标志镜头」，再补常规版式；否则 47 款会退化成同一种排版换颜色。

## 图鉴

- 网页：[docs/styles.html](../docs/styles.html)（47 张风格卡 + 12 张趋势卡，可搜索 / 筛选 / 看规格）
- Markdown：[docs/styles.md](../docs/styles.md)
- 风格墙：[docs/style-wall.jpg](../docs/style-wall.jpg)

重新生成：

```bash
python scripts/build_style_gallery.py          # 写 HTML + Markdown
python scripts/build_style_gallery.py --check  # 校验数量与配色
```

## 许可与素材

上游 44 款的 `still.jpg`、样片视频和 style wall 属于**作者演示素材**，不在本仓库分发；规格文本按本项目结构重写，演示素材只给外链。上游代码与文档为 MIT，详见根目录 `NOTICE.md`。

本仓库新增的 `morph`、`render3d` 规格与 house 主题随本项目以 MIT 发布。`assets/sfx/` 为 CC0（Kenney），字体为 OFL；不含任何商业音乐。