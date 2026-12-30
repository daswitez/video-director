import React from "react";
import { inE, ramp } from "./anim";
import type { Phrase } from "./timeline";

/** Each word rises from behind a mask on the frame it's spoken. */
export const Say: React.FC<{
  f: number;
  p: Phrase;
  font: string;
  x: number;
  y: number;
  size: number;
  color: string;
  /** Frame when it has finished leaving. */
  out: number;
  /** Words [from, until) of the phrase. */
  range?: [number, number];
  /** Start a new line before these words. */
  br?: number[];
  /** Color by word number. */
  hi?: Record<number, string>;
  /** Highlighter as [background, text], by word number. */
  mark?: Record<number, [string, string]>;
  align?: "left" | "center" | "right";
  weight?: number;
}> = ({ f, p, font, x, y, size, color, out, range, br = [], hi = {}, mark = {}, align = "left", weight = 900 }) => {
  const ws = p.words;
  const [a, b] = range ?? [0, ws.length];
  if (f < ws[a][1] - 4 || f >= out) return null;
  const lines: number[][] = [[]];
  for (let i = a; i < b; i++) {
    if (br.includes(i)) lines.push([]);
    lines[lines.length - 1].push(i);
  }
  const shift = { left: "0", center: "-50%", right: "-100%" }[align];
  const leave = ramp(f, out - 8, out, 0, 1, inE);
  return (
    <div
      style={{
        position: "absolute", left: x, top: y, transform: `translateX(${shift})`, textAlign: align, whiteSpace: "nowrap",
        fontFamily: font, fontWeight: weight, fontSize: size, lineHeight: 1.06, letterSpacing: "-0.03em", color,
      }}
    >
      {lines.map((line, li) => (
        <div key={li}>
          {line.map((i) => {
            const start = ws[i][1] - 3;
            const enter = ramp(f, start, start + 13);
            const m = mark[i];
            return (
              // The padding keeps accents and descenders (Á, g, p) inside the mask
              <span
                key={i}
                style={{
                  display: "inline-block", overflow: "hidden", verticalAlign: "top", position: "relative",
                  padding: "0.12em 0.13em 0.16em", margin: "-0.12em 0 -0.16em",
                }}
              >
                {m ? (
                  <span
                    style={{
                      position: "absolute", left: "0.02em", right: "0.02em", top: "0.22em", bottom: "0.16em",
                      borderRadius: "0.14em", background: m[0], transformOrigin: "left center",
                      transform: `scaleX(${ramp(f, start + 3, start + 14) * (1 - leave)})`,
                    }}
                  />
                ) : null}
                <span
                  style={{
                    display: "inline-block", position: "relative", color: m ? m[1] : (hi[i] ?? color),
                    transform: `translateY(${(1 - enter) * 125 - leave * 130}%)`,
                  }}
                >
                  {ws[i][0]}
                </span>
              </span>
            );
          })}
        </div>
      ))}
    </div>
  );
};
