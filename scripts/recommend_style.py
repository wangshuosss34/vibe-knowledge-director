"""Pick a visual style from the 47-style library + 12 Jianying trend aliases, or find the closest match.

usage:
  python scripts/recommend_style.py --list
  python scripts/recommend_style.py "战国 历史 两难 选择"
  python scripts/recommend_style.py "想要米白纸、手绘、粉笔、像老师讲课" --top 3
  python scripts/recommend_style.py "剪映 玻璃拟态" --top 3
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "styles" / "catalog.json"
CURATED = ROOT / "styles" / "curated.json"
TRENDS = ROOT / "styles" / "trends.json"


def load():
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))["styles"]
    cur = json.loads(CURATED.read_text(encoding="utf-8"))
    by_key = {s["key"]: s for s in cat}
    if cur["house"] not in by_key:
        house = next(x for x in cur["show"] if x["key"] == cur["house"])
        cat.insert(0, {
            "key": cur["house"], "no": 0, "name": "黑金编年", "en": "BLACK-GOLD CHRONICLE",
            "cat": "视觉系统", "fam": "暗场概念", "tier": "基础",
            "one": house["why"] + "；黑绒底、金线、宋体、朱印。",
            "fit": "科学史 · 机制 · 人物决策 · 数据复盘", "tone": ["庄重", "可信", "研究感"],
            "keywords": ["黑金", "编年", "证据墙", "档案", "宋体", "朱印", "展厅", "科学史", "心理学", "机制"],
        })
        by_key[cur["house"]] = cat[0]

    trends = []
    if TRENDS.exists():
        for i, t in enumerate(json.loads(TRENDS.read_text(encoding="utf-8")).get("trends", [])):
            trends.append({
                "key": t["key"], "no": 1000 + i, "name": t["label"], "en": t.get("en", ""),
                "cat": "剪映趋势", "fam": "剪映趋势", "tier": "趋势",
                "one": t["one"], "fit": t.get("fit", ""), "tone": ["趋势"],
                "keywords": t.get("keywords", []), "maps_to": t["maps_to"],
                "trend": True, "why": t.get("why", ""),
            })
    by_key.update({s["key"]: s for s in trends})
    return cat + trends, cur, by_key, trends


def tokens(s):
    return [t for t in re.split(r"[\s·、，,。/|+]+", s or "") if t]


def score(s, q):
    ql = q.lower()
    n = 0
    if s["name"] and s["name"] in q:
        n += 24
    else:
        for i in range(max(0, len(s["name"]) - 1)):
            if s["name"][i : i + 2] in q:
                n += 9
                break
    if s["en"] and s["en"].lower() in ql:
        n += 24
    if s["key"] in ql:
        n += 20
    for kw in s.get("keywords", []):
        if kw and (kw in q or q in kw and len(q) >= 2):
            n += 6
    for t in tokens(s.get("fit", "")):
        if t and t in q:
            n += 4
    for t in s.get("tone", []):
        if t and t in q:
            n += 3
    if s.get("cat") and s["cat"] in q:
        n += 2
    if s.get("fam") and s["fam"] in q:
        n += 1
    return n


def line(s, extra=""):
    if s.get("trend"):
        return (f"  T. {s['name']} · {s['key']:<18} → 底层 {s['maps_to']}  {extra}\n"
                f"      {s['one']}\n      适合：{s['fit']}")
    return f"  {s['no']:>2}. {s['name']} · {s['key']:<16} {s.get('tier','')}  {extra}\n      {s['one']}\n      适合：{s['fit']}"


def main():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="*", help="你想要的风格，或选题关键词")
    ap.add_argument("--list", action="store_true", help="只列出首次展示的常用风格")
    ap.add_argument("--top", type=int, default=3)
    ap.add_argument("--all", action="store_true", help="按匹配分列出全部风格")
    a = ap.parse_args()
    cat, cur, by_key, trends = load()
    total = len([s for s in cat if not s.get("trend")])

    if a.list or not a.query:
        print(f"常用风格（澄清时先展示这 11 套，不要一次倒 {total} 套）：")
        for i, item in enumerate(cur["show"], 1):
            s = by_key.get(item["key"])
            one = s["one"] if s else "本 skill 自带的黑金编年风格"
            print(f"  {i:>2}. {item['label']}  [{item['key']}]")
            print(f"      {item['why']}")
            print(f"      {one}")
        if trends:
            print("\n剪映热门 12（说中文名或 trend-* 会自动映射到底层风格）：")
            for t in trends:
                print(f"  - {t['name']} [{t['key']}] → {t['maps_to']}")
        print("\n用户自己描述风格时：把描述作为查询参数传给本脚本，取最接近的一套再改。")
        return

    q = " ".join(a.query).strip()
    ranked = sorted(((score(s, q), s) for s in cat), key=lambda x: (-x[0], x[1]["no"]))
    hits = [(n, s) for n, s in ranked if n > 0]
    if not hits:
        print(f"没有直接命中「{q}」。先看常用风格，或换几个更具体的词（时代 / 材质 / 颜色 / 字体 / 动作）。")
        for item in cur["show"]:
            print(f"  - {item['label']} [{item['key']}]：{item['why']}")
        return
    print(f"查询：{q}\n最接近的 {min(a.top, len(hits))} 套：")
    for n, s in hits[: a.top]:
        print(line(s, f"(匹配 {n})"))
    if a.all:
        print(f"\n全部 {total} 款规格 + {len(trends)} 个剪映趋势（按匹配分）：")
        for n, s in ranked:
            print(line(s, f"(匹配 {n})" if n else ""))
    best = hits[0][1]
    if best.get("trend"):
        base = by_key[best["maps_to"]]
        print(f"\n建议：剪映趋势「{best['name']}」→ 以「{base['name']}」（{base['key']}）为底，"
              f"读 styles/{base['key']}/STYLE.md，保留它的『不能改』，只替换与本题无关的道具/文案。")
    else:
        print(f"\n建议：以「{best['name']}」为底，读 styles/{best['key']}/STYLE.md，保留它的『不能改』，只替换与本题无关的道具/文案。")
    if best["key"] == "blackgold-chronicle" or best.get("maps_to") == "blackgold-chronicle":
        print("这是本 skill 自带风格，可直接 apply_style.py。")


if __name__ == "__main__":
    main()