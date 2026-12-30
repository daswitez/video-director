import React from "react";
import { useF } from "./anim";

export type Range = [number, number];
export type Scene = [Range, React.FC<{ f: number }>];

/** The longest two scenes may overlap, for a transition. */
const MAX_OVERLAP = 15;

/** Stops the render when there's a gap, or an overlap longer than a transition. */
export const checkScenes = (scenes: Scene[], total: number): Scene[] => {
  let prev = 0;
  scenes.forEach(([[a, b]], i) => {
    if (b <= a) throw new Error(`Scene ${i + 1}: empty range [${a}, ${b})`);
    if (a > prev) throw new Error(`Gap before scene ${i + 1}: ${prev} to ${a}`);
    if (prev - a > MAX_OVERLAP) throw new Error(`Overlap of ${prev - a} frames before scene ${i + 1}`);
    prev = b;
  });
  if (prev < total) throw new Error(`Gap at the end: ${prev} to ${total}`);
  return scenes;
};

/** Shows each scene only inside its range `[from, until)`. */
export const Scenes: React.FC<{ scenes: Scene[] }> = ({ scenes }) => {
  const f = useF();
  return (
    <>
      {scenes.map(([[a, b], S], i) => (f >= a && f < b ? <S key={i} f={f} /> : null))}
    </>
  );
};
