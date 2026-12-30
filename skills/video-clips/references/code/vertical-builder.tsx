/**
 * Vertical builder: a dim graphic above the speaker, where each part lights up on its word.
 * Shows: the split layout, "dim, then light", and one timing table for everything.
 * Tested with Remotion 4.0.553 and React 19. Register it at 1080x1920, 30 fps, 240 frames.
 * Needs: remotion. Replace <Speaker /> with your footage, for example <OffthreadVideo src={...} />.
 */
import React from "react";
import { AbsoluteFill, Easing, interpolate, interpolateColors, useCurrentFrame, useVideoConfig } from "remotion";

// Placeholder look. Replace with values from the brand folder.
const look = { background: "#121214", dim: "#2b2b30", lit: "#f4f4f5", key: "#6b7cff", textOnLit: "#121214", textOnDim: "#77777f", font: "sans-serif" };

// Bottom of the stack first. "at" is the second when the word is spoken.
const steps = [
  { text: "A clear idea", at: 1.2 },
  { text: "A strong opening", at: 2.6 },
  { text: "A clean edit", at: 4.0 },
  { text: "One next step", at: 5.4 },
];

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) } as const;

const Speaker: React.FC = () => (
  <AbsoluteFill style={{ top: "50%", height: "50%", overflow: "hidden", alignItems: "center" }}>
    <div style={{ width: 300, height: 360, borderRadius: "50%", backgroundColor: "#3a3a41", marginTop: 90 }} />
    <div style={{ width: 860, height: 700, borderRadius: "46% 46% 0 0", backgroundColor: "#3a3a41", marginTop: -20 }} />
  </AbsoluteFill>
);

export const VerticalBuilder: React.FC = () => {
  const { fps } = useVideoConfig();
  const time = useCurrentFrame() / fps;

  return (
    <AbsoluteFill style={{ backgroundColor: look.background, fontFamily: look.font }}>
      <Speaker />
      {/* Starts below the top 14%, which apps cover with their own interface. */}
      <div style={{ position: "absolute", top: "15%", left: 0, right: 0, display: "flex", flexDirection: "column-reverse", alignItems: "center", gap: 16 }}>
        {steps.map((step, i) => {
          const last = i === steps.length - 1;
          const on = interpolate(time, [step.at - 0.25, step.at], [0, 1], clamp);
          // The current step is brightest. Earlier ones settle so the eye moves on.
          const next = steps[i + 1];
          const settle = next ? interpolate(time, [next.at - 0.25, next.at], [1, 0.55], clamp) : 1;
          return (
            <div
              key={step.text}
              style={{
                width: 860 - i * 90,
                height: 124,
                borderRadius: 20,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                fontSize: 54,
                fontWeight: 700,
                letterSpacing: "-0.03em",
                backgroundColor: interpolateColors(on, [0, 1], [look.dim, last ? look.key : look.lit]),
                color: interpolateColors(on, [0, 1], [look.textOnDim, last ? "#ffffff" : look.textOnLit]),
                opacity: on < 1 ? 1 : settle,
                transform: `scale(${1 + 0.04 * Math.sin(on * Math.PI)})`,
              }}
            >
              {step.text}
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
