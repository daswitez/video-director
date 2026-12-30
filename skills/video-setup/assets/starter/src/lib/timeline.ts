/** One phrase: the frame it ends on, and the frame each word starts on (30 fps base). */
export interface Phrase {
  end: number;
  words: readonly (readonly [string, number])[];
}

/** Readers for the word table: `at("phrase", i)` and `end("phrase")`. */
export const timeline = <T extends Record<string, Phrase>>(P: T) => ({
  /** Frame where word i of the phrase starts. */
  at: (id: keyof T, i = 0): number => {
    const w = P[id].words[i];
    if (!w) throw new Error(`Phrase "${String(id)}" has no word ${i}`);
    return w[1];
  },
  /** Frame where the phrase ends. */
  end: (id: keyof T): number => P[id].end,
});
