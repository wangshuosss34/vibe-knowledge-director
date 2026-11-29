"""Reverse-engineer the rhythm and sound design of a reference video (or a BGM file).

    python <skill>/scripts/analyze_reference.py ref.mp4
    python <skill>/scripts/analyze_reference.py ref.mp4 --bgm bgm.mp3
    python <skill>/scripts/analyze_reference.py a.mp4 --bgm b.mp4 --json out/ref-a.json

Why: a hit video is not a template. Read its beat grid, how strictly its key visuals
land on that grid, where it goes dark/quiet before a reveal, and whether its SFX read
as clicks, whooshes or impacts. Then design the film from evidence, not a blanket rule.

Only numpy is required. ffmpeg is found from PATH, FFMPEG, Remotion or imageio-ffmpeg.
"""
import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

SR = 16000
HOP = 256
FRAME = 1024
VID_W, VID_H = 160, 90


# ---------------------------------------------------------------- io / ffmpeg
def ffmpeg():
    env = os.environ.get("FFMPEG")
    if env and Path(env).exists():
        return env
    hit = shutil.which("ffmpeg")
    if hit:
        return hit
    exe = "ffmpeg.exe" if os.name == "nt" else "ffmpeg"
    here = Path(__file__).resolve()
    for d in [Path.cwd(), *Path.cwd().parents, here.parent, *here.parents][:8]:
        for pat in ("node_modules/@remotion/compositor-*/" + exe, "node_modules/.remotion/**/" + exe):
            hits = glob.glob(str(d / pat), recursive=True)
            if hits:
                return hits[0]
    try:
        import imageio_ffmpeg

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        sys.exit("[error] 找不到 ffmpeg：装系统 ffmpeg，或 pip install imageio-ffmpeg，或设置 FFMPEG=路径")


def run(cmd, binary=False):
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode:
        msg = r.stderr.decode("utf-8", "replace")[-1200:]
        sys.exit(f"[error] ffmpeg 失败：\n{msg}")
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


def read_audio(src):
    """Mono float32 at 16 kHz + duration. WAV is read directly; everything else via ffmpeg."""
    src = str(src)
    if src.lower().endswith(".wav"):
        try:
            w = wave.open(src)
            sr, n, ch, sw = w.getframerate(), w.getnframes(), w.getnchannels(), w.getsampwidth()
            raw = w.readframes(n)
            w.close()
            if sw == 2:
                x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
            elif sw == 4:
                x = np.frombuffer(raw, np.int32).astype(np.float32) / 2147483648
            else:
                x = np.frombuffer(raw, np.uint8).astype(np.float32) / 128 - 1
            if ch > 1:
                x = x.reshape(-1, ch).mean(1)
            if sr != SR:
                x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x).astype(np.float32)
            return x.astype(np.float32), len(x) / SR
        except Exception:
            pass
    tmp = Path(tempfile.mkdtemp(prefix="vkv-ref-")) / "a.wav"
    run([ffmpeg(), "-nostdin", "-v", "error", "-y", "-i", src, "-vn", "-ac", "1", "-ar", str(SR),
         "-c:a", "pcm_s16le", str(tmp)])
    w = wave.open(str(tmp))
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    w.close()
    return x, len(x) / SR


def read_frames(src):
    """160x90 grey frames at the native frame rate, plus fps."""
    out = run([ffmpeg(), "-nostdin", "-v", "error", "-i", str(src), "-vf", f"scale={VID_W}:{VID_H}",
               "-pix_fmt", "gray", "-f", "rawvideo", "-"], binary=True)
    a = np.frombuffer(out, np.uint8)
    n = len(a) // (VID_W * VID_H)
    return a[: n * VID_W * VID_H].reshape(n, VID_H, VID_W).astype(np.float32)


