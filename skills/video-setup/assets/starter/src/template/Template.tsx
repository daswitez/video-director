import React from "react";
import { AbsoluteFill } from "remotion";
import { checkScenes, Scenes } from "../lib/Scenes";
import { Closing, CLOSING } from "./scenes/Closing";
import { Opening, OPENING } from "./scenes/Opening";
import { C } from "./theme";
import { DURATION } from "./words";

const SCENES = checkScenes([[OPENING, Opening], [CLOSING, Closing]], DURATION);

/**
 * Starting point: copy this folder to `src/<video>/` and register it in Root.tsx.
 * With footage, put <Plate src={staticFile("source/video.mp4")} /> under <Scenes>.
 */
export const Template: React.FC = () => (
  <AbsoluteFill style={{ background: C.bg, WebkitFontSmoothing: "antialiased" }}>
    <Scenes scenes={SCENES} />
  </AbsoluteFill>
);
