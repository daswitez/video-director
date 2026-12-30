// Takes numbered frames from a video and arranges them in contact sheets, to review it by eye.
//
//   node tools/frames.mjs out/video.mp4 --words src/<video>/words.ts --guides
//   node tools/frames.mjs --render <Composition> --words src/<video>/words.ts --guides
//   node tools/frames.mjs out/video.mp4 --at 202,360
//   node tools/frames.mjs out/video.mp4 --every 15
//
//   --words   first word of each phrase, and 8 frames after its last word (change it with --after)
//   --guides  gray boxes where vertical apps put their buttons and text
//   --face    600-1100 draws a red box over the face, measured on a 1080 x 1920 frame
//
// Writes sheets, single frames and index.md to out/frames/<name>/, replacing the last review.

import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, renameSync, rmSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { parseArgs } from "node:util";

const BASE = 30; // the word table is always written at 30 fps
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const { values: o, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    render: { type: "string" },
    words: { type: "string" },
    at: { type: "string" },
    every: { type: "string" },
    after: { type: "string", default: "8" },
    face: { type: "string" },
    guides: { type: "boolean", default: false },
    cols: { type: "string", default: "4" },
    rows: { type: "string", default: "3" },
  },
});
const stop = (message) => {
  console.error(message);
  process.exit(1);
};

let input = positionals[0];
if (o.render) {
  if (!/^[\w-]+$/.test(o.render)) stop("A composition name has only letters, numbers and hyphens.");
  input = path.join(ROOT, "out", `${o.render}-draft.mp4`);
  // The Remotion command is a script, and Windows only starts scripts through a shell
  execFileSync("npx", ["remotion", "render", o.render, `out/${o.render}-draft.mp4`, "--scale=0.5", "--crf=23"], {
    cwd: ROOT, stdio: "inherit", shell: process.platform === "win32",
  });
}
if (!input || !existsSync(input)) stop(input ? `File not found: ${input}` : "Usage: node tools/frames.mjs <video> (--words words.ts | --at 1,2 | --every 15) [--guides]");

const { width, height, r_frame_rate, nb_read_packets } = JSON.parse(
  execFileSync("ffprobe", ["-v", "error", "-select_streams", "v:0", "-count_packets",
    "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets", "-of", "json", input]).toString(),
).streams[0];
const [num, den] = r_frame_rate.split("/").map(Number);
const fps = num / den;
const total = Number(nb_read_packets);

const targets = new Map(); // frame -> why it was chosen
const add = (frame, why) => {
  if (frame >= 0 && frame < total) targets.set(frame, [...(targets.get(frame) ?? []), why].filter(Boolean));
};
if (o.words) {
  const table = readFileSync(o.words, "utf8");
  const real = (frame) => Math.round((frame * fps) / BASE);
  for (const [, id, body] of table.matchAll(/^\s*(\w+)\s*:\s*\{\s*end:\s*\d+\s*,\s*words:\s*\[(.*?)\]\s*,?\s*\}/gms)) {
    const ws = [...body.matchAll(/\[\s*"([^"]*)"\s*,\s*(\d+)\s*\]/g)].map((m) => [m[1], Number(m[2])]);
    if (!ws.length) continue;
    add(real(ws[0][1]), id);
    add(real(ws.at(-1)[1] + Number(o.after)), `${id}: "${ws.at(-1)[0]}" + ${o.after}`);
  }
  if (!targets.size) stop(`No phrases found in ${o.words}`);
}
if (o.at) for (const frame of o.at.split(",")) add(Number(frame));
if (Number(o.every) > 0) for (let frame = 0; frame < total; frame += Number(o.every)) add(frame);
if (!targets.size) stop("No frames chosen. Use --words, --at or --every.");

const frames = [...targets.keys()].sort((a, b) => a - b);
const name = path.basename(input, path.extname(input));
const folder = path.join(ROOT, "out", "frames", name);
rmSync(folder, { recursive: true, force: true });
mkdirSync(folder, { recursive: true });

const scale = width / 1080;
const vertical = Math.abs(height / width - 16 / 9) < 0.01;
const box = (from, until, color) =>
  `drawbox=x=0:y=${Math.round(from * scale)}:w=iw:h=${Math.round((until - from) * scale)}:color=${color}@0.9:t=${Math.max(2, Math.round(4 * scale))}`;
const guides = [];
if (vertical && o.face) guides.push(box(...o.face.split("-").map(Number), "0xFF4433"));
if (vertical && o.guides) guides.push(box(0, 150, "0x888888"), box(1600, 1920, "0x888888"));
if (!vertical && (o.guides || o.face)) console.log("The guides are for 9:16 video, so they were left out.");

const font = [
  "C:/Windows/Fonts/arialbd.ttf",
  "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
  "/System/Library/Fonts/Helvetica.ttc",
  "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
  "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
].find(existsSync);
const fontOption = font ? `fontfile='${font.replace(":", "\\:")}':` : "";
const label = `drawtext=${fontOption}text='f %{frame_num}  %{pts\\:hms}':x=20:y=20:fontsize=${Math.round((vertical ? 44 : 26) * scale)}:fontcolor=white:box=1:boxcolor=black@0.7:boxborderw=10`;
// Nested in pairs, because FFmpeg can't read one very long sum
const anyOf = (list) => (list.length === 1 ? `eq(n\\,${list[0]})` : `(${anyOf(list.slice(0, list.length >> 1))}+${anyOf(list.slice(list.length >> 1))})`);
const perSheet = Number(o.cols) * Number(o.rows);
const sheetRows = Math.min(Number(o.rows), Math.ceil(frames.length / Number(o.cols)));
const filter = [
  `[0:v]${[...guides, label, `select='${anyOf(frames)}'`].join(",")},split=2[full][small]`,
  `[small]scale=${vertical ? 360 : 640}:-2,tile=${o.cols}x${sheetRows}:padding=6:color=black[sheet]`,
].join(";");
execFileSync("ffmpeg", [
  "-y", "-loglevel", "error", "-i", input, "-filter_complex", filter,
  "-map", "[full]", "-fps_mode", "passthrough", path.join(folder, "tmp_%04d.png"),
  "-map", "[sheet]", "-fps_mode", "passthrough", path.join(folder, "sheet_%02d.png"),
], { stdio: "inherit" });
frames.forEach((frame, i) => {
  renameSync(path.join(folder, `tmp_${String(i + 1).padStart(4, "0")}.png`), path.join(folder, `f${String(frame).padStart(5, "0")}.png`));
});

const time = (frame) => `${Math.floor(frame / fps / 60)}:${((frame / fps) % 60).toFixed(2).padStart(5, "0")}`;
writeFileSync(path.join(folder, "index.md"), `# Frames from ${path.basename(input)}

${width} x ${height}, ${Number(fps.toFixed(3))} fps, ${total} frames.${guides.length ? " Red is the face, gray is the app's own buttons and text." : ""}

| Sheet | Frame | Time | Why |
| --- | --- | --- | --- |
${frames.map((frame, i) => `| ${Math.floor(i / perSheet) + 1} | ${frame} | ${time(frame)} | ${targets.get(frame).join(", ")} |`).join("\n")}
`);
console.log(`${frames.length} frames in ${Math.ceil(frames.length / perSheet)} sheets: ${path.relative(process.cwd(), folder)}`);
