// Finds the frame each word is spoken on, using whisper.cpp on this computer.
//
//   node tools/transcribe.mjs public/source/video.mp4 [--lang en] [--model large-v3-turbo]
//   node tools/transcribe.mjs public/source/video.mp4 --compare src/<video>/words.ts
//
// Writes out/words/<name>.words.json, and <name>.words.ts to copy into src/<video>/words.ts.
// It never edits src/. --compare lists words in a table that are 3 or more frames from the audio.
// The first run downloads whisper.cpp and the model to .whisper/. large-v3-turbo is about 1.6 GB,
// medium 1.5 GB, small 0.5 GB and base 0.15 GB. Smaller ones are faster and less accurate.

import { execFileSync, spawnSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, renameSync, rmSync, statSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { parseArgs } from "node:util";

const FPS = 30; // the base for every table, whatever the video uses
const WHISPER_VERSION = "1.7.6"; // 1.7 or newer is needed for word timing with large-v3-turbo
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const WHISPER = path.join(ROOT, ".whisper");
const CPP = path.join(WHISPER, `cpp-${WHISPER_VERSION}`);
const OUT = path.join(ROOT, "out", "words");

const { values: options, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    lang: { type: "string", default: "auto" },
    model: { type: "string", default: "large-v3-turbo" },
    compare: { type: "string" },
  },
});
const input = positionals[0];
if (!input || !existsSync(input)) {
  console.error(input ? `File not found: ${input}` : "Usage: node tools/transcribe.mjs <video> [--lang en] [--model small] [--compare words.ts]");
  process.exit(1);
}

const name = path.basename(input, path.extname(input));
const wav = path.join(OUT, `${name}.16k.wav`);

async function runWhisper() {
  const { downloadWhisperModel, installWhisperCpp, toCaptions, transcribe } = await import("@remotion/install-whisper-cpp");
  if (process.platform === "win32") {
    // Recent Windows downloads use another folder layout than the package expects, so arrange it here
    const bin = path.join(CPP, "build", "bin");
    if (!existsSync(path.join(bin, "whisper-cli.exe"))) {
      const zip = path.join(WHISPER, "whisper.zip");
      mkdirSync(path.join(CPP, "build"), { recursive: true });
      const url = `https://github.com/ggml-org/whisper.cpp/releases/download/v${WHISPER_VERSION}/whisper-bin-x64.zip`;
      execFileSync("curl", ["-fsSL", "-o", zip, url], { stdio: "inherit" });
      const quote = (p) => `'${p.replaceAll("'", "''")}'`;
      execFileSync("powershell.exe", ["-NoProfile", "-NonInteractive", "-Command",
        `Expand-Archive -Force -LiteralPath ${quote(zip)} -DestinationPath ${quote(CPP)}`], { stdio: "inherit" });
      renameSync(path.join(CPP, "Release"), bin);
      rmSync(zip);
    }
  } else {
    await installWhisperCpp({ to: CPP, version: WHISPER_VERSION, printOutput: false });
  }
  await downloadWhisperModel({ model: options.model, folder: WHISPER, printOutput: true });
  const output = await transcribe({
    inputPath: wav,
    whisperPath: CPP,
    whisperCppVersion: WHISPER_VERSION,
    model: options.model,
    modelFolder: WHISPER,
    tokenLevelTimestamps: true,
    language: options.lang,
    printOutput: false,
  });

  // Whisper returns pieces of words. A piece that starts with a space opens a new word.
  const found = [];
  for (const c of toCaptions({ whisperCppOutput: output }).captions) {
    const last = found.at(-1);
    if (!last || /^\s/.test(c.text)) {
      found.push({ text: c.text.trim(), startMs: c.timestampMs ?? c.startMs, endMs: c.endMs, confidence: c.confidence });
    } else {
      last.text += c.text;
      last.endMs = c.endMs;
      if (c.confidence !== null) last.confidence = Math.min(last.confidence ?? 1, c.confidence);
    }
  }
  return found;
}

/** Quiet parts of the audio, as [from, until] frames. An independent check on Whisper. */
function findSilences() {
  const log = spawnSync("ffmpeg", ["-hide_banner", "-i", wav, "-af", "silencedetect=noise=-35dB:d=0.25", "-f", "null", "-"], { encoding: "utf8" }).stderr;
  const marks = [...log.matchAll(/silence_(start|end): (-?[\d.]+)/g)].map((m) => [m[1], Math.max(0, Math.round(Number(m[2]) * FPS))]);
  return marks.flatMap(([kind, frame], i) => (kind === "start" && marks[i + 1]?.[0] === "end" ? [[frame, marks[i + 1][1]]] : []));
}

