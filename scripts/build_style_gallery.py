"""Build the visual style atlas: docs/styles.html + docs/styles.md.

Reads the 47 style specs (46 catalog + blackgold house), the 11 curated picks, the 12
Jianying trend aliases, and generates previews from each STYLE.md's palette/font/motion.
It does not bundle upstream still.jpg images or sample MP4s; those are demo-only assets
and are linked out instead.

usage:
  python scripts/build_style_gallery.py
  python scripts/build_style_gallery.py --check
"""
import argparse
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STYLES = ROOT / "styles"
DOCS = ROOT / "docs"
sys.path.insert(0, str(HERE))
from gallery_content import CSS, TREND_PREVIEWS, JS  # noqa: E402

FAMILY_ORDER = ["东方", "暗场概念", "游戏", "剪辑与纪实", "明亮流行", "图解与设计", "印刷与纸", "电影感"]
FAMILY_EN = {
    "东方": "ORIENTAL", "暗场概念": "DARK CONCEPT", "游戏": "GAME",
    "剪辑与纪实": "EDIT / DOC", "明亮流行": "BRIGHT POP", "图解与设计": "DIAGRAM",
    "印刷与纸": "PRINT / PAPER", "电影感": "CINEMA",
}
PALETTE_OVERRIDES = {
    "blackgold-chronicle": {"bg": "#0b0a08", "fg": "#efe6cf", "a1": "#d4af37", "a2": "#a8322a"},
    "caption-news": {"bg": "#0b0b0c", "fg": "#ffffff", "a1": "#ffd600", "a2": "#e8202a"},
    "pixel": {"bg": "#0b1026", "fg": "#ffd23f", "a1": "#d9472b", "a2": "#f2c14e"},
    "keynote": {"bg": "#f5f5f7", "fg": "#111114", "a1": "#f2a54a", "a2": "#e8603c"},
    "swiss": {"bg": "#f2f1ec", "fg": "#111111", "a1": "#e3001b", "a2": "#111111"},
    "paper": {"bg": "#f4eddc", "fg": "#2a2420", "a1": "#b23a2e", "a2": "#8f877a"},
    "dunhuang": {"bg": "#8e2f1e", "fg": "#fff1b8", "a1": "#e3cfae", "a2": "#2f6b5e"},
    "qinghua": {"bg": "#F7F6F1", "fg": "#1C3F94", "a1": "#8FB8E8", "a2": "#14264F"},
    "desktop": {"bg": "#000000", "fg": "#FFFFFF", "a1": "#8A8A8A", "a2": "#3A3A3A"},
    "tvnews": {"bg": "#06173A", "fg": "#FFFFFF", "a1": "#E8202A", "a2": "#0B3A7A"},
}
HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")


def load_json(path: Path, default=None):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def norm_hex(h: str) -> str:
    h = h.strip()
    if len(h) == 4:
        h = "#" + "".join(c * 2 for c in h[1:])
    return h.upper()


def hexes(s: str):
    out = []
    for h in HEX_RE.findall(s or ""):
        h = norm_hex(h)
        if h not in out:
            out.append(h)
    return out


