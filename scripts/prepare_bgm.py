"""Analyse a reference BGM: beats, downbeats, sections, hits, key. The track is reference-only by default —
build.py syncs the film to it but exports SFX only, so the user can add platform music on Douyin/剪映.
usage: python tools/prepare_bgm.py <music file> [--start SECONDS] [--target SECONDS] [--mode continuous|splice]
No BGM? run tools/silence.py instead. Writes analysis/bgm.wav (48 kHz stereo), analysis/beats.json, analysis/bgm_map.png.
To hear the track inside the mp4, set meta.bgmExport="include" (or build.py --with-bgm) after selecting the excerpt."""
import argparse
import math
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy import signal

from analyze import analyze, plot_map, summary
from common import ROOT, die, read_wav, save_json, to_wav, utf8_stdout, write_wav


def bar_feats(x, sr, downs):
    f, t, Z = signal.stft(x, sr, nperseg=4096, noverlap=4096 - 1024, boundary=None, padded=False)
    S = np.abs(Z)
    pc = (np.round(12 * np.log2(np.maximum(f, 1) / 440.0)) % 12).astype(int)
    sel = (f > 60) & (f < 5000)
    edges = np.searchsorted(f, np.geomspace(40, 12000, 13))
    out = []
    for a, b in zip(downs[:-1], downs[1:]):
        s = S[:, (t >= a) & (t < b)]
        if s.shape[1] == 0:
            out.append(np.zeros(24))
            continue
        ch = np.array([s[sel & (pc == k)].sum() for k in range(12)])
        be = np.log1p(np.array([s[i:j].sum() for i, j in zip(edges[:-1], edges[1:])]))
        out.append(np.concatenate([ch / (np.linalg.norm(ch) + 1e-9), be / (np.linalg.norm(be) + 1e-9)]))
    return np.array(out)


def fit(st, sr, b, target):
    """Cut (or repeat) a middle stretch so that out = st[:p] + st[q:], q - p = dur - target, p and q on downbeats."""
    dur = len(st) / sr
    shift = dur - target
    downs = np.array(b["downbeats"])
    if len(downs) < 8:
        print("[warn] 小节线太少，不做时长适配")
        return st, None
    F = bar_feats(st.mean(1), sr, downs)
    bar = float(np.median(np.diff(downs)))
    best = None
    for i in range(1, len(downs) - 1):
        p = downs[i]
        if not (0.15 * dur < p < 0.85 * dur):
            continue
        for j in range(1, len(downs) - 1):
            q = downs[j]
            if j == i or abs((q - p) - shift) > bar * 0.75 or not (0.1 * dur < q < 0.9 * dur):
                continue
            s = 0.5 * (F[i] @ F[j]) + 0.5 * (F[i - 1] @ F[j - 1])
            if best is None or s > best[0]:
                best = (s, p, q)
    if best is None:
        print(f"[warn] 找不到合适的跳点（差 {shift:+.1f}s），保持原长")
        return st, None
    s, p, q = best
    ip, iq, n = int(p * sr), int(q * sr), int(0.05 * sr)
    head, tail = st[:ip].copy(), st[iq:]
    th = np.linspace(0, np.pi / 2, n)[:, None]
    head[-n:] = head[-n:] * np.cos(th) + st[iq - n:iq] * np.sin(th)
    out = np.concatenate([head, tail])
    info = {"cut_at": round(p, 3), "resume_from": round(q, 3), "similarity": round(float(s), 3),
            "original_duration": round(dur, 3), "duration": round(len(out) / sr, 3)}
    print(f"时长适配：在 {p:.2f}s 处接到原曲 {q:.2f}s（相似度 {s:.2f}），{dur:.1f}s → {len(out)/sr:.1f}s")
    return out, info


