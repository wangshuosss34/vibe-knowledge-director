"""Create a video project from the skill template and install it. Everything (node_modules, caches, temp files,
renders) stays inside the project folder.
usage: python <skill>/scripts/new_project.py <project dir> [--style KEY] [--no-install] [--venv] [--force]
env:   VKV_CACHE=<dir>  optional shared pip/npm cache (default: npm's global cache, so later projects reuse it)"""
import argparse
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
IGNORE = shutil.ignore_patterns("node_modules", "__pycache__", "*.pyc", ".cache", "out", "new_project.py")


def fill_missing(src, dst):
    """Copy template files that don't exist yet; never overwrite the user's scenes / storyboard / data."""
    for f in src.rglob("*"):
        rel = f.relative_to(src)
        if f.is_dir() or any(p in ("node_modules", "__pycache__") for p in rel.parts):
            continue
        t = dst / rel
        if not t.exists():
            t.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, t)


def remotion_version(d):
    try:
        return json.loads((d / "node_modules" / "remotion" / "package.json").read_text(encoding="utf-8"))["version"]
    except Exception:
        return None


def reuse_browser(dest):
    """Copy Chrome Headless Shell (~270 MB download) from a sibling project on the same Remotion version."""
    target = dest / "node_modules" / ".remotion" / "chrome-headless-shell"
    exe = target / "chrome-headless-shell-win64" / "chrome-headless-shell.exe"
    if exe.exists():
        return
    want = remotion_version(dest)
    cands = [Path(p) for p in os.environ.get("VKV_BROWSER_FROM", "").split(os.pathsep) if p]
    cands += [p for p in dest.parent.iterdir() if p.is_dir() and p != dest]
    for c in cands:
        src = c / "node_modules" / ".remotion" / "chrome-headless-shell"
        if (src / "chrome-headless-shell-win64" / "chrome-headless-shell.exe").exists() and remotion_version(c) == want:
            print(f"复用 {c.name} 里的 Chrome Headless Shell（同为 Remotion {want}）")
            shutil.copytree(src, target)
            return


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("dest")
    ap.add_argument("--no-install", action="store_true")
    ap.add_argument("--venv", action="store_true", help="缺 Python 包时在项目里建 .venv 安装")
    ap.add_argument("--force", action="store_true", help="目录非空也继续（只补缺失的模板文件，不覆盖已有文件）")
    ap.add_argument("--style", help="风格 key（styles/<key>/STYLE.md），装完自动应用主题")
    a = ap.parse_args()
    dest = Path(a.dest).resolve()
    existing = (dest / "storyboard.json").exists() or (dest / "src" / "scenes").exists()
    if dest.exists() and any(dest.iterdir()) and not a.force and not existing:
        sys.exit(f"[error] {dest} 不是空目录；确认可以写入就加 --force")
    if existing or (dest.exists() and any(dest.iterdir())):
        fill_missing(SKILL / "template", dest)  # re-run on a project: refresh tools/ + engine, keep the user's files
        for sub in ("lib", "components"):  # engine files are the skill's, the film's own files (scenes, World) stay
            shutil.copytree(SKILL / "template" / "src" / sub, dest / "src" / sub, dirs_exist_ok=True)
        for fn in ("Video.tsx", "Root.tsx", "index.ts"):
            shutil.copy2(SKILL / "template" / "src" / fn, dest / "src" / fn)
    else:
        shutil.copytree(SKILL / "template", dest, dirs_exist_ok=True, ignore=IGNORE)
    shutil.copytree(SKILL / "scripts", dest / "tools", dirs_exist_ok=True, ignore=IGNORE)
    shutil.copytree(SKILL / "assets", dest / "assets", dirs_exist_ok=True)  # CC0 foley (no BGM: bring your own)
    shutil.copytree(SKILL / "styles", dest / "styles", dirs_exist_ok=True)  # style library stays readable in the project
    for d in ("analysis", "out", "notes", "public/audio", ".cache"):
        (dest / d).mkdir(parents=True, exist_ok=True)
    (dest / ".gitignore").write_text("node_modules/\n.cache/\n.venv/\nout/*.mp4\n__pycache__/\n", encoding="utf-8")
    # npm 默认用全局缓存（第二期起直接命中，实测 npm ci 约 10 秒）；只有显式设 VKV_CACHE 才改共享缓存目录
    cache = Path(os.environ["VKV_CACHE"]) if os.environ.get("VKV_CACHE") else None
    env = dict(os.environ, PIP_CACHE_DIR=str((cache or dest / ".cache") / "pip"),
               TMP=str(dest / ".cache"), TEMP=str(dest / ".cache"), TMPDIR=str(dest / ".cache"))
    if cache:
        env["npm_config_cache"] = str(cache / "npm")

    py = sys.executable
    missing = [m for m in ("numpy", "scipy", "matplotlib", "PIL") if importlib.util.find_spec(m) is None]
    if missing and a.venv:
        subprocess.run([sys.executable, "-m", "venv", str(dest / ".venv")], check=True, env=env)
        py = str(dest / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python"))
        subprocess.run([py, "-m", "pip", "install", "-q", "numpy", "scipy", "matplotlib", "pillow"], check=True, env=env)
        missing = []
    if missing:
        print(f"[warn] 缺 Python 包：{', '.join(missing)}。加 --venv 自动装进项目，或 pip install numpy scipy matplotlib pillow")

    if not a.no_install:
        npm = shutil.which("npm") or shutil.which("npm.cmd")
        if not npm:
            sys.exit("[error] 找不到 npm（需要 Node.js 18+）")
        # 模板带 package-lock.json：npm ci 版本确定，且优先走本机 npm 缓存，通常 10–30 秒
        lock = dest / "package-lock.json"
        # 新项目用 ci 保证和 lock 一致；已有项目刷新用 install，避免清掉它自己的 node_modules
        sub = "ci" if lock.exists() and not existing else "install"
        print(f"npm {sub} …（用本机 npm 缓存；国内网络慢可先 npm config set registry https://registry.npmmirror.com）", flush=True)
        r = subprocess.run([npm, sub, "--prefer-offline", "--no-audit", "--no-fund", "--loglevel=error"], cwd=dest, env=env)
        if r.returncode:
            sys.exit(f"[error] npm {sub} 失败")
        reuse_browser(dest)
    style = a.style
    if not style:
        try:
            style = json.loads((dest / "storyboard.json").read_text(encoding="utf-8")).get("meta", {}).get("style")
        except Exception:
            style = None
    if style:
        subprocess.run([py, str(dest / "tools" / "apply_style.py"), style, "--project", str(dest)], check=False,
                       env=dict(env, PYTHONIOENCODING="utf-8"), cwd=dest)
    else:
        print("选风格：python tools/apply_style.py --list（默认 11 款）或 tools/recommend_style.py \"主题\"")
    print(f"项目已建好：{dest}\nPY={py}\n"
          f"下一步：python tools/prepare_bgm.py <你的音乐文件> [--start 0 --target 150]（只卡点，成片默认不混入）  或  python tools/silence.py（无文件）\n"
          f"要 mp4 里带 BGM：python tools/build.py --with-bgm（或 meta.bgmExport=\"include\"）")


if __name__ == "__main__":
    main()
