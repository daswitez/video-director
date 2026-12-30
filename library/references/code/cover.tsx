/**
 * Cover: huge words behind a cut-out person. Works as a YouTube thumbnail and as a Reel cover.
 * Shows: layers in depth, one marked word, and a layout that adapts to the shape.
 * Tested with Remotion 4.0.553 and React 19. Register it as a <Still>, at 1920x1080 or 1080x1920.
 * Render: npx remotion still ID cover.png   (add --scale=2 for a 4K thumbnail)
 *
 * `person` is a transparent PNG in the public folder. Without one, a plain figure shows the space.
 */
import React from "react";
import { AbsoluteFill, Img, staticFile, useVideoConfig } from "remotion";

// Placeholder look. Replace with values from the brand folder.
const look = { background: "#2f5bff", text: "#ffffff", mark: "#ffd84a", figure: "#1c2130", font: "sans-serif" };

type Props = { before?: string; marked?: string; person?: string };

const Figure: React.FC = () => (
  <svg viewBox="0 0 400 440" style={{ height: "100%", display: "block" }}>
    <circle cx="200" cy="110" r="88" fill={look.figure} />
    <path d="M20 440c0-130 70-210 180-210s180 80 180 210z" fill={look.figure} />
  </svg>
);

export const Cover: React.FC<Props> = ({ before = "START", marked = "SMALL", person }) => {
  const { width, height } = useVideoConfig();
  const vertical = height > width;

  // The profile grid keeps only the middle 3:4 of a Reel cover, so nothing important goes above this line.
  const top = vertical ? (height - (width * 4) / 3) / 2 + 50 : height * 0.05;
  // Capitals in a heavy sans are about 0.72 of their size wide. This keeps the longest line inside.
  const longest = vertical ? Math.max(before.length, marked.length) : before.length + marked.length + 1;
  const size = Math.min((width * 0.92) / (longest * 0.72), height * (vertical ? 0.2 : 0.4));

  return (
    <AbsoluteFill style={{ backgroundColor: look.background, fontFamily: look.font }}>
      <div
        style={{
          position: "absolute",
          top,
          width: "100%",
          textAlign: "center",
          fontSize: size,
          fontWeight: 900,
          lineHeight: 0.98,
          color: look.text,
          whiteSpace: "pre",
        }}
      >
        {before}
        {vertical ? "\n" : " "}
        <span style={{ color: look.mark }}>{marked}</span>
      </div>
      {/* In front of the words. The head should overlap them a little, without hiding a whole letter. */}
      <div
        style={{
          position: "absolute",
          bottom: 0,
          width: "100%",
          height: vertical ? "62%" : "85%",
          display: "flex",
          justifyContent: "center",
          filter: "drop-shadow(0 0 40px rgba(0,0,0,0.35))",
        }}
      >
        {person ? <Img src={staticFile(person)} style={{ height: "100%" }} /> : <Figure />}
      </div>
    </AbsoluteFill>
  );
};
