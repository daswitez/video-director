/**
 * Vertical captions: groups timed words into short phrases and marks chosen words.
 * Shows: breaking at pauses, punctuation and speaker changes, a fixed position, and a color per speaker.
 * Tested with Remotion 4.0.553 and React 19. Register it at 1080x1920, 30 fps, 180 frames.
 * Needs: remotion. Place it over your footage and replace `words` with your transcript.
 */
import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";

type Word = { text: string; start: number; end: number; key?: boolean; speaker?: 1 | 2 };

// Placeholder look. Replace with values from the brand folder.
const look = { text: "#ffffff", key: "#ffd84d", second: "#9be7ff", font: "sans-serif" };

const words: Word[] = [
  { text: "The", start: 0.3, end: 0.4 },
  { text: "hour", start: 0.4, end: 0.8 },
  { text: "doesn't", start: 0.8, end: 1.1 },
  { text: "matter.", start: 1.1, end: 1.7 },
  { text: "The", start: 2.2, end: 2.3 },
  { text: "first", start: 2.3, end: 2.7, key: true },
  { text: "task", start: 2.7, end: 3.1, key: true },
  { text: "does.", start: 3.1, end: 3.6 },
  { text: "Even", start: 3.7, end: 4.0, speaker: 2 },
  { text: "on", start: 4.0, end: 4.2, speaker: 2 },
  { text: "Mondays?", start: 4.2, end: 4.8, speaker: 2 },
];

const MAX_WORDS = 4;
const PAUSE = 0.35; // seconds of silence that always start a new phrase

export const toPhrases = (list: Word[]): Word[][] => {
  const phrases: Word[][] = [];
  for (const word of list) {
    const phrase = phrases[phrases.length - 1];
    const before = phrase?.[phrase.length - 1];
    if (!before || phrase.length >= MAX_WORDS || word.start - before.end > PAUSE || word.speaker !== before.speaker || /[.!?,;:]$/.test(before.text)) phrases.push([word]);
    else phrase.push(word);
  }
  return phrases;
};

const phrases = toPhrases(words);

export const VerticalCaptions: React.FC = () => {
  const { fps } = useVideoConfig();
  const time = useCurrentFrame() / fps;
  // Stay a moment after the last word, unless the next phrase has started.
  const phrase = phrases.find((p, i) => {
    const end = Math.min(p[p.length - 1].end + 0.3, phrases[i + 1]?.[0].start ?? Infinity);
    return time >= p[0].start && time < end;
  });
  if (!phrase) return null;

  return (
    <AbsoluteFill style={{ top: "54%", height: "10%", alignItems: "center", justifyContent: "center" }}>
      <div style={{ maxWidth: "80%", textAlign: "center", fontFamily: look.font, fontSize: 78, fontWeight: 800, lineHeight: 1.1, letterSpacing: "-0.03em", textShadow: "0 4px 24px rgba(0,0,0,0.6)" }}>
        {phrase.map((word) => (
          <span key={word.start} style={{ color: word.key ? look.key : word.speaker === 2 ? look.second : look.text, opacity: time >= word.start ? 1 : 0 }}>
            {word.text}{" "}
          </span>
        ))}
      </div>
    </AbsoluteFill>
  );
};
