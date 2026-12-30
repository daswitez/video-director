/**
 * Word sync: labels appear as each word is spoken, then all but one turn quiet.
 * Shows: timing kept in one table, movement that arrives on the word, one key moment.
 * Tested with Remotion 4.0.553 and React 19. Register it at 1280x720, 30 fps, 150 frames.
 * Needs: remotion
 */
import React from "react";
import { AbsoluteFill, Easing, interpolate, interpolateColors, useCurrentFrame, useVideoConfig } from "remotion";

// Placeholder look. Replace with values from the brand folder.
const look = { background: "#f4f4f5", text: "#1b1b1f", quiet: "#c9c9cf", font: "sans-serif" };

// Seconds at which each word starts, from the transcript. Out of sync? Change it here only.
const words = [
  { text: "Clients", at: 0.6 },
  { text: "Content", at: 1.2 },
  { text: "The gym", at: 1.8 },
  { text: "A side project", at: 2.4 },
];
const keep = { index: 1, at: 3.6 };

const ENTER = 0.3; // seconds the movement takes, so it starts this long before the word
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const WordSync: React.FC = () => {
  const { fps, height } = useVideoConfig();
  const time = useCurrentFrame() / fps;
  const cut = interpolate(time, [keep.at - 0.1, keep.at + 0.15], [0, 1], clamp);

  return (
    <AbsoluteFill style={{ backgroundColor: look.background, justifyContent: "center", paddingLeft: "12%", gap: height * 0.02, fontFamily: look.font }}>
      {words.map((word, i) => {
        const enter = interpolate(time, [word.at - ENTER, word.at], [0, 1], { ...clamp, easing: Easing.bezier(0.16, 1, 0.3, 1) });
        const color = i === keep.index ? look.text : interpolateColors(cut, [0, 1], [look.text, look.quiet]);
        return (
          <div key={word.text} style={{ fontSize: height * 0.12, lineHeight: 1.05, fontWeight: 600, letterSpacing: "-0.04em", color, opacity: enter, transform: `translateY(${(1 - enter) * 20}px)` }}>
            {word.text}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
