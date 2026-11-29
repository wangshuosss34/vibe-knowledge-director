# 风格图鉴 · 47 款规格 + 12 个剪映趋势

> 44 套上游规格 + 黑金编年 + 形变 / 3D 两款补齐。12 个剪映热门是**别名层**，映射到已有规格，不复制 12 套新皮。

- 全部规格：**47**（黑金编年可直接 `apply_style.py`，其余按 STYLE.md 实现）
- 常用：**11**；剪映趋势：**12**；家族：**8**

## 常用 11

| # | 风格 | key | 家族 | 适合 | 一句话 |
|---|---|---|---|---|---|
| 00 | [黑金编年](../styles/blackgold-chronicle/STYLE.md) | `blackgold-chronicle` | 暗场概念 | 科学史 · 机制 · 人物决策 · 数据复盘 | 深夜展厅里的一块证据墙——黑绒底、金色细线、宋体大字、朱红印章；画面像从档案里被一页页翻出来。 |
| 03 | [暗金线描](../styles/darkgold/STYLE.md) | `darkgold` | 暗场概念 | 职场 · 心理 · 生活里的反常 · 痛点原理 | 炭黑底上琥珀色发光线条一笔笔画出场景和小人，像会发光的手账。 |
| 02 | [星空光点](../styles/starfield/STYLE.md) | `starfield` | 暗场概念 | 抽象概念 · 数学 · 信息 · 宇宙 | 深蓝黑星空里，一颗金色光点是全片主角，概念变了，光点跟着变形。 |
| 07 | [视觉调查](../styles/investigation/STYLE.md) | `investigation` | 剪辑与纪实 | 史料考证 · 事件复盘 · 辟谣 | 把史料原文、现场图、时间线摆在一起对照：划重点、画红圈、推近定格。 |
| 34 | [杂志编辑](../styles/editorial/STYLE.md) | `editorial` | 印刷与纸 | 人文 · 深度解读 · 原文引用 | 暖白纸、刊头细线、衬线大标题、两栏正文逐行排出、引语换成史记原文、斜体大数字。 |
| 13 | [瑞士网格动态字](../styles/swiss/STYLE.md) | `swiss` | 图解与设计 | 观点 · 数据 · 金句（字就是画面） | 米白底 12 栏网格，超大黑字压在栏线上，红色色块推拉；字在重音砸进来，退场比进场快。 |
| 11 | [蓝图专利图](../styles/blueprint/STYLE.md) | `blueprint` | 图解与设计 | 发明 · 古代机械 · 结构原理 | 普鲁士蓝方格纸上，先构造线、再物体线、最后尺寸线，标号、图框、红铅笔批注。 |
| 10 | [粉笔黑板](../styles/chalk/STYLE.md) | `chalk` | 图解与设计 | 公式 · 推导 · 物理 · 一步步讲清 | 墨绿黑板上粉笔一笔笔画出场景，字晚半拍写出来，圈重点、列算式，板书越积越多。 |
| 01 | [古风](../styles/gufeng/STYLE.md) | `gufeng` | 东方 | 历史事件 · 两难选择 · 古代制度 | 夜色赭黑的城门与人群剪影，朱红印章和金色数字，像翻开一本暗调的历史绘本。 |
| 21 | [留白极简](../styles/minimal/STYLE.md) | `minimal` | 东方 | 哲学 · 汉字 · 一个概念讲透 | 暖白纸上一笔墨圈，圈里一次只放一个字，底下一行小字，大片留白。 |
| 31 | [卡牌对战](../styles/cards/STYLE.md) | `cards` | 游戏 | 博弈 · 策略 · 力量对比 | 绿绒桌面上卡牌翻面打出：「赏金 10」攻击「怀疑」被弹开（MISS），打出「×5」后击碎怀疑翻出「信」。 |

## 剪映热门 12

说中文名、`trend-*` 或常见说法，`apply_style.py` 会自动映射到底层风格。

