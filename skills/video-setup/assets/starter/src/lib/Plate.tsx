import React from "react";
import { AbsoluteFill, OffthreadVideo } from "remotion";
import { ioE, lerp, ramp, useF } from "./anim";

/** Camera push: reaches `scale` in `dur` frames, then keeps drifting slowly. */
export interface Push {
  at: number;
  scale: number;
  dur?: number;
}

const DRIFT = 0.0004;
const MAX_DRIFT = 0.03;

export const zoomAt = (f: number, pushes: Push[]) => {
  let s = 1;
  pushes.forEach((p, i) => {
    if (f < p.at) return;
    const t = Math.min(f, pushes[i + 1]?.at ?? Infinity);
    const dur = p.dur ?? 20;
    const drift = Math.min(MAX_DRIFT, Math.max(0, t - p.at - dur) * DRIFT);
    s = lerp(s, p.scale, ramp(t, p.at, p.at + dur, 0, 1, ioE)) + drift;
  });
  return s;
};

/** The footage, with soft zooms. `origin` is where the eyes are. */
export const Plate: React.FC<{
  src: string;
  pushes?: Push[];
  origin?: string;
  muted?: boolean;
  children?: React.ReactNode;
}> = ({ src, pushes = [], origin = "50% 40%", muted = false, children }) => {
  const s = zoomAt(useF(), pushes);
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${s})`, transformOrigin: origin }}>
        <OffthreadVideo src={src} muted={muted} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
        {children}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
