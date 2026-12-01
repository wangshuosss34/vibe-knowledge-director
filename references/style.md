# 风格系统

风格分两层：**系列品牌**（每支片子都一样，观众一眼认出）和**风格包**（这一支的性格）。品牌不随风格变；风格包决定配色、字体、版式、动效与转场语法。

## 品牌（固定）

- **暗底**：画面平均亮度低，光才亮得起来。底色跟着风格包，但都偏暗。
- **信息型画面**：一屏一个主体，主体够大，有前后层次，永远在轻微运动。
- **中文字幕在底部**：全局字幕轨，细衬线，中文 ≤ 22 字，不写英文行；关键词可用 `hl` 换色（默认金，最多 2 个强调色）；画面内容不进入字幕安全区（横屏 y > 810，竖屏见 formats/）。
- **强调色 ≤ 2 种 / 屏**；全片只有一处“全彩”留给反转。
- **只有被强调的东西发光**；其余用细线、低透明度、留白。
- **卡点**：场景切在 downbeat，主事件落在 drop/强拍；字幕按阅读速度，不卡拍。
- **BGM 为主，关键拟音可闻**：用声音表现材质、重量、揭晓与重大转场。留白支持阅读和节奏。
- **确定性**：动画是帧号的纯函数；随机用 `random(seed)` / 固定 hash，禁止 `Math.random` 与 CSS transition。

## 风格包在哪

```
styles/
├── catalog.json          46 条目录（44 上游 + morph / render3d）：key / 名称 / 分类 / 家族 / 适用 / 关键词 / 档位
├── curated.json          默认风格 + 11 款澄清候选池
├── trends.json           剪映 12 趋势别名：中文名 / 映射 / 关键词 / 预览
├── <key>/STYLE.md        完整规格：配色、字体、版式、动效、转场、场景配方、例外
└── <key>/overrides/      可执行主题（目前只有 blackgold-chronicle）：直接覆盖 src/lib/theme.ts 等
```