| 趋势 | key | → 底层 | 一句话 |
|---|---|---|---|
| 逐帧手绘 | `trend-handdrawn` | [手绘过程](../styles/sketch/STYLE.md) | 铅笔起稿、墨线描出、马克笔铺色，手和笔一路画给你看。 |
| 等轴 2.5D | `trend-isometric` | [等轴测剖面](../styles/isometric/STYLE.md) | 浅灰纸上的等轴测小城，只高亮正在讲的部件，最后零件真的动起来。 |
| 扁平矢量 | `trend-flat` | [孟菲斯波普](../styles/memphis/STYLE.md) | 纯色块、硬边、无渐变，几何形状直接拼出主体。 |
| 线条动画 | `trend-line` | [暗金线描](../styles/darkgold/STYLE.md) | 暗底上一根发光线，一笔画出机制、路径或因果关系。 |
| 3D 渲染 | `trend-3d` | [3D 渲染](../styles/render3d/STYLE.md) | 棚拍光下的真实材质物体，慢速环绕，字落在物体旁边。 |
| 形变动画 | `trend-morph` | [形变动画](../styles/morph/STYLE.md) | 一个形状连续变成下一个概念：圆 → 细胞 → 漏斗 → 人形，形变本身就是论证。 |
| 贴纸风科普 | `trend-sticker` | [半调拼贴](../styles/collage/STYLE.md) | 纸片、白边、投影、胶带，像把知识贴在手账上。 |
| 赛博朋克 HUD | `trend-hud` | [霓虹赛博](../styles/neon/STYLE.md) | 深底青紫、扫描线、环形仪表，信息像从未来界面里长出来。 |
| 拼贴剪贴 | `trend-collage` | [剪报拼字](../styles/ransom/STYLE.md) | 报纸剪字、半调网点、胶带、错位，像一页被剪过的档案。 |
| 弥散渐变 / 玻璃拟态 | `trend-glass` | [极光](../styles/aurora/STYLE.md) | 模糊光斑缓慢流动，毛玻璃卡片一层层浮上来，数值在卡上发光。 |
| 几何构成 / 包豪斯 | `trend-bauhaus` | [构成主义蒙太奇](../styles/constructivist/STYLE.md) | 红黄蓝、圆三角、网格与斜切，版式本身就是论证。 |
| 复古 Synthwave | `trend-synthwave` | [蒸汽波](../styles/vapor/STYLE.md) | 落日渐变、霓虹网格、铬金属字、VHS 扫描线。 |

## 全部 47 款

### 东方 · ORIENTAL

| # | 风格 | key | 档位 | 适合 | 配色 |
|---|---|---|---|---|---|
| 01 | [古风](../styles/gufeng/STYLE.md) | `gufeng` | 基础 | 历史事件 · 两难选择 · 古代制度 | `#140D0B` `#F3E6CC` `#D9472B` `#E2B45A` |
| 04 | [水墨纸本](../styles/paper/STYLE.md) | `paper` | 基础 | 诗词 · 文学 · 文化 · 一条主线 | `#f4eddc` `#2a2420` `#b23a2e` `#8f877a` |
| 16 | [敦煌壁画](../styles/dunhuang/STYLE.md) · 增强 | `dunhuang` | 增强 | 丝路 · 佛教史 · 中外交流 | `#8e2f1e` `#fff1b8` `#e3cfae` `#2f6b5e` |
| 17 | [青花](../styles/qinghua/STYLE.md) · 增强 | `qinghua` | 增强 | 器物 · 海上丝路 · 明清文化 | `#F7F6F1` `#1C3F94` `#8FB8E8` `#14264F` |
| 18 | [木刻](../styles/woodcut/STYLE.md) · 增强 | `woodcut` | 增强 | 变法 · 起义 · 硬核历史转折 | `#EFE6D2` `#141210` `#C8102E` |
| 21 | [留白极简](../styles/minimal/STYLE.md) | `minimal` | 基础 | 哲学 · 汉字 · 一个概念讲透 | `#F4F1EA` `#2A2622` `#6E675C` `#B23A2E` |
| 36 | [长卷](../styles/scroll/STYLE.md) · 增强 | `scroll` | 增强 | 一条时间线 · 城市生活 · 东亚史 | `#D8C8A4` `#9E2B1F` `#B0261C` |

### 暗场概念 · DARK CONCEPT

| # | 风格 | key | 档位 | 适合 | 配色 |
|---|---|---|---|---|---|
| 00 | [黑金编年](../styles/blackgold-chronicle/STYLE.md) · 可执行 | `blackgold-chronicle` | 基础 | 科学史 · 机制 · 人物决策 · 数据复盘 | `#0b0a08` `#efe6cf` `#d4af37` `#a8322a` |
| 02 | [星空光点](../styles/starfield/STYLE.md) | `starfield` | 基础 | 抽象概念 · 数学 · 信息 · 宇宙 | `#05070D` `#EEF0F6` `#F2C46D` `#8A90A3` |
| 03 | [暗金线描](../styles/darkgold/STYLE.md) | `darkgold` | 基础 | 职场 · 心理 · 生活里的反常 · 痛点原理 | `#0B0A08` `#F4EAD6` `#F0B44C` `#FF6A3D` |
| 15 | [深色数学](../styles/darkmath/STYLE.md) | `darkmath` | 基础 | 数学 · 统计 · AI（一个对象变成下一个） | `#0F1014` `#ECECEC` `#58C4DD` `#F4D35E` |
| 20 | [霓虹赛博](../styles/neon/STYLE.md) | `neon` | 基础 | 科技 · 互联网 · 未来 · 赛博文化 | `#05040B` `#FFF2FC` `#00F0FF` `#FF2BD6` |
| 32 | [发布会极简](../styles/keynote/STYLE.md) | `keynote` | 基础 | 科技发布 · 数字冲击 · 一句话结论 | `#f5f5f7` `#111114` `#f2a54a` `#e8603c` |
| 33 | [极光](../styles/aurora/STYLE.md) | `aurora` | 基础 | AI · 产品 · 未来趋势 | `#070B1E` `#2EE6D6` `#7B5CFF` `#FF5EAE` |
| 40 | [装饰艺术金线](../styles/deco/STYLE.md) | `deco` | 基础 | 奢侈品 · 金融史 · 20 年代 · 建筑 | `#0D0C0A` `#F7E39A` `#D4AF37` `#F3E2A9` |

