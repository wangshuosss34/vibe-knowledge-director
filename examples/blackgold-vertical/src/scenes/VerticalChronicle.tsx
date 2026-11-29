import React from "react";
import { AbsoluteFill } from "remotion";
import { FilmChrome, GoldText } from "../film/chrome";
import { ramp, settle } from "../lib/anim";
import { COLORS, H, LATIN, SERIF, W } from "../lib/theme";
import { useScene } from "../lib/timeline";

/**
 * Five 1080×1920 scenes. Copy this file into a project that has been
 * `apply_style.py blackgold-chronicle`d (so ../film/chrome and W/H exist).
 * All Chinese copy comes from storyboard.json props; nothing is hard-coded here.
 */

const VHeader: React.FC<{ year?: string; who?: string; seal?: string; kicker?: string }> = ({
  year,
  who,
  seal,
  kicker,
}) => {
  const { f } = useScene();
  const t = ramp(f, 4, 24);
  return (
    <>
      <div style={{ position: "absolute", top: H * 0.102, left: 72, right: 168, opacity: t }}>
        {kicker && (
          <div style={{ fontFamily: SERIF, fontSize: 22, letterSpacing: 9, color: COLORS.dim }}>{kicker}</div>
        )}
        <div style={{ display: "flex", alignItems: "baseline", gap: 18, marginTop: 12 }}>
          {year && (
            <span style={{ fontFamily: LATIN, fontStyle: "italic", fontSize: 58, color: COLORS.gold, letterSpacing: 2 }}>
              {year}
            </span>
          )}
          {who && (
            <span style={{ fontFamily: SERIF, fontSize: 23, color: COLORS.cream, opacity: 0.7, letterSpacing: 3 }}>
              {who}
            </span>
          )}
        </div>
      </div>
      {seal && (
        <div
          style={{
            position: "absolute",
            top: H * 0.104,
            right: 136,
            width: 54,
            height: 54,
            background: COLORS.red,
            borderRadius: 6,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontFamily: SERIF,
            fontSize: 28,
            color: "#f3e2c8",
            boxShadow: "0 0 16px rgba(168,50,42,0.45)",
            opacity: 0.92,
          }}
        >
          {seal}
        </div>
      )}
    </>
  );
};

const Rule: React.FC<{ width?: number; top?: number; left?: number }> = ({ width = 120, top = 0, left = 0 }) => (
  <div style={{ position: "absolute", top, left, width, height: 1, background: COLORS.gold, opacity: 0.45 }} />
);

export const Hook: React.FC = () => {
  const { props: p, f, at } = useScene();
  const hit = at("hit", 0.2);
  const k = ramp(f, hit, hit + 28);
  const ring = ramp(f, hit + 8, hit + 58);
  const cx = W / 2;
  const cy = H * 0.43;
  return (
    <FilmChrome>
      <VHeader year={p.year} who={p.who} seal={p.seal} kicker={p.kicker} />
      <div style={{ position: "absolute", left: 72, right: 120, top: H * 0.25 }}>
        <div style={{ fontFamily: SERIF, fontSize: 30, letterSpacing: 9, color: COLORS.dim, opacity: k }}>
          {p.pre}
        </div>
        <div
          style={{
            display: "inline-block",
            marginTop: 18,
            transform: `scale(${0.93 + 0.07 * k})`,
            transformOrigin: "left center",
          }}
        >
          <GoldText text={p.big} size={228} delay={2} stagger={6} letterSpacing={0} />
        </div>
        <div
          style={{
            marginTop: 18,
            fontFamily: SERIF,
            fontSize: 44,
            color: COLORS.cream,
            letterSpacing: 10,
            opacity: k,
          }}
        >
          {p.post}
        </div>
      </div>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <circle
          cx={cx}
          cy={cy}
          r={252}
          fill="none"
          stroke={COLORS.goldDeep}
          strokeWidth={2}
          strokeDasharray={1584}
          strokeDashoffset={1584 * (1 - ring)}
          opacity={0.55}
          transform={`rotate(-90 ${cx} ${cy})`}
        />
        <circle cx={cx} cy={cy} r={252} fill="none" stroke={COLORS.gold} strokeWidth={1} opacity={0.16} />
        <line x1={cx} y1={H * 0.16} x2={cx} y2={H * 0.23} stroke={COLORS.goldDeep} strokeWidth={1} opacity={0.5} />
      </svg>
      <div style={{ position: "absolute", left: 72, right: 140, top: H * 0.66 }}>
        <Rule width={120} />
        <div style={{ marginTop: 20, fontFamily: SERIF, fontSize: 24, lineHeight: 1.7, color: COLORS.dim, letterSpacing: 3 }}>
          {p.note}
        </div>
      </div>
    </FilmChrome>
  );
};

