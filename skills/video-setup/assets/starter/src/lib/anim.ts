import { Easing, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";

/** Entering, leaving, and camera moves. */
export const outE = Easing.bezier(0.16, 1, 0.3, 1);
export const inE = Easing.bezier(0.7, 0, 0.84, 0);
export const ioE = Easing.bezier(0.65, 0, 0.35, 1);

/** Every time in the project is written at 30 fps, whatever the composition uses. */
export const BASE_FPS = 30;

/** Current frame in the 30 fps base (at 60 fps it returns half frames). */
export const useF = () => {
  const { fps } = useVideoConfig();
  return (useCurrentFrame() * BASE_FPS) / fps;
};

/** Goes from one value to another between frames a and b, and stays there. */
export const ramp = (f: number, a: number, b: number, from = 0, to = 1, easing: (t: number) => number = outE) =>
  interpolate(f, [a, b], [from, to], { easing, extrapolateLeft: "clamp", extrapolateRight: "clamp" });

export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const clamp = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));

/** Spring that is exactly 0 before `at`. z = damping (1 doesn't bounce), w = speed. */
export const sp = (f: number, at: number, z = 0.62, w = 15) => {
  if (f <= at) return 0;
  const t = (f - at) / BASE_FPS;
  if (z >= 1) return 1 - Math.exp(-w * t) * (1 + w * t);
  const wd = w * Math.sqrt(1 - z * z);
  return 1 - Math.exp(-z * w * t) * (Math.cos(wd * t) + ((z * w) / wd) * Math.sin(wd * t));
};

/** A value through several [frame, value] points. */
export const keys = (f: number, ks: [number, number][], easing: (t: number) => number = ioE) => {
  if (f <= ks[0][0]) return ks[0][1];
  for (let i = 1; i < ks.length; i++) {
    if (f <= ks[i][0]) return ramp(f, ks[i - 1][0], ks[i][0], ks[i - 1][1], ks[i][1], easing);
  }
  return ks[ks.length - 1][1];
};

/** Shake that fades out. Repeatable, because it depends only on the frame. */
export const shake = (f: number, at: number, dur = 10, amp = 12) =>
  f < at || f >= at + dur ? 0 : Math.sin((f - at) * 2.4) * amp * (1 - (f - at) / dur);

/** Random number that's the same on every render. */
export const rnd = (seed: string, a = 0, b = 1) => a + random(seed) * (b - a);