# ---------------------------------------------------------------- audio features
def stft_mag(x):
    n = 1 + max(0, (len(x) - FRAME) // HOP)
    idx = np.arange(FRAME)[None, :] + HOP * np.arange(n)[:, None]
    mag = np.abs(np.fft.rfft(x[idx] * np.hanning(FRAME)[None, :], axis=1))
    return mag, np.fft.rfftfreq(FRAME, 1 / SR)


def onset_env(mag, freqs, lo=80, hi=7000):
    b = np.log1p(mag[:, (freqs >= lo) & (freqs < hi)] * 20)
    d = np.maximum(np.diff(b, axis=0, prepend=b[:1]), 0).sum(1)
    d -= d.mean()
    return d / (d.std() + 1e-9)


def tempo_candidates(env, fps=SR / HOP):
    e = env - env.mean()
    ac = np.correlate(e, e, "full")[len(e) - 1:]
    ac /= ac[0] + 1e-9
    best = []
    for bpm in np.arange(60, 181, 0.1):
        lag = 60 / bpm * fps
        if lag >= len(ac) - 1:
            continue
        v = 0.0
        for m, w in ((1, 1.0), (2, 0.5), (4, 0.5)):
            lm = lag * m
            if lm < len(ac) - 1:
                i, f = int(lm), lm - int(lm)
                v += w * (ac[i] * (1 - f) + ac[i + 1] * f)
        best.append((v, bpm))
    best.sort(reverse=True)
    # keep distinct tempos (avoid 112.8, 112.9, 113.0 filling the list)
    out = []
    for v, bpm in best:
        if all(abs(bpm - b) > 2 for _, b in out):
            out.append((v, bpm))
        if len(out) == 5:
            break
    return out, ac


def track_beats(env, bpm, tightness=100):
    period = 60 / bpm * (SR / HOP)
    n = len(env)
    e = env / (env.std() + 1e-9)
    score = np.full(n, -1e9)
    back = np.full(n, -1, dtype=int)
    lo, hi = max(1, int(period * 0.75)), int(period * 1.25)
    for t in range(n):
        best, bi = -1e9, -1
        for d in range(lo, hi + 1):
            p = t - d
            if p < 0:
                continue
            v = score[p] - tightness * np.log(d / period) ** 2
            if v > best:
                best, bi = v, p
        score[t] = e[t] + (best if bi >= 0 else 0)
        back[t] = bi
    tail = max(1, int(period * 8))
    end = int(np.argmax(score[-tail:])) + n - tail
    beats, t = [], end
    while t >= 0:
        beats.append(t)
        t = back[t]
    return np.array(sorted(beats)) / (SR / HOP)


def downbeat_phase(beats, low_energy):
    """4/4 assumed: pick the phase (0-3) whose beats carry the most low-band weight."""
    if len(beats) < 8:
        return 0
    score = []
    for ph in range(4):
        sel = beats[ph::4]
        idx = np.clip((sel * (SR / HOP)).astype(int), 0, len(low_energy) - 1)
        score.append(low_energy[idx].mean())
    return int(np.argmax(score))


# ---------------------------------------------------------------- visual features
def visual_events(frames, fps, top=12):
    if len(frames) < 3:
        return np.array([]), np.array([]), np.array([])
    diff = np.abs(np.diff(frames, axis=0)).mean((1, 2))
    bright = frames.mean((1, 2))
    order = np.argsort(diff)[::-1]
    pick = []
    for i in order:
        if 15 < i < len(diff) - 15 and all(abs(i - j) > fps * 0.45 for j in pick):
            pick.append(int(i))
        if len(pick) >= top:
            break
    return diff, bright, np.array(sorted(pick)) / fps


def spectral_signature(x, times, sig, freqs):
    """Mean spectrum around top events minus random control, per octave-ish band."""
    bands = [(30, 120), (120, 400), (400, 1500), (1500, 4000), (4000, 8000)]
    rng = np.random.default_rng(0)
    ctl = rng.uniform(1, max(1.1, len(x) / SR - 2), 30)
    masks = [(freqs >= lo) & (freqs < hi) for lo, hi in bands]

    def avg(tl):
        rows = []
        for t in tl:
            i = int(t * SR / HOP)
            rows.append(sig[max(0, i - 31): min(len(sig), i + 50)])
        n = min(len(r) for r in rows)
        return np.mean([r[:n] for r in rows], 0)

    E, C = avg(times), avg(ctl)
    out = {}
    for (lo, hi), m in zip(bands, masks):
        e, c = E[:, m].mean(1), C[:, m].mean(1)
        rel = (e - c) / (c + 1e-9)
        out[f"{lo}-{hi}"] = {k: round(float(rel[i]), 2)
                             for k, i in (("-0.3", 12), ("-0.1", 25), ("0", 31), ("+0.1", 37), ("+0.3", 50), ("+0.6", 69))}
    hi0 = out["4000-8000"]["0"]
    low0 = out["30-120"]["0"]
    lead = max(out["1500-4000"]["-0.1"], out["4000-8000"]["-0.1"])
    if low0 > 0.8 and low0 >= hi0:
        label = "impact（低频 30–120Hz 加重 + 宽带瞬态；也可能是音乐重音）"
    elif hi0 > 0.7 and out["4000-8000"]["+0.1"] < hi0 * 0.6:
        label = "click/tick（高频瞬态，0 处起、100ms 内收）"
    elif lead > 0.5 and out["1500-4000"]["+0.3"] > 0.2:
        label = "whoosh/riser（事件前 100ms 已起，拖到 +300ms）"
    elif low0 > 0.3:
        label = "impact（低频 30–120Hz 加重 + 宽带瞬态）"
    else:
        label = "music-led（关键画面没有明显专属音效，靠音乐本身）"
    return out, label


# ---------------------------------------------------------------- matching
def env_of(x):
    mag, f = stft_mag(x)
    e = onset_env(mag, f)
    return e


def env10(e):
    n = len(e) // 6
    return e[: n * 6].reshape(n, 6).mean(1)


def amp_env(x, rate=100):
    """Log level envelope at `rate` Hz; robust to mastering differences."""
    n = max(1, SR // rate)
    m = len(x) // n * n
    e = np.sqrt((x[:m].astype(np.float64) ** 2).reshape(-1, n).mean(1) + 1e-12)
    return np.log1p(e * 30)


def _wave_corr(a, b, lag):
    """Mean cosine correlation over up to four 8 s windows spread through a."""
    vals, win = [], int(8 * SR)
    for frac in (0.10, 0.35, 0.60, 0.85):
        i = int(frac * len(a))
        j = i + int(round(lag * SR))
        if i + win > len(a) or j < 0 or j + win > len(b):
            continue
        x = a[i:i + win].astype(np.float64)
        y = b[j:j + win].astype(np.float64)
        vals.append(float(x @ y / (np.linalg.norm(x) * np.linalg.norm(y) + 1e-9)))
    if not vals:
        return -1.0, []
    return float(np.mean(vals)), vals


def match_bgm(a, b):
    """Where does a start inside b? Coarse 100 Hz level envelope over every lag with >= 12 s of
    overlap, then waveform refinement. Returns (score, lag_seconds, window_scores).
    Score is the mean waveform correlation over four windows, so a shared track with different
    overlays still scores high while two different songs in the same key do not."""
    if len(a) < SR * 12 or len(b) < SR * 12:
        return 0.0, 0.0, [], 0.0
    ea, eb = amp_env(a), amp_env(b)
    ea -= ea.mean()
    eb -= eb.mean()
    rate, need = 100, 12 * 100
    peaks = []
    for lag in range(-(len(eb) - need), len(ea) - need + 1):
        if lag >= 0:
            x, y = ea[:len(ea) - lag], eb[lag:]
        else:
            x, y = ea[-lag:], eb[:len(eb) + lag]
        m = min(len(x), len(y))
        x, y = x[:m], y[:m]
        n = np.linalg.norm(x) * np.linalg.norm(y)
        if n < 1e-9:
            continue
        peaks.append((float(x @ y / n), lag / rate))
    peaks.sort(reverse=True)
    cand = []
    for s, t in peaks:
        if all(abs(t - u) > 0.8 for _, u in cand):
            cand.append((s, t))
        if len(cand) >= 6:
            break
    if all(abs(t) > 0.01 for _, t in cand):
        cand.append((0.0, 0.0))
    best = (-9.0, 0.0, [], 0.0)
    for cs, t in cand:
        for lag in np.arange(t - 0.30, t + 0.30 + 1e-9, 0.005):
            c, w = _wave_corr(a, b, float(lag))
            if c > best[0]:
                best = (c, float(lag), w, cs)
    return best

def band_sig(x):
    """24 log-spaced band levels at ~10 fps; captures timbre/instrumentation, not phase."""
    mag, f = stft_mag(x)
    edges = np.geomspace(60, 7000, 25)
    idx = np.clip(np.digitize(f, edges) - 1, 0, 23)
    rows = []
    for k in range(24):
        m = mag[:, idx == k]
        rows.append(np.log1p(m.mean(1) * 10) if m.shape[1] else np.zeros(len(mag)))
    S = np.stack(rows, 1)
    q = len(S) // 6 * 6
    return S[:q].reshape(-1, 6, 24).mean(1)


def band_score(a, b, lag):
    """Median over bands of the time-series correlation: high for the same recording/mix."""
    Sa, Sb = band_sig(a), band_sig(b)
    la = int(round(lag * 62.5 / 6))
    cs = []
    for k in range(24):
        x, y = Sa[:, k], Sb[:, k]
        if la >= 0:
            x2, y2 = x[:len(x) - la], y[la:]
        else:
            x2, y2 = x[-la:], y[:len(y) + la]
        m = min(len(x2), len(y2))
        x2, y2 = x2[:m], y2[:m]
        x2, y2 = x2 - x2.mean(), y2 - y2.mean()
        cs.append(float(x2 @ y2 / (np.linalg.norm(x2) * np.linalg.norm(y2) + 1e-9)))
    return float(np.median(cs))

# ---------------------------------------------------------------- report
def analyze(path, bgm_path=None, bpm_hint=None, top=12, json_path=None):
    x, dur = read_audio(path)
    mag, freqs = stft_mag(x)
    env = onset_env(mag, freqs)
    cands, ac = tempo_candidates(env)
    bpm = float(bpm_hint or cands[0][1])
    conf = float(cands[0][0])
    beats = track_beats(env, bpm)
    low = mag[:, (freqs >= 30) & (freqs < 120)].mean(1)
    phase = downbeat_phase(beats, low)
    downbeats = beats[phase::4]
    bar = 60 / bpm * 4

    rows = []
    rms = np.sqrt(np.convolve(x ** 2, np.ones(SR // 4) / (SR // 4), "same"))
    frames = None
    try:
        frames = read_frames(path)
    except SystemExit:
        pass
    if frames is not None and len(frames) > 30:
        diff, bright, ev = visual_events(frames, len(frames) / dur, top)
        offs = np.array([t - beats[np.argmin(np.abs(beats - t))] for t in ev]) if len(ev) else np.array([])
        lock = {
            "n": int(len(ev)),
            "within_3f": round(float((np.abs(offs) <= 0.100).mean()), 3) if len(offs) else None,
            "median_abs_ms": round(float(np.median(np.abs(offs)) * 1000), 1) if len(offs) else None,
        }
        pre = []
        for t in ev:
            i = int(t * len(frames) / dur)
            j = int(i - len(frames) / dur)
            if i < len(frames) / dur:
                continue
            pre.append({
                "t": round(float(t), 2),
                "offset_ms": round(float(t - beats[np.argmin(np.abs(beats - t))]) * 1000, 1) if len(beats) else None,
                "bright": round(float(bright[j:i].mean() / (np.median(bright) + 1e-9)), 2),
                "audio": round(float(rms[int((t - 1) * SR):int(t * SR)].mean() / (np.median(rms) + 1e-9)), 2),
            })
        sig, label = spectral_signature(x, ev, mag, freqs) if len(ev) else ({}, "n/a")
        rows = pre
    else:
        lock, sig, label = None, {}, "n/a"

    match = None
    if bgm_path:
        bx, bdur = read_audio(bgm_path)
        score, offset, wins, coarse = match_bgm(x, bx)
        band = band_score(x, bx, offset)
        same = bool(band >= 0.60 and coarse >= 0.55)
        match = {"file": Path(bgm_path).name, "score": round(score, 3), "offset_s": round(offset, 2),
                 "band_score": round(band, 3), "coarse": round(coarse, 3),
                 "same_track": same, "window_scores": [round(w, 2) for w in wins]}

    # 16 s beat grid, the window most storyboard work happens in
    g16 = [round(float(t), 3) for t in beats if t <= 16.01]

    data = {
        "file": Path(path).name, "duration_s": round(dur, 2), "bpm": bpm, "confidence": round(conf, 2),
        "beat_ms": round(60 / bpm * 1000, 1), "bar_s": round(bar, 2), "bars_in_16s": round(16 / bar, 2),
        "beat_grid_16s": g16, "downbeat_phase": phase, "downbeat_s": [round(float(t), 2) for t in downbeats[:12]],
        "tempo_candidates": [round(b, 1) for _, b in cands],
        "beat_lock_top_events": lock, "top_events": rows, "spectral_signature": sig, "sfx_read": label,
        "bgm_match": match,
    }

    print(f"文件      {data['file']}  {dur:.1f}s")
    print(f"节拍      {bpm:.1f} BPM（置信 {conf:.2f}，候选 {', '.join(map(str, data['tempo_candidates']))}）")
    print(f"          1 拍 {data['beat_ms']:.0f}ms · 1 小节 {bar:.2f}s · 16s ≈ {16 / bar:.2f} 小节")
    print(f"16s 拍点  {', '.join(f'{t:.2f}' for t in g16[:12])}{' …' if len(g16) > 12 else ''}")
    if lock:
        print(f"关键画面  {lock['n']} 个强事件；落在 ±3 帧（100ms）内 {lock['within_3f'] * 100:.0f}%，"
              f"中位偏差 {lock['median_abs_ms']:.0f}ms")
        for r in rows[:top]:
            print(f"          {r['t']:6.2f}s  偏差 {r['offset_ms']:+6.0f}ms  暗度 {r['bright']:.2f}×  前 1s 音量 {r['audio']:.2f}×")
        print(f"音效听感  {label}")
        if sig:
            print("          频段相对随机时刻的能量：" + " · ".join(
                f"{k} {v['0']:+.2f}" for k, v in sig.items()))
    if match:
        if match["same_track"]:
            print(f"BGM 比对  {match['file']}：同一录制（频带 {match['band_score']:.2f} / 包络 {match['coarse']:.2f} / 波形(最佳) {match['score']:.2f}），本片约从该曲 {match['offset_s']:+.2f}s 处开始")
        else:
            print(f"BGM 比对  {match['file']}：不是同一段音频（频带 {match['band_score']:.2f} / 包络 {match['coarse']:.2f} / 波形(最佳) {match['score']:.2f}，最接近 {match['offset_s']:+.2f}s）")
    if json_path:
        Path(json_path).parent.mkdir(parents=True, exist_ok=True)
        Path(json_path).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"→ {json_path}")
    return data


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="逆向参考视频的节拍、卡点严格度、留白与音效类型")
    ap.add_argument("file", help="参考视频 / 音频")
    ap.add_argument("--bgm", help="要比对的 BGM（音频或视频）")
    ap.add_argument("--bpm", type=float, help="已知 BPM（覆盖自动估计）")
    ap.add_argument("--top", type=int, default=12, help="取最强的几个画面事件（默认 12）")
    ap.add_argument("--json", dest="json_path", help="另存完整分析")
    a = ap.parse_args()
    analyze(a.file, a.bgm, a.bpm, a.top, a.json_path)


if __name__ == "__main__":
    main()