#!/usr/bin/env python3
"""Make captions from timed words: a subtitle file, or text on the video.

Usage: python captions.py srt WORDS.json [--out FILE.srt]
       python captions.py burn VIDEO WORDS.json [--out FILE.mp4] [--at SECONDS] [--words 4] [--font Arial]
                          [--size 78] [--color FFFFFF] [--key "word,other"] [--key-color FFD84D]
                          [--height 0.58] [--plate]

WORDS.json is a list of {"text", "start", "end"} in seconds, as transcribe.py writes it.
--at saves one image, to check the look first. --height goes from 0 at the top to 1 at the bottom.
--size is for a picture 1080 wide and adapts to others. Never replaces a file. Needs FFmpeg for burn.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

PAUSE = .35  # seconds of silence that always start a new phrase


def run(command, cwd=None):
    try:
        done = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=cwd)
    except FileNotFoundError:
        sys.exit("FFmpeg isn't installed. The video-setup skill can help.")
    if done.returncode:
        sys.exit("FFmpeg failed:\n" + done.stderr[-800:])
    return done.stdout


def load(path):
    try:
        words = json.loads(path.read_text(encoding="utf-8-sig"))
        words = [{"text": str(w["text"]).strip(), "start": float(w["start"]), "end": float(w["end"])} for w in words]
    except (OSError, ValueError, KeyError, TypeError) as problem:
        sys.exit(f"Can't read {path}: {problem!r}")
    words = [w for w in words if w["text"]]
    if not words:
        sys.exit("There are no words in that file.")
    for a, b in zip(words, words[1:]):
        if b["start"] < a["start"]:
            sys.exit(f"The words are out of order near \"{b['text']}\" at {b['start']} s.")
    return words


def phrases(words, most, letters, longest):
    groups = []
    for word in words:
        last = groups[-1] if groups else None
        text = " ".join(w["text"] for w in last) if last else ""
        if (not last or len(last) >= most or word["start"] - last[-1]["end"] > PAUSE or text[-1] in ".!?…"
                or len(text) + 1 + len(word["text"]) > letters or word["end"] - last[0]["start"] > longest
                or (text[-1] in ",;:" and len(text) > letters * .4)):
            groups.append([word])
        else:
            last.append(word)
    for before, after in zip(groups, groups[1:]):  # don't leave a lonely word from the same sentence
        if (len(after) == 1 or len(after) * 4 < len(before)) and len(before) > 2 and before[-1]["text"][-1] not in ".!?…" \
                and after[0]["start"] - before[-1]["end"] <= PAUSE:
            both = before + after
            half = sum(len(w["text"]) + 1 for w in both) / 2
            middle = min(range(1, len(both)), key=lambda n: abs(sum(len(w["text"]) + 1 for w in both[:n]) - half))
            before[:], after[:] = both[:middle], both[middle:]
    timed = []
    for i, group in enumerate(groups):
        following = groups[i + 1][0]["start"] if i + 1 < len(groups) else float("inf")
        timed.append((group[0]["start"], max(group[0]["start"] + .05, min(group[-1]["end"] + .3, following)), group))
    return timed


def srt(words):
    def clock(t):
        ms = round(t * 1000)
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"

    def lines(text):
        if len(text) <= 42:
            return text
        cuts = [m.start() for m in re.finditer(" ", text)]
        best = min(cuts, key=lambda c: abs(c - len(text) / 2)) if cuts else 0
        return text[:best] + "\n" + text[best + 1:] if best else text

    blocks = [f"{n}\n{clock(a)} --> {clock(b)}\n{lines(' '.join(w['text'] for w in group))}\n"
              for n, (a, b, group) in enumerate(phrases(words, 16, 80, 6), 1)]
    return "\n".join(blocks)


def ass(words, a, width, height):
    def clock(t):
        cs = round(t * 100)
        return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"

    def color(text):
        text = text.strip("#")
        if not re.fullmatch(r"[0-9a-fA-F]{6}", text):
            sys.exit("Colors look like FFD84D")
        return f"&H00{text[4:]}{text[2:4]}{text[:2]}".upper()

    def plain(text):
        return re.sub(r"[^\w]", "", text).lower()

    scale = min(width, height) / 1080
    size, side = round(a.size * scale), round(width * .1)
    keys = {plain(k) for k in a.key.split(",") if plain(k)}
    border = (f"3,{16 * scale:.1f},0" if a.plate else f"1,{2.5 * scale:.1f},{2.5 * scale:.1f}")
    head = ("[Script Info]\nScriptType: v4.00+\nWrapStyle: 0\nScaledBorderAndShadow: yes\n"
            f"PlayResX: {width}\nPlayResY: {height}\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, "
            "StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
            f"Style: Main,{a.font.replace(',', ' ')},{size},{color(a.color)},&H00FFFFFF,&H30000000,&H60000000,-1,0,0,0,100,100,0,0,"
            f"{border},5,{side},{side},0,1\n\n[Events]\n"
            "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    rows = []
    for start, end, group in phrases(words, a.words, 28, 4):
        text = " ".join((f"{{\\c{color(a.key_color)}&}}{w}{{\\c{color(a.color)}&}}" if plain(w) in keys else w)
                        for w in (x["text"].replace("\\", "/").replace("{", "(").replace("}", ")") for x in group))
        rows.append(f"Dialogue: 0,{clock(start)},{clock(end)},Main,,0,0,0,,{{\\pos({width // 2},{round(height * a.height)})}}{text}")
    return head + "\n".join(rows) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="job", required=True)
    s = sub.add_parser("srt")
    s.add_argument("words_file", type=Path)
    s.add_argument("--out", type=Path)
    b = sub.add_parser("burn")
    b.add_argument("video", type=Path)
    b.add_argument("words_file", type=Path)
    b.add_argument("--out", type=Path)
    b.add_argument("--at", type=float)
    b.add_argument("--words", type=int, default=4)
    b.add_argument("--font", default="Arial")
    b.add_argument("--size", type=float, default=78)
    b.add_argument("--color", default="FFFFFF")
    b.add_argument("--key", default="")
    b.add_argument("--key-color", default="FFD84D")
    b.add_argument("--height", type=float, default=.58)
    b.add_argument("--plate", action="store_true", help="a dark box behind the text")
    a = ap.parse_args()
    words = load(a.words_file)

    if a.job == "srt":
        out = a.out or a.words_file.with_name(a.words_file.name.split(".words")[0].removesuffix(".json") + ".srt")
        if out.exists():
            sys.exit(f"{out} already exists. Choose another name with --out.")
        out.write_text(srt(words), encoding="utf-8")
        print(f"Saved {out}")
        return

    if not a.video.is_file():
        sys.exit(f"File not found: {a.video}")
    out = (a.out or a.video.with_name(a.video.stem + ("-caption-test.jpg" if a.at is not None else "-captions.mp4"))).resolve()
    if out.exists():
        sys.exit(f"{out} already exists. Choose another name with --out.")
    if not 0 < a.height < 1 or a.words < 1 or a.size <= 0:
        sys.exit("--height goes between 0 and 1, and --words and --size must be positive.")
    data = json.loads(run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_streams", "-of", "json", str(a.video)]))
    if not data.get("streams"):
        sys.exit("This file has no picture.")
    info = data["streams"][0]
    width, height = info["width"], info["height"]
    if abs(int(next((d["rotation"] for d in info.get("side_data_list", []) if "rotation" in d), 0))) % 180 == 90:
        width, height = height, width
    with tempfile.TemporaryDirectory() as folder:  # a plain name avoids escaping Windows paths
        (Path(folder) / "captions.ass").write_text(ass(words, a, width, height), encoding="utf-8")
        source = str(a.video.resolve())
        if a.at is not None:
            run(["ffmpeg", "-v", "error", "-n", "-ss", str(a.at), "-copyts", "-i", source, "-vf", "ass=captions.ass",
                 "-frames:v", "1", "-q:v", "3", str(out)], folder)
        else:
            run(["ffmpeg", "-v", "error", "-n", "-i", source, "-map", "0:v:0", "-map", "0:a:0?",
                 "-vf", "ass=captions.ass,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                 "-c:a", "copy", "-movflags", "+faststart", str(out)], folder)
    print(f"Saved {out}")
    if height > width and not .14 <= a.height <= .65:
        print("Careful: at that height, the app's buttons may cover the text.")


if __name__ == "__main__":
    main()
