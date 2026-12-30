import React from "react";
import { ramp, useF } from "./anim";
import type { Range } from "./Scenes";
import type { Phrase } from "./timeline";

interface Chunk {
  from: number;
  until: number;
  words: (readonly [string, number])[];
}

/** Splits phrases into short groups. A group stays until the next one, or until the pause. */
export const chunk = (P: Record<string, Phrase>, max = 3, maxChars = 18): Chunk[] =>
  Object.values(P).flatMap((p) => {
    const groups: (readonly [string, number])[][] = [[]];
    p.words.forEach((word) => {
      const g = groups[groups.length - 1];
      const len = g.reduce((n, [x]) => n + x.length + 1, 0) + word[0].length;
      const full = g.length >= max || len > maxChars || /[,;:]$/.test(g[g.length - 1]?.[0] ?? "");
      if (g.length && full) groups.push([word]);
      else g.push(word);
    });
    return groups.map((g, i) => ({ from: g[0][1], until: groups[i + 1]?.[0][1] ?? p.end + 6, words: g }));
  });

/** Word-by-word captions. `hidden` lists ranges where a graphic already says it. */
export const Captions: React.FC<{
  chunks: Chunk[];
  font: string;
  y: number;
  size: number;
  color: string;
  accent: string;
  keywords?: string[];
  hidden?: Range[];
  weight?: number;
}> = ({ chunks, font, y, size, color, accent, keywords = [], hidden = [], weight = 800 }) => {
  const f = useF();
  if (hidden.some(([a, b]) => f >= a && f < b)) return null;
  const c = chunks.findLast((k) => f >= k.from - 2 && f < k.until);
  if (!c) return null;
  const bare = (w: string) => w.toLowerCase().replace(/[^\p{L}\p{N}]/gu, "");
  return (
    <div
      style={{
        position: "absolute", left: 60, right: 60, top: y, textAlign: "center", fontFamily: font, fontWeight: weight,
        fontSize: size, lineHeight: 1.1, letterSpacing: "-0.02em", textShadow: "0 4px 24px rgba(0,0,0,0.6)",
      }}
    >
      {c.words.map(([w, t], i) => {
        const p = ramp(f, t - 2, t + 6);
        return (
          <span
            key={i}
            style={{
              display: "inline-block", margin: "0 0.13em", opacity: p,
              color: keywords.includes(bare(w)) ? accent : color, transform: `translateY(${(1 - p) * 0.35}em)`,
            }}
          >
            {w}
          </span>
        );
      })}
    </div>
  );
};