### 游戏 · GAME

| # | 风格 | key | 档位 | 适合 | 配色 |
|---|---|---|---|---|---|
| 05 | [像素](../styles/pixel/STYLE.md) | `pixel` | 基础 | 考试题型 · 方法论 · 闯关 | `#0b1026` `#ffd23f` `#d9472b` `#f2c14e` |
| 30 | [RPG 对话框](../styles/rpg/STYLE.md) | `rpg` | 基础 | 两难选择 · 剧情推演 · 游戏化讲解 | `#141A46` `#F4F4F4` `#FFD84A` |
| 31 | [卡牌对战](../styles/cards/STYLE.md) | `cards` | 基础 | 博弈 · 策略 · 力量对比 | `#0F3B2E` `#FDF7E8` `#E9C46A` `#FF5A4E` |
| 38 | [田园像素](../styles/farm/STYLE.md) | `farm` | 基础 | 农业 · 生活经营 · 游戏化讲解（星露谷式） | `#6DB54A` `#4A2A12` `#5C3317` |

### 剪辑与纪实 · EDIT / DOC

| # | 风格 | key | 档位 | 适合 | 配色 |
|---|---|---|---|---|---|
| 06 | [字幕新闻](../styles/caption-news/STYLE.md) | `caption-news` | 基础 | 热点快讯 · 数据新闻 · 有反转的故事 | `#0b0b0c` `#ffffff` `#ffd600` `#e8202a` |
| 07 | [视觉调查](../styles/investigation/STYLE.md) | `investigation` | 基础 | 史料考证 · 事件复盘 · 辟谣 | `#101114` `#EFE6D0` `#FF3B30` |
| 22 | [复古桌面](../styles/desktop/STYLE.md) | `desktop` | 基础 | 电脑史 · 互联网往事 · 操作过程 | `#000000` `#FFFFFF` `#8A8A8A` `#3A3A3A` |
| 42 | [档案灯台](../styles/lighttable/STYLE.md) | `lighttable` | 基础 | 考古 · 文物 · 史料细读 | `#0A0D14` `#F4F9FF` `#DCEBFA` `#B98A50` |
| 43 | [电视新闻包装](../styles/tvnews/STYLE.md) | `tvnews` | 基础 | 热点 · 时事 · 事件播报（虚构台名） | `#06173A` `#FFFFFF` `#E8202A` `#0B3A7A` |

### 明亮流行 · BRIGHT POP

| # | 风格 | key | 档位 | 适合 | 配色 |
|---|---|---|---|---|---|
| 08 | [综艺花字](../styles/variety/STYLE.md) | `variety` | 基础 | 轻松科普 · 生活冷知识 · 年轻受众 | `#FFD23F` `#2B1B5A` `#FF3B5C` `#2D6BFF` |
| 09 | [孟菲斯波普](../styles/memphis/STYLE.md) | `memphis` | 基础 | 消费 · 潮流文化 · 设计史 | `#FFF4E0` `#111111` `#FF5D8F` `#2E86DE` |
| 26 | [手账涂鸦](../styles/journal/STYLE.md) | `journal` | 基础 | 学习方法 · 生活技巧 · 女性向 | `#FBF8F1` `#2B2B2B` `#2D5BD8` |
| 35 | [蒸汽波](../styles/vapor/STYLE.md) | `vapor` | 基础 | 80/90 年代 · 怀旧 · 互联网文化 | `#1A0B3D` `#FFB86B` `#FF6AD5` `#FF4FD8` |
| 39 | [黏土卡哇伊](../styles/clay/STYLE.md) | `clay` | 基础 | 儿童科普 · 萌宠 · 轻松冷知识 | `#FFD9E6` `#3B2430` `#E05A8A` |

### 图解与设计 · DIAGRAM