/** Moves each word inside the stretch of voice it belongs to, because the audio is more reliable. */
function alignToVoice(words, silences) {
  words.forEach((w, i) => {
    const prev = words[i - 1];
    if (prev) w.start = Math.max(Math.min(w.start, prev.end), prev.start + 1);
    w.end = Math.max(w.end, w.start + 1);
  });
  const total = words.at(-1).end;
  const spans = [];
  let open = 0;
  for (const [a, b] of silences) {
    if (a > open) spans.push([open, a]);
    open = b;
  }
  if (open < total) spans.push([open, total]);

  let current = 0;
  const spanOf = words.map((w) => {
    const k = spans.findIndex(([, b]) => (w.start + w.end) / 2 < b);
    current = Math.max(current, k === -1 ? spans.length - 1 : k);
    return current;
  });
  // Whisper often starts a sentence just before the pause that precedes it. Move it after.
  const closes = (w) => /[.?!…]$/.test(w.text);
  words.forEach((w, i) => {
    const k = spanOf[i];
    if (!i || !closes(words[i - 1]) || spanOf[i - 1] !== k || k + 1 >= spans.length) return;
    let last = i;
    while (spanOf[last + 1] === k) last++;
    const tail = words.slice(i, last + 1);
    if (spans[k][1] - w.start <= (2 * FPS) / 3 && !tail.some(closes)) for (let j = i; j <= last; j++) spanOf[j]++;
  });
  spans.forEach(([a, b], k) => {
    const inside = words.filter((_, i) => spanOf[i] === k);
    const letters = inside.reduce((n, w) => n + w.text.length + 1, 0);
    let seen = 0;
    inside.forEach((w, i) => {
      const even = a + ((b - a) * seen) / letters;
      seen += w.text.length + 1;
      const heard = Math.min(b - 1, Math.max(a, w.start));
      w.start = i ? Math.max(inside[i - 1].start + 1, Math.round((even + heard) / 2)) : a || w.start;
      if (i) inside[i - 1].end = w.start;
      w.end = Math.max(b, w.start + 1);
    });
  });
}

/** Groups words into phrases, at the end of a sentence or at a pause of a quarter second. */
function toPhrases(words) {
  const phrases = [];
  words.forEach((w, i) => {
    const prev = words[i - 1];
    if (!prev || /[.?!…]$/.test(prev.text) || w.start - prev.end >= FPS / 4) phrases.push([]);
    phrases.at(-1).push(w);
  });
  const used = new Set();
  return phrases.map((ws) => {
    const clean = ws.map((w) => w.text.toLowerCase().normalize("NFD").replace(/[^a-z0-9]/g, ""));
    const longest = clean.sort((a, b) => b.length - a.length)[0] || "phrase";
    const base = /^\d/.test(longest) ? `n${longest}` : longest;
    let id = base;
    for (let n = 2; used.has(id); n++) id = `${base}_${n}`;
    used.add(id);
    return [id, ws];
  });
}

function compare(words, file) {
  const table = [...readFileSync(file, "utf8").matchAll(/\[\s*"([^"]*)"\s*,\s*(\d+)\s*\]/g)].map((m) => [m[1], Number(m[2])]);
  const plain = (s) => s.toLowerCase().normalize("NFD").replace(/[^\p{L}\p{N}]/gu, "");
  console.log(`\n${file}, ${table.length} words:`);
  let from = 0;
  let clean = true;
  for (const [text, start] of table) {
    const step = words.slice(from, from + 6).findIndex((w) => plain(w.text) === plain(text));
    if (step === -1) {
      console.log(`  ${text}@${start}: not found in the audio`);
      clean = false;
      continue;
    }
    const heard = words[from + step].start;
    from += step + 1;
    if (Math.abs(heard - start) >= 3) {
      console.log(`  ${text}: table ${start}, audio ${heard} (${heard > start ? "+" : ""}${heard - start})`);
      clean = false;
    }
  }
  if (clean) console.log("  Every word is within 2 frames.");
}

mkdirSync(OUT, { recursive: true });
execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", input, "-vn", "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", wav], { stdio: "inherit" });

// Whisper is the slow part, so its result is reused until the file or the options change
const cacheFile = path.join(OUT, `${name}.whisper.json`);
const { size, mtimeMs } = statSync(input);
const key = [size, mtimeMs, options.model, options.lang].join("|");
const cached = existsSync(cacheFile) ? JSON.parse(readFileSync(cacheFile, "utf8")) : null;
const heard = cached?.key === key ? cached.heard : await runWhisper();
writeFileSync(cacheFile, JSON.stringify({ key, heard }));

const words = heard
  .filter((w) => /[\p{L}\p{N}]/u.test(w.text))
  .map((w) => ({ ...w, start: Math.round((w.startMs / 1000) * FPS), end: Math.round((w.endMs / 1000) * FPS) }));
if (!words.length) {
  console.error("No words found. Check that the video has a voice, and try --lang with its language.");
  process.exit(1);
}
const silences = findSilences();
alignToVoice(words, silences);

const phrases = toPhrases(words);
const rows = phrases.map(([id, ws]) => `  ${id}: { end: ${ws.at(-1).end}, words: [${ws.map((w) => `[${JSON.stringify(w.text)}, ${w.start}]`).join(", ")}] },`);
writeFileSync(path.join(OUT, `${name}.words.json`), JSON.stringify({ fps: FPS, model: options.model, words }, null, 2));
writeFileSync(
  path.join(OUT, `${name}.words.ts`),
  `import { timeline, type Phrase } from "../lib/timeline";

// Made by tools/transcribe.mjs from ${path.basename(input)}, in frames at ${FPS} fps.
// Correct names and misheard words, and rename the phrases, before using it.
export const P = {
${rows.join("\n")}
} as const satisfies Record<string, Phrase>;

export const { at, end } = timeline(P);
export const DURATION = end("${phrases.at(-1)[0]}") + 30;
`,
);

const list = (ws) => ws.map((w) => `${w.text}@${w.start}`).join(", ");
const unsure = words.filter((w) => w.confidence !== null && w.confidence < 0.5);
const lost = words.filter((w) => silences.some(([a, b]) => w.start > a + 2 && w.start < b - 2));
console.log(`${words.length} words in ${phrases.length} phrases: ${path.relative(process.cwd(), path.join(OUT, `${name}.words.ts`))}`);
if (unsure.length) console.log(`Check the text of: ${list(unsure)}`);
if (lost.length) console.log(`Check the timing of these, which start inside a silence: ${list(lost)}`);
if (options.compare) compare(words, options.compare);
