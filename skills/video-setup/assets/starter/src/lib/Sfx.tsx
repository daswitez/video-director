import React from "react";
import { Html5Audio, interpolate, Sequence, useVideoConfig } from "remotion";
import { BASE_FPS } from "./anim";

/**
 * Sound effect whose loudest point (not the start of its file) lands on `at`.
 * It always fades in and out, so it never clicks. Times are in the 30 fps base.
 */
export const Sfx: React.FC<{
  src: string;
  at: number;
  peak?: number;
  dur: number;
  volume?: number;
  fadeOut?: number;
}> = ({ src, at, peak = 0, dur, volume = 0.2, fadeOut = 10 }) => {
  const { fps } = useVideoConfig();
  const k = fps / BASE_FPS;
  const start = Math.round((at - peak) * k);
  const skip = Math.max(0, -start);
  const len = Math.round(dur * k) - skip;
  if (len < 4) return null;
  const inF = Math.min(2 * k, len / 4);
  const outF = Math.min(fadeOut * k, len / 2);
  return (
    <Sequence from={Math.max(0, start)} durationInFrames={len} layout="none">
      <Html5Audio
        src={src}
        trimBefore={skip}
        volume={(f) =>
          interpolate(f, [0, inF, len - outF, len - 1], [0, volume, volume, 0], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          })
        }
      />
    </Sequence>
  );
};
