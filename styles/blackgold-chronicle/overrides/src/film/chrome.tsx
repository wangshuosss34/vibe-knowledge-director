import React from "react";
import { AbsoluteFill, interpolate, random, useCurrentFrame } from "remotion";
import { COLORS, H, LATIN, SERIF, W } from "../lib/theme";
import { useScene } from "../lib/timeline";

/* ---------------- atmosphere ---------------- */

/** Greek-key meander. Static, 2px, gold-deep at 50%. */
export const GreekKey: React.FC<{ width: number; height: number; flip?: boolean }> = ({ width, height }) => {
  const unit = 26;
  const cells = Math.ceil(width / unit);
  const u = unit / 5;
  const paths: string[] = [];
  for (let i = 0; i < cells; i++) {
    const x = i * unit;
    paths.push(`M ${x} ${height - u} h ${4 * u} v ${-3 * u} h ${-2.6 * u} v ${1.4 * u} h ${1.2 * u}`);
  }
  return (
    <svg width={width} height={height} style={{ display: "block" }}>
      <path d={paths.join(" ")} stroke={COLORS.goldDeep} strokeWidth={2} fill="none" opacity={0.5} />
    </svg>
  );
};

/** Slow gold dust. Deterministic: positions come from seeded `random`. */
export const Dust: React.FC<{ count?: number; seed?: string; opacity?: number }> = ({
  count = 30,
  seed = "dust",
  opacity = 0.45,
}) => {
  const frame = useCurrentFrame();
  const particles = new Array(count).fill(0).map((_, i) => {
    const x = random(`${seed}-x-${i}`) * W;
    const baseY = random(`${seed}-y-${i}`) * H;
    const size = 1 + random(`${seed}-s-${i}`) * 2.6;
    const speed = 0.1 + random(`${seed}-v-${i}`) * 0.3;
    const phase = random(`${seed}-p-${i}`) * Math.PI * 2;
    const y = (((baseY - frame * speed) % H) + H) % H;
    const tw = 0.3 + 0.7 * Math.abs(Math.sin(frame * 0.02 + phase));
    return { x: x + Math.sin(frame * 0.007 + phase) * 26, y, size, tw };
  });
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity }}>
      {particles.map((p, i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: p.x,
            top: p.y,
            width: p.size,
            height: p.size,
            borderRadius: "50%",
            background: COLORS.goldBright,
            opacity: p.tw * 0.7,
          }}
        />
      ))}
    </AbsoluteFill>
  );
};

/** Vignette + warm top wash + animated grain. Keep it under dialogue. */
export const CinematicOverlay: React.FC = () => {
  const frame = useCurrentFrame();
  const seed = Math.floor(frame / 2);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 75% at 50% 45%, transparent 42%, rgba(0,0,0,0.6) 100%)" }} />
      <AbsoluteFill
        style={{ background: "linear-gradient(180deg, rgba(212,175,55,0.045) 0%, transparent 16%, transparent 86%, rgba(0,0,0,0.45) 100%)" }}
      />
      <svg style={{ position: "absolute", inset: 0, width: "100%", height: "100%", opacity: 0.05 }}>
        <filter id={`gr-${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={seed} />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width="100%" height="100%" filter={`url(#gr-${seed})`} />
      </svg>
    </AbsoluteFill>
  );
};

/** Top and bottom meander + gold hairlines. */
export const DecoFrame: React.FC = () => (
  <AbsoluteFill style={{ pointerEvents: "none" }}>
    <div style={{ position: "absolute", top: 22, left: 0, right: 0, opacity: 0.75 }}>
      <GreekKey width={W} height={26} />
    </div>
    <div style={{ position: "absolute", bottom: 22, left: 0, right: 0, opacity: 0.75, transform: "scaleY(-1)" }}>
      <GreekKey width={W} height={26} />
    </div>
    <div
      style={{
        position: "absolute",
        top: 62,
        left: 70,
        right: 70,
        height: 1,
        background: `linear-gradient(90deg, transparent, ${COLORS.goldDeep}, transparent)`,
        opacity: 0.45,
      }}
    />
    <div
      style={{
        position: "absolute",
        bottom: 62,
        left: 70,
        right: 70,
        height: 1,
        background: `linear-gradient(90deg, transparent, ${COLORS.goldDeep}, transparent)`,
        opacity: 0.45,
      }}
    />
  </AbsoluteFill>
);