| # | 风格 | key | 档位 | 适合 | 配色 |
|---|---|---|---|---|---|
| 10 | [粉笔黑板](../styles/chalk/STYLE.md) | `chalk` | 基础 | 公式 · 推导 · 物理 · 一步步讲清 | `#1F4A42` `#EEECE3` `#F5D76E` `#F28B82` |
| 11 | [蓝图专利图](../styles/blueprint/STYLE.md) | `blueprint` | 基础 | 发明 · 古代机械 · 结构原理 | `#123F74` `#EAF2FF` `#FF6B5B` |
| 12 | [等轴测剖面](../styles/isometric/STYLE.md) | `isometric` | 基础 | 机制 · 流程 · 系统怎么运转 | `#EEF1F4` `#E12D39` |
| 13 | [瑞士网格动态字](../styles/swiss/STYLE.md) | `swiss` | 基础 | 观点 · 数据 · 金句（字就是画面） | `#f2f1ec` `#111111` `#e3001b` `#111111` |
| 24 | [地铁线路图](../styles/metro/STYLE.md) | `metro` | 基础 | 演化路线 · 阶段 · 一条时间线 | `#FAFAF7` `#1A1A1A` `#E4002B` |
| 25 | [象形统计](../styles/isotype/STYLE.md) | `isotype` | 基础 | 人口 · 数量对比 · 数据（数得出来） | `#EFE7D6` `#1F1B16` `#8F877A` `#C8352B` |
| 37 | [铜版博物](../styles/copper/STYLE.md) · 增强 | `copper` | 增强 | 动植物 · 博物学 · 器物与发明 | `#EFE6D2` `#3A2E22` `#7A1E14` |
| 44 | [手绘过程](../styles/sketch/STYLE.md) | `sketch` | 基础 | 讲原理 · 讲过程 · 一步步画给你看 | `#FBF8F2` `#23201C` `#D7392B` `#E46A4A` |
| 45 | [形变动画](../styles/morph/STYLE.md) · 新增 | `morph` | 基础 | 概念解释 · 过程 · 转化 · 对比 | `#0E1116` `#F2EFE6` `#5AD1C8` `#D95D4F` |

### 印刷与纸 · PRINT / PAPER

| # | 风格 | key | 档位 | 适合 | 配色 |
|---|---|---|---|---|---|
| 14 | [孔版印刷](../styles/riso/STYLE.md) | `riso` | 基础 | 文化 · 艺术 · 小众冷知识 | `#F4EFE4` `#0078BF` `#FF48B0` |
| 19 | [半调拼贴](../styles/collage/STYLE.md) · 增强 | `collage` | 增强 | 社会 · 经济 · 历史机制（Vox 式） | `#E9A85A` `#1D1A16` |
| 23 | [剪报拼字](../styles/ransom/STYLE.md) | `ransom` | 基础 | 悬案 · 爆料 · 反转 · 网络梗 | `#E6E2D6` `#111111` `#E2463B` `#5A7FB5` |
| 34 | [杂志编辑](../styles/editorial/STYLE.md) | `editorial` | 基础 | 人文 · 深度解读 · 原文引用 | `#F6F1E7` `#1E1B17` `#3A342C` `#B3261E` |
| 41 | [国家公园海报](../styles/poster/STYLE.md) | `poster` | 基础 | 地理 · 自然 · 旅行 · 城市 | `#F3E6C4` `#2B2B2B` `#D9682B` `#2F6B6B` |

### 电影感 · CINEMA

| # | 风格 | key | 档位 | 适合 | 配色 |
|---|---|---|---|---|---|
| 27 | [剪影片头](../styles/titles/STYLE.md) | `titles` | 基础 | 悬疑 · 电影史 · 大事件开场 | `#E8562A` `#14110F` `#F6EFE3` |
| 28 | [默片字卡](../styles/silent/STYLE.md) | `silent` | 基础 | 老历史 · 电影史 · 百年前的故事 | `#0B0A08` `#E9E1CF` `#D8C9A8` |
| 29 | [构成主义蒙太奇](../styles/constructivist/STYLE.md) | `constructivist` | 基础 | 运动 · 革命 · 宣言式观点 | `#EFE6D2` `#151311` `#D7261E` |
| 46 | [3D 渲染](../styles/render3d/STYLE.md) · 新增 / 增强 | `render3d` | 增强 | 产品 · 结构 · 空间 · 技术原理 | `#0B0D10` `#F4EFE6` `#B87333` `#6FD3E0` |

---

预览是按 STYLE.md 的配色 / 字体 / 动态生成的风格卡，不是成片。上游 44 套的 `still.jpg` 与样片属于作者演示素材，不在本仓库分发；需要看实拍风格图时，点开 HTML 图鉴里的「上游风格图（外链）」。

生成：`python scripts/build_style_gallery.py`
