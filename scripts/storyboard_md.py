"""Export the compiled scene timing as a reviewable storyboard."""
from codecs import BOM_UTF8
from collections import defaultdict
from html import escape
from pathlib import Path

MARKER = "<!-- vibe-knowledge-director: generated storyboard -->"
DIRECTION_FIELDS = (("purpose", "本镜作用"), ("visual", "主体"), ("action", "动作"),
                    ("evidence", "画面证据"), ("handoff", "镜头衔接"), ("sound", "声音意图"))


def cell(text: object) -> str:
    escaped = escape(str(text), quote=False).replace("\\", "\\\\").replace("|", "\\|")
    return "<br>".join(escaped.splitlines())


def write_storyboard(root: Path, storyboard: dict, timeline: dict, subtitles: list, sounds: list) -> Path:
    """Refresh the generated storyboard and preserve hand-authored Markdown."""
    path = root / "storyboard.md"
    if path.exists():
        with path.open("rb") as original:
            prefix = original.read(len(MARKER) + len(BOM_UTF8) + 2).removeprefix(BOM_UTF8)
        if prefix.splitlines()[:1] != [MARKER.encode("ascii")]:
            path = root / "out" / "storyboard.timeline.md"
    fps = timeline["fps"]
    meta = storyboard.get("meta", {})
    rows = [MARKER, f"# {cell(meta.get('title') or meta.get('topic') or '分镜表')}", "",
            f"{timeline['width']} × {timeline['height']} · {fps} FPS · {timeline['frames'] / fps:.2f} 秒", "",
            "此表由 `storyboard.json` 和已构建的时间线生成。修改 JSON 后重新运行 `tools/build.py`。",
            "事件时间表示计划落点，审片时对照画面核实。", "",
            "| 时间与场次 | 导演分镜 | 字幕 | 入场与事件 | 音效计划 |",
            "|---|---|---|---|---|"]
    subtitles_by_scene = defaultdict(list)
    for authored, compiled in zip(subtitles, timeline["subs"]):
        text = f"{compiled['from'] / fps:.2f}–{compiled['to'] / fps:.2f}s {cell(compiled['zh'])}"
        subtitles_by_scene[authored["scene"]].append(text)

    for raw, scene in zip(storyboard["scenes"], timeline["scenes"]):
        first, end = scene["from"], scene["from"] + scene["dur"]
        direction = raw.get("direction")
        if not isinstance(direction, dict):
            direction = {}
        notes = [f"**{label}** {cell(direction[key])}" for key, label in DIRECTION_FIELDS if direction.get(key)]
        timing = []
        if scene["in"]:
            timing.append(f"{cell(scene['in']['type'])} {scene['in']['f0'] / fps:.2f}–{scene['in']['f1'] / fps:.2f}s")
        if raw.get("anchor") is not None:
            timing.append(f"锚点 {cell(raw['anchor'])}")
        for name, event in sorted(scene["events"].items(), key=lambda item: item[1]["f"]):
            frame = first + event["f"]
            detail = f"{cell(name)} {frame / fps:.2f}s（第 {frame} 帧）"
            if event["fs"]:
                detail += f" ×{len(event['fs'])}"
            timing.append(detail)
        sound_types = dict.fromkeys(sound["type"] for sound in sounds if first / fps <= sound["t"] < end / fps)
        columns = [f"{first / fps:.2f}–{end / fps:.2f}s **{cell(scene['id'])}**", "<br>".join(notes),
                   "<br>".join(subtitles_by_scene[scene['id']]), "<br>".join(timing),
                   "、".join(cell(sound_type) for sound_type in sound_types)]
        rows.append("| " + " | ".join(value or "—" for value in columns) + " |")
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")
    return path
