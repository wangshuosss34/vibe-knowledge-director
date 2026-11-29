"""Sound-effect restraint check. Reads out/sync_checks.json (written by build.py) and audits density:
BGM leads; Foley is optional punctuation, not wallpaper.
profiles: bgm-led (default) / standard / dense. storyboard meta.sfxProfile can set it.
usage: python tools/qc_sfx.py [--profile bgm-led|standard|dense] [--max10 N] [--max-min N]
exit: 0 = PASS/WARN, 1 = FAIL (a 10 s stretch is too dense, or > 2 sounds at one instant)"""
import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PROFILES = {
    "bgm-led": {"max10": 4, "warn10": 3, "max_min": 15, "quiet": 1.5,
                "name": "BGM 为主（拟音可选）", "range": "0–15 个/分钟，任意 10s ≤ 4"},
    "standard": {"max10": 8, "warn10": 6, "max_min": 30, "quiet": 0.75,
                 "name": "标准", "range": "8–30 个/分钟，任意 10s ≤ 8"},
    "dense": {"max10": 12, "warn10": 8, "max_min": 45, "quiet": 0,
              "name": "密集混剪", "range": "20–45 个/分钟，任意 10s ≤ 12"},
}


def utf8_stdout():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass


def main():
    utf8_stdout()
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", choices=tuple(PROFILES), default=None,
                    help="密度档位；缺省读 timeline.meta.sfxProfile，再缺省 bgm-led")
    ap.add_argument("--max10", type=int, default=None, help="覆盖：每 10 秒最多几个音效（超过 FAIL）")
    ap.add_argument("--warn10", type=int, default=None, help="覆盖：每 10 秒超过几个给 WARN")
    ap.add_argument("--max-min", type=int, default=None, help="覆盖：全片每分钟音效上限（含转场）")
    a = ap.parse_args()

    p = ROOT / "out" / "sync_checks.json"
    tl = ROOT / "src" / "data" / "timeline.json"
    if not p.exists():
        sys.exit("[error] 没有 out/sync_checks.json：先跑 python tools/build.py")
    d = json.loads(p.read_text(encoding="utf-8"))
    tld = json.loads(tl.read_text(encoding="utf-8")) if tl.exists() else {}
    meta = tld.get("meta") or {}
    profile = a.profile or meta.get("sfxProfile") or "bgm-led"
    if profile not in PROFILES:
        print(f"[warn] 未知 sfxProfile「{profile}」，按 bgm-led 检查")
        profile = "bgm-led"
    prof = PROFILES[profile]
    max10 = a.max10 if a.max10 is not None else prof["max10"]
    warn10 = a.warn10 if a.warn10 is not None else prof["warn10"]
    max_min = a.max_min if a.max_min is not None else prof["max_min"]
    sfx = d.get("sfx") or []
    silences = d.get("silences") or []
    dur = tld.get("duration") if tld else (max([s["t"] for s in sfx]) if sfx else 0)
    print(f"模式：{prof['name']}（{prof['range']}；profile={profile}）")

    if not sfx:
        verdict = "PASS"
        msg = "没有音效（纯画面 + BGM）。BGM 为主时这是合法选择；确认关键动作没有必须补的材质声即可。"
        print(f"{verdict}  {msg}")
        (ROOT / "out" / "sfx_report.txt").write_text(
            "\n".join([verdict, f"模式 {profile}", msg]) + "\n", encoding="utf-8")
        return

    times = sorted(s["t"] for s in sfx)
    n = len(sfx)
    per_min = n / max(dur / 60, 1e-6)

    # simultaneous layers (same instant, different types)
    by_t = defaultdict(list)
    for s in sfx:
        by_t[round(s["t"] * 1000)].append(s)
    layer_bad = [(t, v) for t, v in by_t.items() if len({x["type"] for x in v}) > 2]
    same_type = [(t, v) for t, v in by_t.items() if len(v) != len({x["type"] for x in v})]

    # busiest 10 s window (start at each sfx time)
    busy = (0, 0.0, 0.0)
    for t0 in times:
        c = sum(1 for t in times if t0 <= t < t0 + 10)
        if c > busy[0]:
            busy = (c, t0, t0 + 10)

    # quiet stretches
    gaps = [b - a for a, b in zip(times, times[1:])]
    longest = max(gaps) if gaps else 0
    quiet10 = 0
    total10 = max(int(dur // 10), 1)
    for i in range(total10):
        lo, hi = i * 10, (i + 1) * 10
        if not any(lo <= t < hi for t in times):
            quiet10 += 1

    fails, warns = [], []
    if busy[0] > max10:
        fails.append(f"{busy[1]:.1f}–{busy[2]:.1f}s 有 {busy[0]} 个音效（> {max10}）：这段像音效展示，删掉非语义的，或拉开到拍上隔一拍")
    elif busy[0] > warn10:
        warns.append(f"{busy[1]:.1f}–{busy[2]:.1f}s 有 {busy[0]} 个音效（> {warn10}）：确认每一个都对应画面里的语义事件")
    if per_min > max_min:
        warns.append(f"全片 {n} 个音效 / {dur:.0f}s = {per_min:.0f} 个每分钟（> {max_min}；本档 {prof['range']}）：先删装饰音，只留材质/重量/揭晓")
    if layer_bad:
        fails.append("同一时刻有 3 种以上不同音效：" + "、".join(f"{t/1000:.2f}s {len({x['type'] for x in v})} 种" for t, v in layer_bad[:4]))
    if same_type:
        warns.append("同一时刻重复同一音型（会加倍变响，不是叠层）：" + "、".join(f"{t/1000:.2f}s {v[0]['type']}" for t, v in same_type[:4]))
    quiet_min = max(1, int((dur / 60) * prof["quiet"])) if prof["quiet"] else 0
    if quiet_min and dur >= 20 and quiet10 < quiet_min:
        warns.append(f"全静音 10s 段 {quiet10}/{total10}（本档建议 ≥{quiet_min}）：BGM 为主时，多留几段只有音乐/画面，标点才显得重")
    if len(silences) > 3:
        warns.append(f"静默前摇 {len(silences)} 处（建议 ≤3）：只留给全片最重要的 1–3 次揭示，段段静音会变成套路")
    elif silences:
        print("静默前摇：" + "、".join(f"{s['t']:.2f}s" for s in silences[:6]))

    kinds = Counter(s["type"] for s in sfx)
    trans = sum(1 for s in sfx if (s.get("cue") or "").endswith((".in", ".out")))
    print(f"音效 {n} 个 / {dur:.1f}s = {per_min:.0f} 个/分钟（其中转场自动音效 {trans} 个）")
    print("类型：" + "、".join(f"{k}×{v}" for k, v in kinds.most_common(8)))
    print(f"最密 10s：{busy[1]:.1f}–{busy[2]:.1f}s，{busy[0]} 个；最长静默 {longest:.1f}s；全静音 10s 段 {quiet10}/{total10}")
    for f in fails:
        print("[FAIL]", f)
    for w in warns:
        print("[warn]", w)
    verdict = "FAIL" if fails else ("WARN" if warns else "PASS")
    print(f"{verdict}  " + ("音效密度克制，标点清楚。" if verdict == "PASS" else "按上面的提示改 storyboard 的 events.sfx。"))
    (ROOT / "out" / "sfx_report.txt").write_text(
        f"{verdict}\n模式 {profile}\n音效 {n} / {dur:.1f}s = {per_min:.0f}/min\n最密 {busy[0]} in 10s @ {busy[1]:.1f}s\n"
        + "\n".join(f"FAIL {x}" for x in fails) + "\n" + "\n".join(f"WARN {x}" for x in warns), encoding="utf-8")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()