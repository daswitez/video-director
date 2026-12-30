import React from "react";
import { AbsoluteFill } from "remotion";
import { Say } from "../../lib/Say";
import type { Range } from "../../lib/Scenes";
import { C, FONT } from "../theme";
import { at, P } from "../words";

export const OPENING: Range = [0, at("finish") - 6];

export const Opening: React.FC<{ f: number }> = ({ f }) => (
  <AbsoluteFill>
    <Say f={f} p={P.start} font={FONT} x={90} y={760} size={140} color={C.ink} br={[2]} hi={{ 3: C.accent }} out={OPENING[1]} />
  </AbsoluteFill>
);
