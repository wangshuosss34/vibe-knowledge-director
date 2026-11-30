"""Render the main film, a range sample, or an opt-in half-size debug overlay.
usage: python tools/render.py [--debug] [--only main|debug] [--frames 0-299] [--concurrency N]"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

from common import ROOT, die, utf8_stdout


def env():
    tmp = ROOT / ".cache" / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    e = dict(os.environ)
    for k in ("TMP", "TEMP", "TMPDIR"):
        e[k] = str(tmp)
    e.setdefault("npm_config_cache", str(ROOT / ".cache" / "npm"))
    return e


def browser_executable():
    """Prefer an installed Remotion shell; else a local Chrome/Edge so the first run does not download."""
    be = os.environ.get("REMOTION_BROWSER_EXECUTABLE")
    if be:
        return be
    shell = ROOT / "node_modules" / ".remotion" / "chrome-headless-shell" / "chrome-headless-shell-win64" / "chrome-headless-shell.exe"
    if shell.exists():
        return None
    for c in ("C:/Program Files/Google/Chrome/Application/chrome.exe",
              "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
              "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
              "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/usr/bin/google-chrome",
              "/usr/bin/chromium",
              "/usr/bin/chromium-browser"):
        if Path(c).exists():
            return c
    return None


def main():
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--debug", action="store_true", help="同时渲染半尺寸调试片（带帧号/拍点）；默认不渲染，省时间")
    ap.add_argument("--only", choices=["main", "debug"])
    ap.add_argument("--frames", help="例如 0-299，渲染短样到 out/sample.mp4，调试短样到 out/debug-sample.mp4")
    ap.add_argument("--concurrency", type=int)
    a = ap.parse_args()
    tl, sb, mixw = ROOT / "src" / "data" / "timeline.json", ROOT / "storyboard.json", ROOT / "public" / "audio" / "mix.wav"
    if not mixw.exists():
        die("没有 public/audio/mix.wav：先跑 python tools/build.py")
    if sb.exists() and sb.stat().st_mtime > tl.stat().st_mtime:
        die("storyboard.json 比 timeline.json 新：先重跑 python tools/build.py")
    npx = shutil.which("npx") or shutil.which("npx.cmd")
    if not npx:
        die("找不到 npx（需要 Node.js 18+）")
    jobs = [("Main", "out/final.mp4", [])]
    if a.debug:
        jobs.append(("Debug", "out/debug.mp4", ["--scale=0.5"]))
    if a.only:
        if a.only == "debug" and not a.debug:
            jobs = [("Debug", "out/debug.mp4", ["--scale=0.5"])]
        else:
            jobs = [j for j in jobs if j[0].lower() == a.only]
    if a.frames:
        jobs = [(comp, "out/sample.mp4" if comp == "Main" else "out/debug-sample.mp4", extra)
                for comp, _, extra in jobs]
    browser = browser_executable()
    print(f"browser: {browser or 'Remotion-managed Chrome Headless Shell'}", flush=True)
    for comp, out, extra in jobs:
        cmd = [npx, "remotion", "render", comp, out, "--log=info", *extra]
        if browser:
            cmd.append(f"--browser-executable={browser}")
        if a.frames:
            cmd.append(f"--frames={a.frames}")
        # Remotion's default (half the cores) runs out of RAM on world-heavy films; 3 tabs is safe on 8–16 GB machines
        cmd.append(f"--concurrency={a.concurrency or 3}")
        print(">", " ".join(cmd[1:]), flush=True)
        r = subprocess.run(cmd, cwd=ROOT, env=env())
        if r.returncode:
            sys.exit(r.returncode)
    shutil.rmtree(ROOT / ".cache" / "tmp", ignore_errors=True)
    print("→ " + ", ".join(j[1] for j in jobs))


if __name__ == "__main__":
    main()
