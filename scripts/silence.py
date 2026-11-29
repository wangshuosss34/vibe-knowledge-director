"""Create a silent music bed + neutral beat grid for caption-only films (no BGM).

Use when the film will get its music from the platform (Douyin/剪映) or when the user
has no track yet. The engine still needs a grid for scene cuts; this gives it a steady
90 BPM grid and silence, so `tools/build.py` can mix SFX only.

usage: python tools/silence.py --seconds 120 [--bpm 90]
Writes analysis/bgm.wav + analysis/beats.json.
"""
import argparse

import numpy as np

from common import ROOT, SR, save_json, utf8_stdout, write_wav


def nearest(ts, t):
    return min(ts, key=lambda x: abs(x - t))


def main():
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=float, default=120.0)
    ap.add_argument("--bpm", type=float, default=90.0)
    a = ap.parse_args()
    d = float(a.seconds)
    if not 5 <= d <= 600:
        raise SystemExit("--seconds 需在 5–600 之间")
    period = 60.0 / a.bpm
    beats = [round(i * period, 4) for i in range(int(d / period) + 1)]
    downbeats = beats[::4]
    safe = [b for b in downbeats if b <= d - 0.3] or [0.0]
    hits = {
        "title": nearest(safe, min(7.0, max(2.0, d * 0.06))),
        "reveal": nearest(safe, d * 0.45),
        "twist": nearest(safe, d * 0.72),
        "end": nearest(safe, d * 0.95),
    }
    sections = [
        {"name": "flow", "from": 0.0, "to": round(d * 0.45, 3)},
        {"name": "build", "from": round(d * 0.45, 3), "to": round(d * 0.60, 3)},
        {"name": "flow", "from": round(d * 0.60, 3), "to": round(d * 0.90, 3)},
        {"name": "outro", "from": round(d * 0.90, 3), "to": d},
    ]
    analysis = ROOT / "analysis"
    analysis.mkdir(parents=True, exist_ok=True)
    write_wav(analysis / "bgm.wav", SR, np.zeros((int(round(d * SR)), 2), np.float32))
    save_json(analysis / "beats.json", {
        "file": "analysis/bgm.wav", "source": "silence", "duration": d, "bpm": round(a.bpm, 2),
        "key": "C major", "beats": beats, "downbeats": downbeats, "accents": [], "sections": sections,
        "silences": [], "energy": [], "hits": hits,
    })
    print(f"无配乐底轨：{d:.2f}s · {a.bpm:.0f} BPM 网格 · {len(beats)} 拍 / {len(downbeats)} 小节")
    print(f"叙事锚点（人工）：{', '.join(f'{k} {v:.2f}s' for k, v in hits.items())}")
    print("→ analysis/bgm.wav（静音）, analysis/beats.json；接着跑 tools/build.py")


if __name__ == "__main__":
    main()