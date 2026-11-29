"""Apply a style to a project: drop its theme/chrome overrides into src/, record the choice in storyboard.json.

usage: python tools/apply_style.py [style-key] [--project DIR] [--list] [--dry-run]
       (inside a project: python tools/apply_style.py blackgold-chronicle)

Styles live in <skill>/styles/ (copied into every project as styles/). A style with overrides/ is a real theme
pack; a style without overrides/ is a prose spec you implement by hand (STYLE.md).
The style key is written to storyboard.json meta.style so build.py can report it and re-runs stay idempotent.
"""
import argparse
import json
import re
import shutil
import sys
from difflib import get_close_matches
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent  # project root (tools/ -> project)
SKILL = Path(__file__).resolve().parent.parent  # same when run from a project copy


def utf8_stdout():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass


def find_styles(project: Path, override: str | None) -> Path:
    cands = []
    if override:
        cands.append(Path(override))
    cands += [
        project / "styles",
        HERE / "styles",
        Path(__file__).resolve().parent.parent / "styles",
        Path(__file__).resolve().parent.parent.parent / "vibe-knowledge-director" / "styles",
    ]
    if env := __import__("os").environ.get("VKD_STYLES"):
        cands.insert(0, Path(env))
    for c in cands:
        if (c / "catalog.json").exists():
            return c.resolve()
    sys.exit("[error] 找不到 styles/ 目录（含 catalog.json）。用 --styles PATH 指定。")


def load_json(p: Path, default=None):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return default


def keys(styles: Path):
    return sorted(p.name for p in styles.iterdir() if p.is_dir() and (p / "STYLE.md").exists())


def load_trends(styles: Path):
    """剪映热门趋势是别名层：key / 中文名 / 常见说法 -> 底层 STYLE.md。"""
    d = load_json(styles / "trends.json", {}) or {}
    out = {}
    for t in d.get("trends", []):
        for n in [t.get("key"), t.get("label"), *t.get("aliases", [])]:
            if n:
                out[str(n).strip()] = t
    return out


def show_curated(styles: Path):
    cur = load_json(styles / "curated.json", {}) or {}
    house = cur.get("house")
    print(f"默认风格（house）：{house}\n")
    print("常用 11 款（按用途）：")
    for e in cur.get("show", []):
        print(f"  {e['key']:<20} {e['label']:<16} {e['why']}")
    trends = (load_json(styles / "trends.json", {}) or {}).get("trends", [])
    if trends:
        print("\n剪映热门 12（说名字或 trend-* 会自动映射到底层风格）：")
        for t in trends:
            print(f"  {t['label']:<18} {t['key']:<18} → {t['maps_to']}")
    print(f"\n全部 {len(keys(styles))} 款规格：python tools/recommend_style.py --list")
    print("用一句话描述主题可自动推荐：python tools/recommend_style.py \"主题 关键词\"")


def main():
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("style", nargs="?", help="风格 key，如 blackgold-chronicle；省略 = 读 storyboard meta.style")
    ap.add_argument("--project", default=str(HERE), help="项目目录（默认当前 skill 根 / 项目根）")
    ap.add_argument("--styles", help="styles/ 目录")
    ap.add_argument("--list", action="store_true", help="列出常用风格")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    project = Path(a.project).resolve()
    styles = find_styles(project, a.styles)

    if a.list:
        show_curated(styles)
        return

    sb_path = project / "storyboard.json"
    sb = load_json(sb_path)
    style = a.style or ((sb or {}).get("meta") or {}).get("style")
    if not style:
        cur = load_json(styles / "curated.json", {}) or {}
        style = cur.get("house", "blackgold-chronicle")
        print(f"[info] 未指定风格，用默认 {style}")

    trends = load_trends(styles)
    trend = trends.get(style) or trends.get(str(style).strip()) if style else None
    if trend:
        print(f"[trend] 剪映热门「{trend['label']}」→ 底层风格 {trend['maps_to']}")
        style = trend["maps_to"]
    elif not a.style:
        tk = ((sb or {}).get("meta") or {}).get("trend")
        if tk:
            trend = trends.get(tk)

    sdir = styles / style
    if not (sdir / "STYLE.md").exists():
        near = get_close_matches(style, keys(styles), n=5, cutoff=0.35)
        msg = f"[error] 没有风格 {style!r}。"
        if near:
            msg += " 相近的有：" + "、".join(near)
        msg += "\n用 python tools/apply_style.py --list 看常用 11 款。"
        sys.exit(msg)

    applied = []
    ov = sdir / "overrides"
    if ov.exists():
        for f in sorted(ov.rglob("*")):
            if not f.is_file():
                continue
            rel = f.relative_to(ov)
            dst = project / rel
            if a.dry_run:
                applied.append(str(rel).replace("\\", "/"))
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dst)
            applied.append(str(rel).replace("\\", "/"))

    if not a.dry_run:
        if sb is None:
            print(f"[warn] {project} 没有 storyboard.json，稍后再跑一次把风格记进去")
        else:
            meta = sb.setdefault("meta", {})
            meta["style"] = style
            if trend:
                meta["trend"] = trend["key"]
                meta["trendLabel"] = trend["label"]
            else:
                meta.pop("trend", None)
                meta.pop("trendLabel", None)
            # The engine takes width/height from meta; theme.ts must agree or HUD/captions land off-canvas.
            w, h = meta.get("width"), meta.get("height")
            theme = project / "src" / "lib" / "theme.ts"
            if w and h and theme.exists():
                src = theme.read_text(encoding="utf-8")
                src2 = re.sub(r"export const W = \d+;", f"export const W = {w};", src)
                src2 = re.sub(r"export const H = \d+;", f"export const H = {h};", src2)
                if src2 != src:
                    theme.write_text(src2, encoding="utf-8")
                    applied.append(f"src/lib/theme.ts  (W={w}, H={h})")
            sb_path.write_text(json.dumps(sb, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (project / "notes").mkdir(exist_ok=True)
        (project / "notes" / "style.md").write_text(
            f"# 风格：{style}\n\n"
            + (f"剪映趋势：{trend['label']}（{trend['key']}）→ 底层 {style}\n\n" if trend else "")
            + f"规格：{sdir / 'STYLE.md'}\n"
            + ("覆盖文件：\n" + "\n".join(f"- {p}" for p in applied) + "\n" if applied else "本风格只有文字规格，按 STYLE.md 实现场景。\n"),
            encoding="utf-8",
        )

    print(f"风格：{style}  ({sdir / 'STYLE.md'})")
    if trend:
        print(f"剪映趋势：{trend['label']}（{trend['key']}）→ {style}")
    if applied:
        print("已写入：" + "、".join(applied))
        print("提示：重跑 new_project.py 会刷新模板文件，之后需要再 apply 一次。")
    else:
        print("这个风格没有现成主题文件：先读 STYLE.md，按其中的配色/字体/版式实现场景。")
    if not a.dry_run and sb is not None:
        print(f"storyboard meta.style = {style}")


if __name__ == "__main__":
    main()