def continuous_excerpt(audio, sample_rate, start, target):
    """Select one interval without moving any beat relative to the source."""
    first = round(start * sample_rate)
    last = len(audio) if target is None else first + round(target * sample_rate)
    if first >= len(audio) or last > len(audio) or last <= first:
        available = max(0, len(audio) - first) / sample_rate
        raise ValueError(f"从 {start:.3f}s 起只剩 {available:.3f}s，无法取所需片段。调整 --start、--target 或换曲。")
    return audio[first:last], {"mode": "continuous", "start": first / sample_rate, "end": last / sample_rate}


def main():
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("src", nargs="?", help="音乐文件；也可把音乐放到 assets/bgm/default.mp3")
    ap.add_argument("--target", type=float, help="目标片长（秒）；默认选取连续片段")
    ap.add_argument("--start", type=float, default=0.0, help="连续片段在参考文件中的起点（秒）；非零时发布也要裁掉同样开头")
    ap.add_argument("--mode", choices=("continuous", "splice"), default="continuous",
                    help="连续选段，或显式允许在小节线上剪接/循环")
    a = ap.parse_args()
    if not math.isfinite(a.start) or a.start < 0:
        ap.error("--start 必须是非负有限秒数")
    if a.target is not None and (not math.isfinite(a.target) or a.target <= 0):
        ap.error("--target 必须是正的有限秒数")
    if a.mode == "splice" and (a.target is None or a.start):
        ap.error("--mode splice 需要 --target，且不能同时用非零 --start")
    if not a.src:
        cands = [ROOT / "assets" / "bgm" / "default.mp3", Path(__file__).resolve().parent.parent / "assets" / "bgm" / "default.mp3"]
        a.src = next((str(c) for c in cands if c.exists()), None)
        if not a.src:
            die("没有默认 BGM。传入本地音乐文件，或用 python tools/silence.py --seconds 120 --bpm 90。")
        print(f"使用默认 BGM：{a.src}")

    wav = ROOT / "analysis" / "bgm.wav"
    wav.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="bgm-", dir=wav.parent) as work:
        decoded = Path(work) / "decoded.wav"
        to_wav(a.src, decoded)
        sr, st = read_wav(decoded)
        source_total = len(st) / sr
        info = None
        if a.mode == "continuous":
            try:
                st, source_segment = continuous_excerpt(st, sr, a.start, a.target)
            except ValueError as error:
                die(str(error))
            print(f"连续选段：参考文件 {source_segment['start']:.3f}–{source_segment['end']:.3f}s")
            if source_total - source_segment["end"] > 0.2 * source_total:
                print(f"[warn] 只用到原曲 {source_segment['end']:.1f}/{source_total:.1f}s，结尾可能被截掉；可用 --start 选更完整的段落，或改用 --mode splice。")
            if source_segment["start"] > 0:
                print(f"[warn] 片内 0s 对应参考文件 {source_segment['start']:.3f}s；发布时平台音乐也要先裁掉这段开头。")
            b = analyze(st, sr)
        else:
            source_segment = {"mode": "splice"}
            b = analyze(st, sr)
            if abs(b["duration"] - a.target) > 0.03 * a.target:
                st, info = fit(st, sr, b, a.target)
                if info:
                    b = analyze(st, sr)
            if not info:
                source_segment = {"mode": "continuous", "start": 0.0, "end": len(st) / sr}
        write_wav(decoded, sr, st)
        plot_map(b, ROOT / "analysis" / "bgm_map.png")
        b.pop("_plot")
        b["file"] = "analysis/bgm.wav"
        b["src"] = str(a.src)
        b["source_segment"] = source_segment
        if info:
            b["fit"] = info
        staged_beats = Path(work) / "beats.json"
        save_json(staged_beats, b)
        decoded.replace(wav)
        staged_beats.replace(wav.parent / "beats.json")
    print(summary(b))
    print("→ analysis/beats.json, analysis/bgm.wav（安装 matplotlib 时另出 bgm_map.png）")
    print("参考 BGM 默认不混入成片；需要带音乐时用 build.py --with-bgm。")
    if info:
        print("[warn] 配乐已剪接。试听或发布时使用同一条剪接后的音轨。")


if __name__ == "__main__":
    main()