export const Setup: React.FC = () => {
  const { props: p, f, at } = useScene();
  const cards = (p.cards ?? []) as string[];
  const base = at("deal", 0.2);
  const n = Math.max(1, cards.length);
  return (
    <FilmChrome>
      <VHeader year={p.year} who={p.who} seal={p.seal} kicker={p.kicker} />
      <div style={{ position: "absolute", top: H * 0.27, left: 0, right: 0, height: H * 0.26 }}>
        {cards.map((c, i) => {
          const k = ramp(f, base + i * 4, base + 24 + i * 4);
          const off = i - (n - 1) / 2;
          return (
            <div
              key={c}
              style={{
                position: "absolute",
                left: W / 2 - 91 + off * 148,
                top: Math.abs(off) * 6,
                width: 182,
                height: 246,
                borderRadius: 4,
                border: `1px solid rgba(212,175,55,${0.24 + (i % 2) * 0.08})`,
                background: "linear-gradient(158deg, rgba(30,24,12,0.98), rgba(10,8,5,0.98))",
                boxShadow: "0 18px 44px rgba(0,0,0,0.55)",
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                fontFamily: LATIN,
                fontStyle: "italic",
                fontSize: 38,
                color: i === Math.floor(n / 2) ? COLORS.goldBright : COLORS.gold,
                letterSpacing: 2,
                opacity: k,
                transform: `translateY(${(1 - k) * 90}px) rotate(${off * 7 * k}deg)`,
              }}
            >
              {c}
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 72, right: 140, top: H * 0.56 }}>
        <div style={{ fontFamily: SERIF, fontSize: 56, color: COLORS.cream, letterSpacing: 8 }}>{p.title}</div>
        <div style={{ marginTop: 18, fontFamily: SERIF, fontSize: 28, color: COLORS.gold, letterSpacing: 4 }}>
          {p.sub}
        </div>
        <div style={{ marginTop: 28, fontFamily: SERIF, fontSize: 24, lineHeight: 1.8, color: COLORS.dim, letterSpacing: 2 }}>
          {p.note}
        </div>
      </div>
    </FilmChrome>
  );
};

type Row = { x: number; v: number; label: string; note?: string };

export const Curve: React.FC = () => {
  const { props: p, f, ev } = useScene();
  const rows = (p.rows ?? []) as Row[];
  const x0 = 88;
  const x1 = W - 88;
  const y0 = H * 0.28;
  const y1 = H * 0.62;
  const sx = (x: number) => x0 + x * (x1 - x0);
  const sy = (v: number) => y1 - (v / 100) * (y1 - y0);
  const all = [{ x: 0, v: 100 }, ...rows];
  const path = all
    .map((r, i) => {
      if (!i) return `M ${sx(r.x)} ${sy(r.v)}`;
      const prev = all[i - 1];
      const cx = (sx(prev.x) + sx(r.x)) / 2;
      return `C ${cx} ${sy(prev.v)}, ${cx} ${sy(r.v)}, ${sx(r.x)} ${sy(r.v)}`;
    })
    .join(" ");
  const draw = ramp(f, ev("p1").f - 18, ev("p1").f + 42);
  const names = ["p1", "p2", "p3"];
  return (
    <FilmChrome>
      <VHeader year={p.year} who={p.who} seal={p.seal} kicker={p.kicker} />
      <div style={{ position: "absolute", left: 72, right: 140, top: H * 0.20 }}>
        <div style={{ fontFamily: SERIF, fontSize: 54, color: COLORS.cream, letterSpacing: 8 }}>{p.title}</div>
      </div>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        {[100, 50, 0].map((v) => (
          <g key={v}>
            <line x1={x0} y1={sy(v)} x2={x1} y2={sy(v)} stroke={COLORS.goldDeep} strokeWidth={1} opacity={0.18} />
            <text x={x1 - 4} y={sy(v) - 10} textAnchor="end" fill={COLORS.dim} fontSize={20} fontFamily={LATIN}>
              {v}
            </text>
          </g>
        ))}
        <path
          d={path}
          fill="none"
          stroke={COLORS.gold}
          strokeWidth={3}
          strokeDasharray={1700}
          strokeDashoffset={1700 * (1 - draw)}
          opacity={0.95}
        />
        {rows.map((r, i) => {
          const k = ramp(f, ev(names[i]).f, ev(names[i]).f + 18);
          const x = sx(r.x);
          const y = sy(r.v);
          return (
            <g key={r.label} opacity={k}>
              <circle cx={x} cy={y} r={9} fill={COLORS.goldBright} />
              <circle cx={x} cy={y} r={24} fill="none" stroke={COLORS.gold} strokeWidth={1} opacity={0.35} />
              <text
                x={i === rows.length - 1 ? x - 20 : x + 24}
                y={y - 22}
                textAnchor={i === rows.length - 1 ? "end" : "start"}
                fill={COLORS.goldBright}
                fontSize={40}
                fontFamily={LATIN}
                fontStyle="italic"
              >
                {r.v}%
              </text>
              <text
                x={x}
                y={y1 + 42}
                textAnchor="middle"
                fill={COLORS.dim}
                fontSize={22}
                fontFamily={SERIF}
                letterSpacing={2}
              >
                {r.label}
              </text>
            </g>
          );
        })}
      </svg>
      <div style={{ position: "absolute", left: 72, right: 140, top: H * 0.66 }}>
        <Rule width={120} />
        <div style={{ marginTop: 20, fontFamily: SERIF, fontSize: 23, lineHeight: 1.7, color: COLORS.dim, letterSpacing: 2 }}>
          {p.note}
        </div>
      </div>
    </FilmChrome>
  );
};

type Step = { label: string; sub?: string };

export const Reveal: React.FC = () => {
  const { props: p, f, at, ev } = useScene();
  const steps = (p.steps ?? []) as Step[];
  const draw = at("draw", 0.2);
  const strike = ramp(f, draw + 20, draw + 42);
  const lineK = ramp(f, draw, draw + 54);
  const lineY = H * 0.59;
  const x0 = 100;
  const x1 = W - 100;
  const names = ["n1", "n2", "n3"];
  return (
    <FilmChrome>
      <VHeader year={p.year} who={p.who} seal={p.seal} kicker={p.kicker} />
      <div style={{ position: "absolute", left: 72, right: 120, top: H * 0.24 }}>
        <div style={{ position: "relative", display: "inline-block" }}>
          <span style={{ fontFamily: SERIF, fontSize: 92, color: COLORS.cream, opacity: 0.42, letterSpacing: 10 }}>
            {p.neg}
          </span>
          <div
            style={{
              position: "absolute",
              left: -4,
              top: "52%",
              width: "104%",
              height: 5,
              background: COLORS.red,
              transform: `scaleX(${strike})`,
              transformOrigin: "left center",
              boxShadow: "0 0 18px rgba(168,50,42,0.55)",
            }}
          />
        </div>
        <div style={{ display: "block", marginTop: 2 }}>
          <GoldText text={p.pos} size={156} delay={26} stagger={7} letterSpacing={10} />
        </div>
      </div>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <line x1={x0} y1={lineY} x2={x0 + (x1 - x0) * lineK} y2={lineY} stroke={COLORS.gold} strokeWidth={2} opacity={0.75} />
        {steps.map((s, i) => {
          const t = i === 0 ? ramp(f, draw, draw + 20) : ramp(f, ev(names[i - 1]).f, ev(names[i - 1]).f + 18);
          const x = x0 + (i / Math.max(1, steps.length - 1)) * (x1 - x0);
          return (
            <g key={s.label} opacity={t}>
              <circle cx={x} cy={lineY} r={12} fill={COLORS.bg} stroke={COLORS.goldBright} strokeWidth={3} />
              <text x={x} y={lineY - 34} textAnchor="middle" fill={COLORS.cream} fontSize={25} fontFamily={SERIF}>
                {s.label}
              </text>
              {s.sub && (
                <text x={x} y={lineY + 48} textAnchor="middle" fill={COLORS.dim} fontSize={20} fontFamily={LATIN}>
                  {s.sub}
                </text>
              )}
            </g>
          );
        })}
      </svg>
      <div style={{ position: "absolute", left: 72, right: 140, top: H * 0.68 }}>
        <div style={{ fontFamily: SERIF, fontSize: 30, lineHeight: 1.7, color: COLORS.cream, opacity: 0.86, letterSpacing: 3 }}>
          {p.note}
        </div>
      </div>
    </FilmChrome>
  );
};

export const Close: React.FC = () => {
  const { props: p, f } = useScene();
  const k = ramp(f, 6, 36);
  return (
    <FilmChrome>
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", paddingTop: H * 0.02 }}>
        <div style={{ opacity: 0.035, position: "absolute", fontFamily: SERIF, fontSize: 520, color: COLORS.gold }}>
          {p.seal}
        </div>
        <GoldText text={p.big} size={104} delay={4} stagger={7} letterSpacing={16} />
        <div
          style={{
            marginTop: 38,
            fontFamily: SERIF,
            fontSize: 30,
            color: COLORS.cream,
            opacity: 0.84 * k,
            letterSpacing: 6,
            textAlign: "center",
            padding: "0 120px",
          }}
        >
          {p.small}
        </div>
        <div style={{ marginTop: 58, width: 120, height: 1, background: COLORS.gold, opacity: 0.48 * k }} />
        <div
          style={{
            marginTop: 26,
            fontFamily: LATIN,
            fontStyle: "italic",
            fontSize: 25,
            color: COLORS.dim,
            letterSpacing: 3,
            opacity: k,
          }}
        >
          {p.en}
        </div>
      </AbsoluteFill>
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: H * 0.73,
          textAlign: "center",
          fontFamily: SERIF,
          fontSize: 24,
          color: COLORS.dim,
          letterSpacing: 5,
        }}
      >
        {p.footer}
      </div>
    </FilmChrome>
  );
};