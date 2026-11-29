import { Hook, Setup, Curve, Reveal, Close } from "./VerticalChronicle";

/** Registers the five vertical scenes. Copy this file over the project's src/scenes/index.ts. */
export const SCENES: Record<string, React.FC> = {
  Hook,
  Setup,
  Curve,
  Reveal,
  Close,
};