/** One wrapper for every scene: content, then atmosphere and frame. */
export const FilmChrome: React.FC<{ children: React.ReactNode; dust?: boolean }> = ({ children, dust = true }) => (
  <AbsoluteFill>
    {children}
    {dust && <Dust count={26} />}
    <CinematicOverlay />
    <DecoFrame />
  </AbsoluteFill>
);

/* ---------------- chronicle chrome ---------------- */

/** Top-left: year + person/place. Top-right: work + red seal. */
export const ChronicleHeader: React.FC<{
  year: string;
  who: string;
  workLatin?: string;
  workCn?: string;
  seal?: string;
  yearSize?: number;
  delay?: number;
}> = ({ year, who, workLatin, workCn, seal = "忆", yearSize = 92, delay = 8 }) => {
  const { f } = useScene();
  const t = (d: number) => interpolate(f - delay - d, [0, 18], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <>
      <div style={{ position: "absolute", top: 108, left: 110, opacity: t(0) }}>
        <div
          style={{
            fontFamily: SERIF,
            fontSize: yearSize,
            color: COLORS.gold,
            letterSpacing: 6,
            lineHeight: 1,
            textShadow: "0 0 34px rgba(212,175,55,0.35)",
          }}
        >
          {year}
        </div>
        <div style={{ fontFamily: SERIF, fontSize: 30, color: COLORS.dim, letterSpacing: 5, marginTop: 16 }}>{who}</div>
      </div>
      {(workLatin || workCn) && (
        <div style={{ position: "absolute", top: 116, right: 110, textAlign: "right", opacity: t(8) }}>
          {workLatin && (
            <div style={{ fontFamily: LATIN, fontStyle: "italic", fontSize: 26, color: COLORS.dim, letterSpacing: 2 }}>{workLatin}</div>
          )}
          {workCn && (
            <div style={{ display: "flex", alignItems: "center", justifyContent: "flex-end", gap: 12, marginTop: 10 }}>
              <div style={{ fontFamily: SERIF, fontSize: 30, color: COLORS.cream, letterSpacing: 3 }}>{workCn}</div>
              <div
                style={{
                  width: 40,
                  height: 40,
                  background: COLORS.red,
                  borderRadius: 5,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  fontFamily: SERIF,
                  fontSize: 24,
                  color: "#f3e2c8",
                  boxShadow: "0 0 12px rgba(168,50,42,0.5)",
                  opacity: 0.92,
                }}
              >
                {seal}
              </div>
            </div>
          )}
        </div>
      )}
    </>
  );
};

/** Scene-local narration caption. The global subtitle track is the default; use this only for in-world quotes. */
export const Caption: React.FC<{ line: string; from: number; duration: number; size?: number }> = ({
  line,
  from,
  duration,
  size = 38,
}) => {
  const { f } = useScene();
  const local = f - from;
  const opacity = interpolate(local, [0, 10, duration - 10, duration], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  if (local < -2 || local > duration + 2) return null;
  return (
    <div style={{ position: "absolute", bottom: 108, left: 200, right: 200, display: "flex", justifyContent: "center", opacity }}>
      <div
        style={{
          fontFamily: SERIF,
          fontSize: size,
          color: COLORS.cream,
          letterSpacing: 4,
          lineHeight: 1.5,
          textAlign: "center",
          textShadow: "0 2px 14px rgba(0,0,0,0.9), 0 0 26px rgba(212,175,55,0.16)",
        }}
      >
        {line}
      </div>
    </div>
  );
};

/** Golden headline with per-character stagger. */
export const GoldText: React.FC<{
  text: string;
  size?: number;
  delay?: number;
  stagger?: number;
  letterSpacing?: number;
  color?: string;
  glow?: boolean;
}> = ({ text, size = 60, delay = 0, stagger = 3, letterSpacing = 6, color = COLORS.gold, glow = true }) => {
  const { f } = useScene();
  return (
    <div
      style={{
        display: "flex",
        justifyContent: "center",
        fontFamily: SERIF,
        fontSize: size,
        letterSpacing,
        color,
        whiteSpace: "nowrap",
        textShadow: glow ? `0 0 ${size / 3}px rgba(212,175,55,0.45), 0 2px 12px rgba(0,0,0,0.8)` : "0 2px 12px rgba(0,0,0,0.8)",
      }}
    >
      {Array.from(text).map((c, i) => {
        const t = f - delay - i * stagger;
        const opacity = interpolate(t, [0, 12], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        const rise = interpolate(t, [0, 16], [12, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        return (
          <span key={i} style={{ opacity, transform: `translateY(${rise}px)`, display: "inline-block" }}>
            {c === " " ? "\u00A0" : c}
          </span>
        );
      })}
    </div>
  );
};