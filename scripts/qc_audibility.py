"""Measure cue audibility against BGM and make a local playback-check WAV."""
import argparse
from pathlib import Path

import numpy as np
from scipy import signal

from common import active_rms, db, die, load_json, read_wav, undb, utf8_stdout, write_wav
from mix import BGM_RMS_DB, limit

REVIEW_BGM_RMS_DB = BGM_RMS_DB + 3.0
WEAK_CUE_DB = -8.0


def fit_audio(path, sample_rate, length):
    rate, audio = read_wav(path)
    if rate != sample_rate:
        ratio = np.gcd(rate, sample_rate)
        audio = signal.resample_poly(audio, sample_rate // ratio, rate // ratio, axis=0).astype(np.float32)
    if len(audio) < length:
        audio = np.pad(audio, ((0, length - len(audio)), (0, 0)))
    return audio[:length]


def stronger_window(sfx, music, start, rate):
    """Compare both buses in the same 30 ms window, near the strongest cue attack."""
    window = round(0.030 * rate)
    masks = []
    for offset in range(0, round(0.121 * rate), round(0.010 * rate)):
        left = start + offset
        right = left + window
        if 0 <= left < right <= len(sfx):
            masks.append((float(np.sqrt(np.mean(sfx[left:right] ** 2))), left, right))
    if not masks:
        return None
    transient, left, right = max(masks, key=lambda block: block[0])
    bed = float(np.sqrt(np.mean(music[left:right] ** 2)))
    return float(db(transient)), float(db(bed))


def main():
    utf8_stdout()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bgm-rms", type=float, default=REVIEW_BGM_RMS_DB,
                        help="模拟后期添加音乐时的有效 RMS dBFS，默认 %(default)s。内嵌 BGM 模式直接检查分轨。")
    parser.add_argument("--cue", action="append", default=[], help="只检查指定的 scene.event。可重复使用，覆盖自动选择。")
    args = parser.parse_args()
    timeline = load_json(Path("src/data/timeline.json"))
    beats = load_json(Path("analysis/beats.json"))
    events = load_json(Path("out/sync_checks.json"))["sfx"]
    include = timeline.get("meta", {}).get("bgmExport") == "include"
    output = Path("out/sfx_audibility.txt")
    master_path = Path("public/audio/mix.wav")
    report = []
    if not events:
        report.append("[INFO] 无拟音事件。")
    if events and (not master_path.is_file() or master_path.stat().st_mtime_ns < Path("out/sync_checks.json").stat().st_mtime_ns):
        die("音轨缺失或早于时间线，请先重新构建音轨。")
    if events:
        rate, master = read_wav(master_path)
        if include:
            sfx_path, bed_path = master_path.with_name("mix_sfx.wav"), master_path.with_name("mix_bgm.wav")
            if not all(path.is_file() and path.stat().st_mtime_ns >= master_path.stat().st_mtime_ns
                       for path in (sfx_path, bed_path)):
                die("内嵌 BGM 模式请用同一导出策略运行 build.py --stems，然后重查。")
            effects = fit_audio(sfx_path, rate, len(master))
            music = fit_audio(bed_path, rate, len(master))
            report.append("检查内嵌 BGM 分轨。试听使用实际成片音轨 public/audio/mix.wav。")
        else:
            effects = master
            bgm_path = Path(beats.get("file", "analysis/bgm.wav"))
            music = fit_audio(bgm_path, rate, len(master))
            ref_rms = active_rms(music.mean(axis=1), rate)
            if ref_rms > 1e-6:
                music *= undb(args.bgm_rms) / ref_rms
                preview, _ = limit(music + effects)
                write_wav(".cache/sfx_bgm_review.wav", rate, preview)
                report.append(f"按后加音乐 {args.bgm_rms:.1f} dBFS 模拟。试听文件 .cache/sfx_bgm_review.wav 仅供本机检查。")
            else:
                report.append("[INFO] 参考音轨静音，只检查拟音是否存在。")
        sos = signal.butter(2, (650, min(5500, rate * .45)), "bandpass", fs=rate, output="sos")
        sfx_mono = signal.sosfilt(sos, effects.mean(axis=1))
        music_mono = signal.sosfilt(sos, music.mean(axis=1))
        focus = [event for event in events if event.get("audioFocus")]
        check = [event for event in events if event["cue"] in args.cue] if args.cue else (focus or events)
        if args.cue:
            missing = set(args.cue) - {event["cue"] for event in check}
            if missing:
                die(f"找不到拟音事件：{', '.join(sorted(missing))}")
        for cue, t in sorted({(event["cue"], event["t"]) for event in check}, key=lambda entry: (entry[1], entry[0])):
            reading = stronger_window(sfx_mono, music_mono, round(t * rate), rate)
            if reading is None or reading[0] < -65:
                report.append(f"[WARN] {t:7.2f}s {cue} 的落点附近没有清晰拟音波形。")
                continue
            cue_db, bgm_db = reading
            if bgm_db > -65:
                margin = cue_db - bgm_db
                status = "WARN" if margin < WEAK_CUE_DB else "OK"
                report.append(f"[{status}] {t:7.2f}s {cue} | 拟音 {cue_db:.1f} dBFS | BGM {bgm_db:.1f} dBFS | 差值 {margin:+.1f} dB")
            else:
                report.append(f"[OK] {t:7.2f}s {cue} | 拟音 {cue_db:.1f} dBFS | 音乐在该处很轻")
    report.append("电平差用来定位掩蔽风险。请在普通音量下试听主动作，核对实际听感。")
    output.parent.mkdir(exist_ok=True)
    output.write_text("\n".join(report) + "\n", encoding="utf-8")
    print("\n".join(report))


if __name__ == "__main__":
    main()
