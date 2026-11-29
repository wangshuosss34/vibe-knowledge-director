import React from "react";
import { AbsoluteFill } from "remotion";
import { ChronicleHeader, FilmChrome, GoldText } from "../film/chrome";
import { clamp, ramp } from "../lib/anim";
import { COLORS, LATIN, SERIF } from "../lib/theme";
import { useScene } from "../lib/timeline";

/** Decay curve: seven points, drawn progressively from event `draw`. Pure function of the frame. */
const Curve: React.FC<{ start: number }> = ({ start }) => {
  const { f } = useScene();
  const k = ramp(f, start, start + 46);
  const pts = [
    [0, 18],
    [130, 52],
    [260, 78],
    [390, 98],
    [520, 112],
    [650, 122],
    [800, 128],
  ];
  const d = pts.map(([x, y], i) => `${i ? "L" : "M"} ${x} ${y}`).join(" ");
  return (
    <svg width={800} height={160} style={{ overflow: "visible" }}>
      <path d={d} stroke={COLORS.gold} strokeWidth={2.5} fill="none" opacity={0.9}
        strokeDasharray={900} strokeDashoffset={900 * (1 - k)} />
      {pts.map(([x, y], i) => (
        <circle key={i} cx={x} cy={y} r={3.4} fill={COLORS.goldBright}
          opacity={clamp((k - i / pts.length) * 4, 0, 1)} />
      ))}
      <path d="M 0 0 L 0 150" stroke={COLORS.goldDeep} strokeWidth={1} opacity={0.5} />
      <path d="M 0 150 L 820 150" stroke={COLORS.goldDeep} strokeWidth={1} opacity={0.5} />
    </svg>
  );
};

export const ColdOpen: React.FC = () => {
  const { props: p, at } = useScene();
  return (
    <FilmChrome>
      <ChronicleHeader year={p.year} who={p.who} workLatin={p.latin} workCn={p.work} seal={p.seal} />
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", paddingTop: 40 }}>
        <div style={{ fontFamily: SERIF, fontSize: 26, letterSpacing: 10, color: COLORS.dim, marginBottom: 28 }}>
          {p.kicker}
        </div>
        <GoldText text={p.title} size={116} delay={10} stagger={4} letterSpacing={12} />
        <div style={{ fontFamily: LATIN, fontStyle: "italic", fontSize: 30, color: COLORS.dim, letterSpacing: 2, marginTop: 24 }}>
          {p.en}
        </div>
        <div style={{ marginTop: 54 }}>
          <Curve start={at("draw", 0.4)} />
        </div>
      </AbsoluteFill>
    </FilmChrome>
  );
};

export const EvidenceWall: React.FC = () => {
  const { props: p, f, ev } = useScene();
  const rows: { value: string; label: string; note?: string }[] = p.rows ?? [];
  const names = ["s1", "s2", "s3"];
  return (
    <FilmChrome>
      <ChronicleHeader year={p.year} who={p.who} workCn={p.work} seal={p.seal} />
      <div style={{ position: "absolute", left: 150, top: 300, width: 760 }}>
        <div style={{ fontFamily: SERIF, fontSize: 30, letterSpacing: 8, color: COLORS.dim, marginBottom: 18 }}>
          {p.kicker}
        </div>
        <div style={{ fontFamily: SERIF, fontSize: 68, color: COLORS.cream, letterSpacing: 6 }}>{p.title}</div>
        <div style={{ marginTop: 44, display: "flex", flexDirection: "column", gap: 30 }}>
          {rows.map((r, i) => {
            const t = f >= ev(names[i]).f ? ramp(f, ev(names[i]).f, ev(names[i]).f + 20) : 0;
            return (
              <div key={i} style={{ display: "flex", alignItems: "baseline", gap: 30, opacity: t, transform: `translateX(${(1 - t) * 40}px)` }}>
                <div style={{ fontFamily: SERIF, fontSize: 26, color: COLORS.dim, letterSpacing: 4, width: 150 }}>{r.label}</div>
                <div style={{ fontFamily: LATIN, fontStyle: "italic", fontSize: 72, color: COLORS.gold, lineHeight: 1, minWidth: 210 }}>{r.value}</div>
                <div style={{ fontFamily: SERIF, fontSize: 24, color: COLORS.dim, letterSpacing: 2 }}>{r.note}</div>
              </div>
            );
          })}
        </div>
      </div>
      <div style={{ position: "absolute", right: 160, top: 330, fontFamily: SERIF, fontSize: 150, color: COLORS.gold, opacity: 0.08 }}>
        {p.watermark}
      </div>
    </FilmChrome>
  );
};

export const CloseCard: React.FC = () => {
  const { props: p } = useScene();
  return (
    <FilmChrome>
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
        <GoldText text={p.big} size={120} delay={6} stagger={6} letterSpacing={16} />
        <div style={{ marginTop: 44, fontFamily: SERIF, fontSize: 38, color: COLORS.cream, opacity: 0.85, letterSpacing: 8 }}>
          {p.small}
        </div>
        <div style={{ marginTop: 70, width: 120, height: 2, background: COLORS.gold, opacity: 0.5 }} />
        <div style={{ marginTop: 26, fontFamily: LATIN, fontStyle: "italic", fontSize: 26, color: COLORS.dim, letterSpacing: 3 }}>
          {p.en}
        </div>
      </AbsoluteFill>
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 300, textAlign: "center", fontFamily: SERIF, fontSize: 28, color: COLORS.dim, letterSpacing: 6 }}>
        {p.footer}
      </div>
      <div style={{ position: "absolute", right: 110, top: 108, width: 44, height: 44, background: COLORS.red, borderRadius: 5, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: SERIF, fontSize: 26, color: "#f3e2c8", opacity: 0.92 }}>
        {p.seal}
      </div>
    </FilmChrome>
  );
};