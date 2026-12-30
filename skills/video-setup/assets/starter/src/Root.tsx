import React from "react";
import { Composition } from "remotion";
import { BASE_FPS } from "./lib/anim";
import { Template } from "./template/Template";
import { DURATION } from "./template/words";

const FPS = 30;

export const RemotionRoot: React.FC = () => (
  <Composition
    id="Template"
    component={Template}
    durationInFrames={Math.round((DURATION * FPS) / BASE_FPS)}
    fps={FPS}
    width={1080}
    height={1920}
  />
);
