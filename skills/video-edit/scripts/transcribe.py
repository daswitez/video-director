#!/usr/bin/env python3
"""Write down what's said, with the time of every word. Runs on this computer and sends nothing away.

Usage: python transcribe.py VIDEO_OR_AUDIO [--model small] [--language es] [--out FOLDER]

Writes NAME.words.json, which the caption tool reads, and NAME.txt with times, for choosing what to keep.
Needs FFmpeg, and: pip install faster-whisper. The model downloads the first time: base 0.15 GB, small 0.5 GB, large-v3-turbo 1.6 GB.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")


def sound(path):
    """Read the sound with FFmpeg, because the reader inside faster-whisper breaks with some versions of PyAV."""
    import numpy
    try:
        done = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:a:0", "-ac", "1", "-ar", "16000",
                               "-f", "f32le", "-"], capture_output=True)
    except FileNotFoundError:
        sys.exit("FFmpeg isn't installed. The video-setup skill can help.")
    if done.returncode or not done.stdout:
        sys.exit("There's no sound to read in that file.\n" + done.stderr.decode(errors="replace")[-400:])
    return numpy.frombuffer(done.stdout, numpy.float32)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", type=Path)
    ap.add_argument("--model", default="small")
    ap.add_argument("--language", help="such as en or es. Found automatically if left out")
    ap.add_argument("--out", type=Path, help="folder, beside the file by default")
    a = ap.parse_args()
    if not a.file.is_file():
        sys.exit(f"File not found: {a.file}")
    folder = a.out or a.file.parent
    words_file, text_file = folder / f"{a.file.stem}.words.json", folder / f"{a.file.stem}.txt"
    for target in (words_file, text_file):
        if target.exists():
            sys.exit(f"{target} already exists, and may have corrections. Move it, or choose another folder with --out.")
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("faster-whisper isn't installed here. Run: pip install faster-whisper")

    audio = sound(a.file)
    print(f"Loading the {a.model} model. The first time, it downloads.")
    try:
        model = WhisperModel(a.model, device="cpu", compute_type="int8")
    except Exception as problem:  # wrong name, no space or a blocked network
        sys.exit(f"The model couldn't be loaded: {str(problem)[:300]}\n"
                 "Check the name and the connection. On an office network, try setting HF_HUB_DISABLE_XET=1 first.")
    parts, info = model.transcribe(audio, language=a.language, word_timestamps=True, vad_filter=True)
    words, lines = [], []
    for part in parts:
        lines.append(f"[{int(part.start // 60)}:{part.start % 60:04.1f} - {int(part.end // 60)}:{part.end % 60:04.1f}] {part.text.strip()}")
        for w in part.words or []:
            text = w.word.strip()
            if not text:
                continue
            # A piece without a space before it belongs to the previous word, such as "%" or "-up".
            if words and not w.word.startswith(" ") and info.language not in ("zh", "ja", "th", "lo", "my", "yue"):
                words[-1]["text"] += text
                words[-1]["end"] = round(w.end, 2)
            else:
                words.append({"text": text, "start": round(w.start, 2), "end": round(w.end, 2)})
    if not words:
        sys.exit("No speech was found.")
    folder.mkdir(parents=True, exist_ok=True)
    words_file.write_text("[\n" + ",\n".join("  " + json.dumps(w, ensure_ascii=False) for w in words) + "\n]\n", encoding="utf-8")
    text_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Language: {info.language}. {len(words)} words.\nSaved {words_file}\nSaved {text_file}")
    print("Correct names, brands and numbers before making captions.")


if __name__ == "__main__":
    main()