def luminance(h: str) -> float:
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

    def f(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a: str, b: str) -> float:
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def clean(s: str) -> str:
    s = re.sub(r"`([^`]*)`", r"\1", s or "")
    s = re.sub(r"\*\*([^*]*)\*\*", r"\1", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def table_value(md: str, label: str) -> str:
    for line in md.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and cells[0] == label:
            return clean(cells[1]) if len(cells) > 1 else ""
    return ""


def parse_palette(md: str, key: str):
    if key in PALETTE_OVERRIDES:
        o = PALETTE_OVERRIDES[key]
        return [o["bg"], o["fg"], o["a1"], o["a2"]]
    line = next((l for l in md.splitlines() if "配色逻辑" in l), "")
    hs = hexes(line)
    if not hs:
        return ["#111114", "#F2EAD9", "#C9A45C", "#A8322A"]
    bg = hs[0]
    m = re.search(r"(?:文字|文本|墨|字)\s*[:：]?\s*(#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3}))", line)
    fg = norm_hex(m.group(1)) if m else ""
    if not fg or contrast(fg, bg) < 2.8:
        fg = max(hs, key=lambda h: contrast(h, bg))
    if contrast(fg, bg) < 2.8:
        fg = "#F7F1E6" if luminance(bg) < 0.45 else "#171410"
    rest = [h for h in hs if h != bg and h != fg and contrast(h, bg) >= 2.0]
    a1 = rest[0] if rest else ""
    a2 = next((h for h in rest[1:] if h != a1), "")
    if a1 and contrast(a1, bg) < 2.4:
        a1 = ""
    if a2 and contrast(a2, bg) < 2.0:
        a2 = ""
    out = [bg, fg] + [c for c in (a1, a2) if c]
    return out


def house_style(cur):
    house = cur.get("house", "blackgold-chronicle")
    item = next((x for x in cur.get("show", []) if x["key"] == house), {})
    return {
        "key": house, "no": 0, "name": "黑金编年", "en": "BLACK-GOLD CHRONICLE",
        "cat": "视觉系统", "fam": "暗场概念", "tier": "基础",
        "one": "深夜展厅里的一块证据墙——黑绒底、金色细线、宋体大字、朱红印章；画面像从档案里被一页页翻出来。",
        "fit": "科学史 · 机制 · 人物决策 · 数据复盘",
        "keywords": ["黑金", "编年", "证据墙", "档案", "宋体", "朱印", "展厅", "科学史", "心理学", "机制"],
        "house": True, "local": True, "featured": True, "label": item.get("label", "黑金编年"),
    }


def parse_style(s, md, featured, house=False):
    key = s["key"]
    one = re.search(r"\*\*一句话\*\*[:：]\s*(.+)", md)
    one = clean(one.group(1)) if one else clean(s.get("one", ""))
    palette = parse_palette(md, key)
    local = bool(s.get("local") or house)
    enhanced = "增强" in (s.get("tier") or "")
    source_url = ""
    if not local:
        source_url = ("https://github.com/andyhuo520/vibe-knowledge/blob/main/"
                      f"skills/vibe-knowledge/styles/{key}/still.jpg")
    badges = []
    if house:
        badges += [{"cls": "b-house", "text": "HOUSE"}, {"cls": "b-exec", "text": "可执行"}]
    if featured:
        badges.append({"cls": "b-featured", "text": "常用"})
    if local and not house:
        badges.append({"cls": "b-local", "text": "新增"})
    if enhanced:
        badges.append({"cls": "b-enh", "text": "增强"})
    if not badges:
        badges.append({"cls": "b-exec", "text": "规格"})
    return {
        "key": key, "no": s.get("no", 0), "name": s.get("name", key),
        "en": s.get("en", key.upper()), "cat": s.get("cat", ""), "fam": s.get("fam", ""),
        "tier": s.get("tier", ""), "one": one, "fit": clean(s.get("fit", "")),
        "font": table_value(md, "字体"), "motion": table_value(md, "动态"),
        "signature": table_value(md, "标志镜头"), "material": table_value(md, "材质 / 画法"),
        "cannot": clean((re.search(r"-\s*\*\*不能改\*\*[:：]\s*(.+)", md) or [None, ""])[1]),
        "palette": palette, "house": house, "local": local, "featured": featured,
        "enhanced": enhanced, "source_url": source_url,
        "style_path": f"../styles/{key}/STYLE.md",
        "badges": badges,
        "search": " ".join(str(x) for x in [
            s.get("name", ""), s.get("en", ""), key, one, s.get("fit", ""),
            s.get("fam", ""), s.get("cat", ""), s.get("tier", ""),
            *s.get("keywords", []),
        ]).lower(),
    }


def render_trend(t, base):
    prev = TREND_PREVIEWS.get(t.get("preview", ""), '<div class="tp tp-flat"><div class="title">趋势</div></div>')
    aliases = "、".join(t.get("aliases", []))
    search = " ".join(str(x) for x in [
        t["label"], t.get("en", ""), t["key"], t.get("one", ""), t.get("fit", ""),
        t.get("why", ""), base["name"], base["key"], aliases,
    ]).lower()
    badges = [{"cls": "b-trend", "text": "剪映趋势"}, {"cls": "b-local", "text": "→ " + base["name"]}]
    return {
        "key": t["key"], "label": t["label"], "en": t.get("en", ""),
        "maps_to": t["maps_to"], "base_name": base["name"], "base_style_path": base["style_path"],
        "one": clean(t.get("one", "")), "fit": clean(t.get("fit", "")),
        "why": clean(t.get("why", "")), "aliases": t.get("aliases", []),
        "preview": t.get("preview", ""),
        "palette": base["palette"], "source_url": base["source_url"],
        "font": base.get("font", ""), "motion": base.get("motion", ""),
        "signature": base.get("signature", ""), "cannot": base.get("cannot", ""),
        "badges": badges, "search": search, "kind": "trend",
        "note": "<b>为什么映射到这里</b>" + html.escape(clean(t.get("why", ""))),
    }


def card_style(s):
    pal = s["palette"]
    bgs, fg = pal[0], pal[1]
    a1 = pal[2] if len(pal) > 2 else fg
    a2 = pal[3] if len(pal) > 3 else a1
    long = " long" if len(s["name"]) > 6 else ""
    house = " is-house" if s["house"] else ""
    num = f"{s['no']:02d}" if s["no"] else "00"
    kicker = f"{s['fam'] or s['cat']} · {s['tier']}"
    stamp = s["name"][0] if s["name"] else "V"
    badges = "".join(f'<span class="badge {b["cls"]}">{html.escape(b["text"])}</span>' for b in s["badges"])
    attrs = (
        f'data-kind="style" data-key="{html.escape(s["key"])}" '
        f'data-fam="{html.escape(s["fam"])}" data-search="{html.escape(s["search"])}" '
        f'data-featured="{1 if s["featured"] else 0}" data-exec="{1 if s["house"] else 0}" '
        f'data-local="{1 if (s["local"] and not s["house"]) else 0}" data-enh="{1 if s["enhanced"] else 0}"'
    )
    return f"""
<article class="card" {attrs} tabindex="0" role="button" aria-label="{html.escape(s['name'])} · {html.escape(s['tier'])}">
  <div class="preview style-preview fam-{html.escape(s['fam'])}{house}" style="--bg:{bgs};--fg:{fg};--a1:{a1};--a2:{a2}">
    <div class="pv-noise"></div><div class="pv-frame"></div>
    <div class="pv-kicker">{html.escape(kicker)}</div>
    <div class="pv-num">{num}</div>
    <div class="pv-art"><i></i><i></i><i></i></div>
    <div class="pv-name{long}">{html.escape(s['name'])}</div>
    <div class="pv-en">{html.escape(s['en'])}</div>
    <div class="pv-stamp">{html.escape(stamp)}</div>
  </div>
  <div class="card-body">
    <div class="card-top">
      <div><h3>{html.escape(s['name'])}</h3><div class="en">{html.escape(s['en'])}</div></div>
      <div>{badges}</div>
    </div>
    <p class="one">{html.escape(s['one'])}</p>
    <div class="card-meta"><span>#{num}</span><span>·</span><span>{html.escape(s['fam'] or s['cat'])}</span><span>·</span><span>{html.escape(s['tier'])}</span><span class="b-go">看规格 →</span></div>
  </div>
</article>"""


def card_trend(t):
    badges = "".join(f'<span class="badge {b["cls"]}">{html.escape(b["text"])}</span>' for b in t["badges"])
    return f"""
<article class="card trend-card" data-kind="trend" data-key="{html.escape(t['key'])}" data-fam="" data-search="{html.escape(t['search'])}" tabindex="0" role="button" aria-label="剪映趋势 {html.escape(t['label'])}">
  <div class="preview">{TREND_PREVIEWS.get(t['preview'], '') or TREND_PREVIEWS.get('flat')}</div>
  <div class="card-body">
    <div class="card-top">
      <div><h3>{html.escape(t['label'])}</h3><div class="en">{html.escape(t['en'] or t['key'])}</div></div>
      <div>{badges}</div>
    </div>
    <p class="one">{html.escape(t['one'])}</p>
    <div class="card-meta"><span>→ {html.escape(t['base_name'])}</span><span>·</span><span>{html.escape(t['maps_to'])}</span><span class="b-go">看映射 →</span></div>
  </div>
</article>"""


def md_cell(s: str) -> str:
    return clean(s).replace("|", "\\|")


def render_md(styles, trends, featured_keys):
    out = []
    out.append("# 风格图鉴 · 47 款规格 + 12 个剪映趋势\n")
    out.append("> 44 套上游规格 + 黑金编年 + 形变 / 3D 两款补齐。"
               "12 个剪映热门是**别名层**，映射到已有规格，不复制 12 套新皮。\n")
    out.append(f"- 全部规格：**{len(styles)}**（黑金编年可直接 `apply_style.py`，其余按 STYLE.md 实现）")
    out.append(f"- 常用：**{len(featured_keys)}**；剪映趋势：**{len(trends)}**；家族：**{len(FAMILY_ORDER)}**\n")
    out.append("## 常用 11\n")
    out.append("| # | 风格 | key | 家族 | 适合 | 一句话 |")
    out.append("|---|---|---|---|---|---|")
    by_key = {s["key"]: s for s in styles}
    for k in featured_keys:
        s = by_key.get(k)
        if not s:
            continue
        out.append(f"| {s['no']:02d} | [{s['name']}]({s['style_path']}) | `{s['key']}` | {md_cell(s['fam'])} | {md_cell(s['fit'])} | {md_cell(s['one'])} |")
    out.append("\n## 剪映热门 12\n")
    out.append("说中文名、`trend-*` 或常见说法，`apply_style.py` 会自动映射到底层风格。\n")
    out.append("| 趋势 | key | → 底层 | 一句话 |")
    out.append("|---|---|---|---|")
    for t in trends:
        out.append(f"| {md_cell(t['label'])} | `{t['key']}` | [{t['base_name']}]({t['base_style_path']}) | {md_cell(t['one'])} |")
    out.append("\n## 全部 47 款\n")
    for fam in FAMILY_ORDER:
        group = [s for s in styles if s["fam"] == fam]
        if not group:
            continue
        out.append(f"### {fam} · {FAMILY_EN.get(fam, '')}\n")
        out.append("| # | 风格 | key | 档位 | 适合 | 配色 |")
        out.append("|---|---|---|---|---|---|")
        for s in group:
            marks = []
            if s["house"]:
                marks.append("可执行")
            if s["local"] and not s["house"]:
                marks.append("新增")
            if s["enhanced"]:
                marks.append("增强")
            mark = f" · {' / '.join(marks)}" if marks else ""
            pal = " ".join(f"`{c}`" for c in s["palette"])
            out.append(f"| {s['no']:02d} | [{s['name']}]({s['style_path']}){mark} | `{s['key']}` | {md_cell(s['tier'])} | {md_cell(s['fit'])} | {pal} |")
        out.append("")
    out.append("---\n")
    out.append("预览是按 STYLE.md 的配色 / 字体 / 动态生成的风格卡，不是成片。"
               "上游 44 套的 `still.jpg` 与样片属于作者演示素材，不在本仓库分发；"
               "需要看实拍风格图时，点开 HTML 图鉴里的「上游风格图（外链）」。\n")
    out.append("生成：`python scripts/build_style_gallery.py`")
    return "\n".join(out) + "\n"


def render_html(styles, trends, family_stats):
    featured_n = sum(1 for s in styles if s["featured"])
    exec_n = sum(1 for s in styles if s["house"])
    enh_n = sum(1 for s in styles if s["enhanced"])
    style_cards = "".join(card_style(s) for s in sorted(styles, key=lambda x: (0 if x["featured"] else 1, x["no"])))
    trend_cards = "".join(card_trend(t) for t in trends)
    fam_rows = "".join(
        f'<div class="fam-row"><div class="fn"><span class="dot" style="background:{c}"></span>{html.escape(f)}</div>'
        f'<div class="fc">{n:02d}</div><div class="bar"><i style="width:{w:.1f}%"></i></div></div>'
        for f, n, c, w in family_stats
    )
    fam_opts = "".join(f'<option value="{html.escape(f)}">{html.escape(f)}（{n}）</option>' for f, n, *_ in family_stats)
    data_styles = [{k: v for k, v in s.items() if k != "search"} for s in styles]
    data_trends = [{k: v for k, v in t.items() if k not in ("search", "kind")} for t in trends]
    data_fams = [{"name": f, "count": n} for f, n, *_ in family_stats]
    js = (JS.replace("__STYLES__", json.dumps(data_styles, ensure_ascii=False))
            .replace("__TRENDS__", json.dumps(data_trends, ensure_ascii=False))
            .replace("__FAMILIES__", json.dumps(data_fams, ensure_ascii=False)))
    still_script = "<script>if(location.search.indexOf('still')>=0)document.documentElement.classList.add('still')</script>"
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Vibe 风格图鉴 · 47 款规格 + 12 个剪映趋势</title>
<meta name="description" content="Vibe 知识大赏的风格图鉴：47 款 STYLE.md 规格、11 款常用、12 个剪映热门趋势映射。">
<style>{CSS}</style>
{still_script}
</head>
<body>
<div class="wrap">
  <header class="hero">
    <div class="hero-grid">
      <div>
        <div class="eyebrow">VIBE KNOWLEDGE · STYLE ATLAS</div>
        <h1>47 款风格，<br>先选一种<em>看世界的方法</em>。</h1>
        <p class="lede">44 套上游规格 + 黑金编年 + 形变 / 3D 两款补齐。<b>12 个剪映热门</b>不是 12 套新皮，而是一层别名：说「玻璃拟态」会自动落到极光，说「赛博 HUD」会落到霓虹赛博。先看颜色和动态，再决定用哪套讲你的题。</p>
        <div class="hero-actions">
          <a class="btn primary" href="#library">看全部 {len(styles)} 款</a>
          <a class="btn" href="#trends">剪映 12 个趋势</a>
          <a class="btn" href="styles.md">Markdown 版</a>
        </div>
        <div class="stats">
          <div class="stat"><b>{len(styles)}</b><span>风格规格</span></div>
          <div class="stat"><b>{featured_n}</b><span>常用</span></div>
          <div class="stat"><b>{len(trends)}</b><span>剪映趋势</span></div>
          <div class="stat"><b>{exec_n}</b><span>可直接出片</span></div>
        </div>
      </div>
      <aside class="family-panel" aria-label="家族分布">
        <div class="fp-head"><span>08 FAMILIES</span><span>47 SPECS</span></div>
        {fam_rows}
        <div class="fp-note">风格不是滤镜，是解释世界的方式。<br>选错风格，事实也会显得像编的。</div>
      </aside>
    </div>
  </header>

  <div class="toolbar">
    <div class="toolbar-inner">
      <label class="search">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>
        <input id="search" type="search" placeholder="搜风格、题材、颜色、key…" autocomplete="off">
      </label>
      <div class="chips" role="group" aria-label="筛选">
        <button class="chip active" data-filter="all">全部 <span class="n">{len(styles)}</span></button>
        <button class="chip" data-filter="featured">常用 <span class="n">{featured_n}</span></button>
        <button class="chip" data-filter="trend">剪映 <span class="n">{len(trends)}</span></button>
        <button class="chip" data-filter="exec">可执行 <span class="n">{exec_n}</span></button>
        <button class="chip" data-filter="new">新增 <span class="n">2</span></button>
        <button class="chip" data-filter="enh">增强 <span class="n">{enh_n}</span></button>
      </div>
      <select id="fam" aria-label="按家族筛选">
        <option value="all">全部家族</option>
        {fam_opts}
      </select>
      <div class="count" id="count">{len(styles)} 款风格 · {len(trends)} 个趋势</div>
    </div>
  </div>

  <section class="section" id="trends">
    <div class="section-head">
      <h2>剪映热门 12<small>JIANYING / AI VIDEO TRENDS</small></h2>
      <p>这 12 个是剪映 AI 视频里常见的观感。每张卡都指向一套已有规格：保留底层 STYLE.md 的「不能改」，只替换与本题无关的道具和文案。</p>
    </div>
    <div class="grid">{trend_cards}</div>
  </section>

  <section class="section" id="library">
    <div class="section-head">
      <h2>全部 {len(styles)} 款风格规格<small>THE LIBRARY · 44 UPSTREAM + 3 LOCAL</small></h2>
      <p>黑金编年带可执行主题，可直接 <code>apply_style.py</code>；其余按 STYLE.md 的配色、字体、镜头语言实现。点卡片看字体、动态、标志镜头和「不能改」。</p>
    </div>
    <div class="grid">{style_cards}</div>
  </section>

  <footer class="footer">
    <p>预览是按 STYLE.md 的配色 / 字体 / 动态生成的风格卡，不是成片。12 个剪映趋势是别名层，不复制 12 套新皮。上游 44 套的 still.jpg、style-wall.jpg 与样片属于作者演示素材，不在本仓库分发；HTML 图鉴里只给外链，不打包、不冒充原创。</p>
    <div class="mark">VIBE KNOWLEDGE<br>STYLE ATLAS / 2026</div>
  </footer>
</div>

<div class="backdrop" id="backdrop"></div>
<aside class="detail" id="detail" aria-label="风格详情" aria-modal="true" role="dialog">
  <div class="detail-inner"></div>
</aside>
<script>{js}</script>
</body>
</html>
"""


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="只检查数据，不写文件")
    a = ap.parse_args()

    cat = load_json(STYLES / "catalog.json", {"styles": []})["styles"]
    cur = load_json(STYLES / "curated.json", {}) or {}
    trends_raw = (load_json(STYLES / "trends.json", {}) or {}).get("trends", [])
    featured_keys = [x["key"] for x in cur.get("show", [])]
    house = house_style(cur)
    if not any(s["key"] == house["key"] for s in cat):
        cat = [house] + cat
    else:
        for s in cat:
            if s["key"] == house["key"]:
                s.update({k: v for k, v in house.items() if k not in ("no",)})

    styles = []
    for s in cat:
        md_path = STYLES / s["key"] / "STYLE.md"
        if not md_path.exists():
            print(f"[warn] 缺少 {md_path}")
            continue
        md = md_path.read_text(encoding="utf-8")
        styles.append(parse_style(s, md, s["key"] in featured_keys, house=s["key"] == house["key"]))

    by_key = {s["key"]: s for s in styles}
    trends = []
    for t in trends_raw:
        base = by_key.get(t["maps_to"])
        if not base:
            print(f"[warn] 趋势 {t['key']} 映射到不存在的 {t['maps_to']}")
            continue
        trends.append(render_trend(t, base))

    counts = Counter(s["fam"] for s in styles)
    max_count = max(counts.values()) if counts else 1
    family_stats = []
    for fam in FAMILY_ORDER:
        n = counts.get(fam, 0)
        color = next((s["palette"][2] for s in styles if s["fam"] == fam), "#C9A45C")
        family_stats.append((fam, n, color, n / max_count * 100))

    md = render_md(styles, trends, featured_keys)
    html_doc = render_html(styles, trends, family_stats)

    if a.check:
        print(f"styles={len(styles)} trends={len(trends)} families={len(family_stats)}")
        for s in styles:
            if not s["one"]:
                print(f"[warn] {s['key']} 没有一句话")
            if len(s["palette"]) < 2:
                print(f"[warn] {s['key']} 配色不完整: {s['palette']}")
        return

    DOCS.mkdir(exist_ok=True)
    (DOCS / "styles.md").write_text(md, encoding="utf-8")
    (DOCS / "styles.html").write_text(html_doc, encoding="utf-8")
    print(f"写入 docs/styles.md ({len(md)} 字) / docs/styles.html ({len(html_doc)} 字)")
    print(f"{len(styles)} 款规格 · {len(trends)} 个剪映趋势 · {len(family_stats)} 个家族")
    print(f"常用：{len(featured_keys)} · 可直接出片：{sum(1 for s in styles if s['house'])}")


if __name__ == "__main__":
    main()