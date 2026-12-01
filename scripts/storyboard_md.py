"""Export a plain Markdown storyboard from the compiled timing and director notes."""
from collections import defaultdict
from pathlib import Path
import re

MARKER = "<!-- vibe-knowledge-director: generated storyboard -->"
TRANSITIONS = {"cut": "硬切", "flash": "闪白切入", "fade": "叠化", "black": "经黑场过渡", "blur": "模糊切换",
               "pan": "镜头移入", "push": "推入", "whip": "甩镜", "zoom": "推进切入", "wipe": "划入",
               "iris": "圆形展开", "rise": "向上交接", "glitch": "故障效果切换"}
SOUND_NAMES = {"tap": "轻敲", "click": "短点击", "ui_tick": "电子点声", "glass": "玻璃轻响", "clink": "金属轻碰",
               "stamp": "盖印", "confirm": "确认提示音", "chime": "清脆铃音", "bell": "轻铃", "thud": "闷响",
               "swish": "掠过声", "whoosh": "气流声", "hit": "重击", "glide": "滑音", "shatter": "碎裂声"}


def cell(value: object) -> str:
    text = re.sub(r"\s*<br\s*/?>\s*", "；", str(value), flags=re.IGNORECASE)
    text = "；".join(part.strip() for part in text.splitlines() if part.strip())
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\\", "\\\\").replace("|", "\\|")


def timecode(seconds: float) -> str:
    minute, centiseconds = divmod(round(seconds * 100), 6000)
    second, centisecond = divmod(centiseconds, 100)
    return f"{minute:02}:{second:02}.{centisecond:02}"


def write_storyboard(root: Path, storyboard: dict, timeline: dict, subtitles: list, sounds: list) -> Path:
    """Refresh the generated storyboard and preserve hand-authored Markdown."""
    path = root / "storyboard.md"
    if path.exists():
        with path.open(encoding="utf-8-sig") as original:
            if original.readline().rstrip("\r\n") != MARKER:
                path = root / "out" / "storyboard.timeline.md"
    fps = timeline["fps"]
    meta = storyboard.get("meta", {})
    rows = [MARKER, f"# {cell(meta.get('title') or meta.get('topic') or '分镜表')} · 分镜审阅表", "",
            f"{timeline['width']} × {timeline['height']} · {fps} fps · {timecode(timeline['frames'] / fps)}", "",
            "位置按成片时间标记。字幕列给出实际出现区间，留白行也可安排单独的画面动作。音效时间对应计划落点。", "",
            "| 位置 | 字幕 | 画面设计 | 动效与转场感觉 | 关键音效 |", "| --- | --- | --- | --- | --- |"]
    subtitles_by_scene = defaultdict(list)
    for authored, compiled in zip(subtitles, timeline["subs"]):
        subtitles_by_scene[authored["scene"]].append(compiled)
    sounds = sorted(sounds, key=lambda sound: sound["t"])

    for raw, scene in zip(storyboard["scenes"], timeline["scenes"]):
        first, end = scene["from"], scene["from"] + scene["dur"]
        if first >= end:
            continue
        direction = raw.get("direction")
        if not isinstance(direction, dict):
            direction = {}
        beats = {first: {}}
        for beat in direction.get("beats") or []:
            frame = first + round(float(beat["at"]) * fps)
            if first <= frame < end:
                beats[frame] = beat
        captions = subtitles_by_scene[scene["id"]]
        # Authored beats carry their own visual changes. A scene without beats is divided by subtitle entries.
        if len(beats) == 1:
            for sub in captions[1:]:
                if first < sub["from"] < end:
                    beats.setdefault(sub["from"], {})
        boundaries = sorted([*beats, end])
        for i, (start, stop) in enumerate(zip(boundaries, boundaries[1:])):
            beat = beats[start]
            current_captions = [sub for sub in captions if start <= max(first, sub["from"]) < stop]
            caption_text = [f"{timecode(sub['from'] / fps)}–{timecode(sub['to'] / fps)} {sub['zh']}" for sub in current_captions]
            if not caption_text and any(sub["from"] < start < sub["to"] for sub in captions):
                caption_text.append("上句继续")
            shot = beat.get("visual")
            if not shot and i == 0:
                shot = direction.get("visual") or direction.get("purpose") or direction.get("evidence")
            if not shot and i == 0:
                props = scene.get("props", {})
                shot = props.get("title") or props.get("label") or "（待补画面设计）"
            motion = beat.get("action") or (direction.get("action") if i == 0 else "")
            handoff = beat.get("handoff") or (direction.get("handoff") if i == 0 else "")
            if not handoff and i == 0 and scene.get("in"):
                kind = scene["in"]["type"]
                handoff = TRANSITIONS.get(kind, kind)
            audio = [f"{timecode(s['t'])} {SOUND_NAMES.get(s['type'], s['type'])}" for s in sounds if start / fps <= s["t"] < stop / fps]
            sound_note = beat.get("sound") or (direction.get("sound") if i == 0 else "")
            if sound_note:
                audio.append(sound_note)
            motion_text = "。".join(str(item).strip().rstrip("。") for item in (motion, handoff) if item and item != shot)
            columns = [f"{timecode(start / fps)}–{timecode(stop / fps)}", "；".join(caption_text), shot or "沿用上一个画面",
                       motion_text, "；".join(dict.fromkeys(audio))]
            rows.append("| " + " | ".join(cell(value) if value else "—" for value in columns) + " |")
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")
    return path
