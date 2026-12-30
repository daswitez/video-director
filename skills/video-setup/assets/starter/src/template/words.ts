import { timeline, type Phrase } from "../lib/timeline";

/**
 * The only timeline in this video, in frames at 30 fps.
 * `npm run words` creates it from the footage. To fix sync, change a number here.
 */
export const P = {
  start: { end: 52, words: [["Your", 10], ["video", 18], ["starts", 28], ["here.", 38]] },
  finish: { end: 118, words: [["Every", 70], ["word,", 78], ["on", 94], ["its", 98], ["frame.", 104]] },
} as const satisfies Record<string, Phrase>;

export const { at, end } = timeline(P);
export const DURATION = end("finish") + 32;
