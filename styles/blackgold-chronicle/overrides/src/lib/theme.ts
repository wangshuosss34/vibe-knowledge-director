/**
 * Black-gold chronicle theme. Drop-in replacement for template/src/lib/theme.ts.
 * Palette from the 《练习的形状》 / 《遗忘的形状》 chronicle films, 2026.
 * Serif-first: Noto Serif SC ships with the project; SimSun / Songti are fallbacks.
 */
export const COLORS = {
  bg: "#0b0a08",
  bgWarm: "#171208",
  gold: "#d4af37",
  goldBright: "#f5d576",
  goldDeep: "#8f7420",
  cream: "#efe6cf",
  dim: "#7d6f4c",
  red: "#a8322a",
};

/** Engine-facing aliases. Keep these keys: the bundled components import them. */
export const C = {
  bgCenter: "#0b0a08",
  bgEdge: "#020202",
  text: COLORS.cream,
  gold: COLORS.gold,
  goldGlow: COLORS.gold,
  cyan: "#8a7a54", // structural line, muted bronze
  crimson: COLORS.red,
  crimsonMask: "rgba(168,50,42,0.35)",
  dim: "rgba(239,230,207,0.55)",
  faint: "rgba(239,230,207,0.28)",
  line: "rgba(239,230,207,0.16)",
};

export const FONT = {
  zh: '"Noto Serif SC", "Source Han Serif SC", "Songti SC", "SimSun", serif',
  en: '"Lora", "Times New Roman", Georgia, serif',
};

export const SERIF = FONT.zh;
export const LATIN = FONT.en;

/** 1080p sizes in px. */
export const SIZE = {
  main: 80,
  title: 112,
  subZh: 44,
  subEn: 26,
  meta: 28,
  label: 24,
};

export const W = 1920;
export const H = 1080;
/** y of the main sentence line */
export const MAIN_Y = H * 0.4;

export const glowText = (color = COLORS.gold, k = 1) =>
  `0 0 ${10 * k}px ${color}, 0 0 ${26 * k}px ${color}88, 0 0 ${60 * k}px ${color}44`;

/** Blend two #rrggbb colours. */
export const mix = (a: string, b: string, k: number) => {
  const p = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  const A = p(a), B = p(b);
  return `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * Math.min(1, Math.max(0, k)))).join(",")})`;
};