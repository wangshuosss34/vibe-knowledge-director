"""Render chosen frames, one per scene, or anchor neighborhoods as stills and tile them -> out/preview.jpg. Much faster than a full render;
use it after every scene edit. usage: python tools/preview.py --scenes | python tools/preview.py 120 360 1500"""
import argparse
import os
import shutil
import subprocess

from common import ROOT, die, load_json, utf8_stdout


def pick(tl):
    """One frame per scene, after its last event has settled, before the fade-out."""
    out = []
    for s in tl["scenes"]:
        evs = [e["f"] for e in s["events"].values()] + [x for e in s["events"].values() for x in e["fs"]]
        last = max(evs) if evs else 0
        f = min(s["dur"] - int(s["fadeOut"] * tl["fps"]) - 3, max(last + 40, s["dur"] // 2))
        out.append(s["from"] + max(0, f))
    return out


def anchor_rows(timeline):
    """Show each planned anchor with both neighboring frames and wider context."""
    margin = max(2, round(timeline["fps"] * 0.35))
    last_frame = timeline["frames"] - 1
    return [(name, [max(0, min(last_frame, frame + delta)) for delta in (-margin, -1, 0, 1, margin)])
            for name, frame in sorted(timeline.get("hits", {}).items(), key=lambda item: item[1])]


def main():
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("frames", nargs="*", type=int)
    ap.add_argument("--scenes", action="store_true", help="每个场景挑一帧")
    ap.add_argument("--anchors", action="store_true", help="每个音乐锚点抽五帧，对照实际动作，输出 anchors.jpg")
    ap.add_argument("--scale", type=float, default=0.5)
    a = ap.parse_args()
    tl = load_json(ROOT / "src" / "data" / "timeline.json")
    if a.anchors and (a.scenes or a.frames):
        ap.error("--anchors 请单独运行")
    anchors = anchor_rows(tl) if a.anchors else []
    if a.anchors and not anchors:
        die("没有音乐锚点：先生成拍点并重新构建，或传入要检查的帧号")
    labeled_frames = ([(f, name) for name, row in anchors for f in row] if anchors else
                      [(f, "") for f in sorted(set(a.frames + (pick(tl) if a.scenes or not a.frames else [])))])
    frames = sorted({f for f, _ in labeled_frames})
    if not frames or frames[0] < 0 or frames[-1] >= tl["frames"]:
        ap.error(f"帧号须在 0–{tl['frames'] - 1} 内")
    if not (ROOT / "public" / "audio" / "mix.wav").exists():
        die("没有 public/audio/mix.wav：先跑 python tools/build.py")
    d = ROOT / ".cache" / "preview"
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    tmp = ROOT / ".cache" / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, TMP=str(tmp), TEMP=str(tmp), TMPDIR=str(tmp))
    node = shutil.which("node") or die("找不到 node")
    r = subprocess.run([node, "tools/stills.mjs", str(d), str(a.scale), *map(str, frames)], cwd=ROOT, env=env)
    if r.returncode:
        die("渲染静帧失败（看上面的报错）")
    from PIL import Image, ImageDraw
    images = {}
    for frame in frames:
        with Image.open(d / f"still_{frame:05d}.png") as image:
            images[frame] = image.convert("RGB")
    width, height = images[frames[0]].size
    cols = 5 if anchors else (3 if len(labeled_frames) > 4 else 2)
    rows = (len(labeled_frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * width + (cols + 1) * 6, rows * height + (rows + 1) * 6), (40, 40, 40))
    for i, (frame, anchor) in enumerate(labeled_frames):
        image = images[frame].copy()
        scene = next((s["id"] for s in tl["scenes"] if s["from"] <= frame < s["from"] + s["dur"]), "")
        label = f"f{frame}  {frame / tl['fps']:.2f}s  {scene}"
        if anchor:
            label = f"{anchor}{' *' if i % cols == 2 else ''}  {label}"
        ImageDraw.Draw(image).text((8, 6), label, fill=(160, 230, 255))
        sheet.paste(image, (6 + (i % cols) * (width + 6), 6 + (i // cols) * (height + 6)))
    output = "anchors.jpg" if anchors else "preview.jpg"
    sheet.save(ROOT / "out" / output, quality=88)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"→ out/{output}（{len(labeled_frames)} 张，{len(frames)} 个不同帧）")


if __name__ == "__main__":
    main()
