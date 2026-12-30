import React from "react";
import { AbsoluteFill } from "remotion";
import { ramp } from "../../lib/anim";
import { Say } from "../../lib/Say";
import type { Range } from "../../lib/Scenes";
import { C, FONT } from "../theme";
import { at, DURATION, P } from "../words";
import { OPENING } from "./Opening";

export const CLOSING: Range = [OPENING[1], DURATION];

export const Closing: React.FC<{ f: number }> = ({ f }) => {
  const landing = at("finish", 4);
  return (
    <AbsoluteFill>
      <Say f={f} p={P.finish} font={FONT} x={90} y={760} size={140} color={C.ink} br={[2]} mark={{ 4: [C.ink, C.bg] }} out={DURATION + 9} />
      <div style={{ position: "absolute", left: 108, top: 1090, height: 10, width: 640 * ramp(f, landing, landing + 18), background: C.accent }} />
    </AbsoluteFill>
  );
};
