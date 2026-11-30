import { AbsoluteFill, useCurrentFrame } from "remotion";
import { easeInOutCubic, ramp } from "../lib/anim";
import { FPS, TL } from "../lib/timeline";
import { C, FONT, H, SIZE } from "../lib/theme";

const FADE = Math.round(0.2 * FPS);

/** Named accents for highlighted words. Keep the brand rule: max two accents per screen. */
const ACCENT: Record<string, string> = {
  gold: C.gold,
  red: C.crimson,
  crimson: C.crimson,
  cyan: C.cyan,
  text: C.text,
};

const escapeRe = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

/** Split a sentence into plain/highlighted runs. Longest word first so overlaps match correctly. */
const segments = (text: string, hl?: string[]) => {
  const words = [...new Set((hl ?? []).filter(Boolean))].sort((a, b) => b.length - a.length);
  if (!words.length) return [{ t: text, on: false }];
  const re = new RegExp(`(${words.map(escapeRe).join("|")})`, "g");
  return text
    .split(re)
    .filter(Boolean)
    .map((t) => ({ t, on: words.includes(t) }));
};

/** Chinese-only subtitles, bottom centre. Timing comes from build.py (reading pace, not the beat). */
export const Subtitles: React.FC = () => {
  const f = useCurrentFrame();
  const s = TL.subs.find((x) => f >= x.from && f < x.to);
  if (!s) return null;
  const a = Math.min(ramp(f, s.from, s.from + FADE, easeInOutCubic), 1 - ramp(f, s.to - FADE, s.to, easeInOutCubic));
  const accent = ACCENT[s.hlColor ?? "gold"] ?? C.gold;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", top: H * 0.85 - SIZE.subZh * 0.75, width: "100%", textAlign: "center", opacity: a }}>
        <div style={{ fontFamily: FONT.zh, fontWeight: 300, fontSize: SIZE.subZh, color: C.text, opacity: 0.9, letterSpacing: "0.08em", lineHeight: 1.25 }}>
          {segments(s.zh, s.hl).map((p, i) => (
            <span key={i} style={{ color: p.on ? accent : C.text }}>
              {p.t}
            </span>
          ))}
        </div>
      </div>
    </AbsoluteFill>
  );
};