44 款来自 [andyhuo520/vibe-knowledge](https://github.com/andyhuo520/vibe-knowledge) 的风格库（MIT），逐条整理为本地规格；`blackgold-chronicle` 是本 skill 的 house style，带可执行主题与 chrome 组件；`morph` 与 `render3d` 为补齐剪映趋势新增。**最终 47 款 = 46 条目录 + house**。

### 常用 11 款（澄清候选池，不整张展示）

| key | 名称 | 适合 |
|---|---|---|
| `blackgold-chronicle` | 黑金编年（默认） | 科学史、机制、人物决策；庄重可信 |
| `darkgold` | 暗金线描 | 痛点、原理、自我代入；发光线稿 + 贯穿道具 |
| `starfield` | 星空光点 | 抽象概念、数学、宇宙；一颗光点贯穿全片 |
| `investigation` | 视觉调查 | 史料、辟谣、事件复盘；原文 + 红圈 + 时间线 |
| `editorial` | 杂志编辑 | 人文长文、思想史；版面本身讲故事 |
| `swiss` | 瑞士网格动态字 | 数据、观点、对比；大字就是画面 |
| `blueprint` | 蓝图专利图 | 技术史、结构原理；构造线 → 物体线 → 尺寸线 |
| `chalk` | 粉笔黑板 | 公式、教学、推导；板书逐步累积 |
| `gufeng` | 古风 | 历史事件、两难选择；剪影 + 朱印 + 金色数字 |
| `minimal` | 留白极简 | 一个概念讲透；一屏一个字 |
| `cards` | 卡牌对战 | 商业、博弈、力量对比；数值对撞 |

其余 36 款用 `python tools/recommend_style.py --list` 查看。

### 剪映 12 趋势（别名层）

| 趋势 | key | → 底层 |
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

趋势只解决“用户怎么说”，不复制规格。`apply_style.py` 会解析中文名、`trend-*` 和常见别名，写入 `meta.trend` / `meta.trendLabel`，渲染仍按底层 `STYLE.md` 执行。

## 怎么选

1. **用户点名**：直接用该 key；不存在时给最接近的 4 个（加工具自带「其他」共 5 个，`recommend_style.py` 会算）。
2. **用户描述了一种风格**（“像老式学术期刊”“像粉笔课堂”“想要暗金质感”）：先 `python tools/recommend_style.py "描述 关键词"`，取 top 1 为底，读它的 `STYLE.md`；只把用户描述与规格不同的部分改掉，不要从零发明。
3. **用户没意见**：用 `curated.json` 的 house（`blackgold-chronicle`）；澄清卡给黑金 + 3 个按主题推荐的候选 + 工具自带「其他」，不要直接丢 11 款整张表。

推荐器按名称、英文名、key、关键词、fit、tone、分类加权打分；它只负责“缩小到 3 个”，最终由人或内容决定。

## 应用风格

```bash
python tools/apply_style.py --list                       # 常用 11 + 趋势 12
python tools/apply_style.py blackgold-chronicle          # 装主题 + 写 meta.style
python tools/apply_style.py starfield                    # 只有规格：打印 / 写入 notes/style.md
```

- 有 `overrides/` 的风格会把文件覆盖进 `src/`（例如 `src/lib/theme.ts`、`src/film/chrome.tsx`），并把 key 写进 `storyboard.json` 的 `meta.style`。
- 只有 `STYLE.md` 的风格：读规格，用模板组件（`Kinetic`、`DrawPath`、`FormulaCard`…）实现；把关键设计写进 `notes/style.md`，保证后续场景一致。
- 趋势别名同样走这条路径；`meta.trend` 只用于记录用户说法，不参与渲染分支。
- 选风格前可打开 `docs/styles.html` 看 47 张卡（配色、字体、动态、标志镜头）；它由 `scripts/build_style_gallery.py` 从 `STYLE.md` 生成，不依赖上游图片。
- 重跑 `new_project.py` 会刷新模板，之后**再 apply 一次**。

## House style：blackgold-chronicle

一句话：**深夜展厅里的证据墙**。近黑底、金色细线、宋体、年份 / 作品 / 朱印组成的编年史页眉；每场一个证据、一个数字、一个转折。

- 配色：底 `#0b0a08`，暖金 `#d4af37`，亮金 `#f5d576`，旧纸 `#efe6cf`，朱红 `#a8322a`。
- 字体：Noto Serif SC（中文）、Lora（英文/数字）。
- 版式：年份 92px 左上（x=110, y=108）；主句 80px 约 40% 高度；页眉右上作品名 + 朱印；底部回纹边框；字幕在 918px。
- Chrome 组件在 `src/film/chrome.tsx`：`FilmChrome`（粉尘 + 暗角 + 颗粒 + 回纹框）、`ChronicleHeader`（年份/人物/作品/朱印）、`Caption`（场景内引文）、`GoldText`（逐字金色标题）。
- 场景配方（7 场）：冷开场 → 证据墙 → 误解 → 转折 → 机制 → 证据 → 收束。完整说明见 `styles/blackgold-chronicle/STYLE.md`。

## 画面标准（每一帧）

1. 一屏一个主体，主体占宽 35% 以上；不要小图标居中 + 大片空黑。
2. 至少两层（背景空间 + 主体，或主体 + 前景细节）。
3. 永远在动：drift、呼吸、漂移、闪烁、粒子；没有完全静止的帧。
4. 一组东西错开出场（stagger），有方向和力度。
5. 画具体的物体/界面/档案，不要抽象圆点代表一切。
6. 文字不出画、不叠字、不压字幕；每屏强调色 ≤ 2；中文是细宋体。
7. 竖屏：中心 1080×1420 是主内容区，上下各留 170/200 给平台 UI 和自己的标题条。

## 组件与实现

模板引擎与组件见 `references/components.md`；场景写法参考 `examples/murphys-law/`（只学技巧，不套结构）。风格包里的 `STYLE.md` 可能提到上游组件名，落到本引擎时用等价组件实现，不要为了名字去重写引擎。