#!/usr/bin/env python3
"""Cut a person out of the background, or hide a face, for a range of frames.

  python tools/person.py cutout public/source/video.mp4 public/cutout.webm --from 0 --to 210
  python tools/person.py censor public/source/video.mp4 public/censor.webm --from 0 --to 90

cutout: the person, with everything else transparent. Put it over text so the text sits behind them.
censor: only large pixels over the face. Put it over the footage.
Both are transparent WebM files without sound. Their first frame is the frame given in --from.

Needs FFmpeg and: pip install mediapipe opencv-python numpy
The first run downloads a small Google model (0.3 MB, Apache-2.0) to .models/.
"""
import argparse
import subprocess
import sys
import urllib.request
from pathlib import Path

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks.python import BaseOptions, vision

MODELS = Path(__file__).resolve().parent.parent / ".models"
URL = "https://storage.googleapis.com/mediapipe-models/"
SEGMENTER = "image_segmenter/selfie_segmenter/float16/latest/selfie_segmenter.tflite"
FACE = "face_detector/blaze_face_short_range/float16/latest/blaze_face_short_range.tflite"


def model(path):
    file = MODELS / path.rsplit("/", 1)[1]
    if not file.exists():
        MODELS.mkdir(exist_ok=True)
        urllib.request.urlretrieve(URL + path, file)
    return BaseOptions(model_asset_buffer=file.read_bytes())


def refine(mask, gray, radius=8, eps=2e-3):
    """Guided filter (He, Sun and Tang, 2010): makes the edge of the mask follow the picture."""
    size = (2 * radius + 1,) * 2
    mean_i, mean_m = cv2.blur(gray, size), cv2.blur(mask, size)
    slope = (cv2.blur(gray * mask, size) - mean_i * mean_m) / (cv2.blur(gray * gray, size) - mean_i ** 2 + eps)
    offset = mean_m - slope * mean_i
    return np.clip(cv2.blur(slope, size) * gray + cv2.blur(offset, size), 0, 1)


def cutout(fps):
    segmenter = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=model(SEGMENTER), running_mode=vision.RunningMode.VIDEO, output_confidence_masks=True))
    previous = None

    def process(rgb, i):
        nonlocal previous
        h, w = rgb.shape[:2]
        found = segmenter.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), int(i * 1000 / fps))
        mask = np.squeeze(found.confidence_masks[-1].numpy_view()).astype(np.float32)
        gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
        mask = refine(cv2.resize(mask, (w, h)), gray)
        mask = np.clip((mask - 0.5) * 1.6 + 0.5, 0, 1)
        previous = mask if previous is None else 0.7 * mask + 0.3 * previous  # less flicker
        return np.dstack([rgb, (previous * 255).astype(np.uint8)])
    return process


def censor(fps, blocks=9):
    detector = vision.FaceDetector.create_from_options(vision.FaceDetectorOptions(
        base_options=model(FACE), running_mode=vision.RunningMode.VIDEO, min_detection_confidence=0.4))
    box = None

    def process(rgb, i):
        nonlocal box
        h, w = rgb.shape[:2]
        faces = detector.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), int(i * 1000 / fps)).detections
        out = np.zeros((h, w, 4), np.uint8)
        if faces:
            b = max((f.bounding_box for f in faces), key=lambda b: b.width * b.height)
            now = np.array([b.origin_x + b.width / 2, b.origin_y + b.height / 2, b.width * 1.7, b.height * 1.9])
            box = now if box is None else 0.6 * now + 0.4 * box
        elif box is None:
            process.missed += 1
            return out
        else:
            process.guessed += 1  # keeps the last position, so the face isn't shown by accident
        cx, cy, bw, bh = box
        x0, x1 = int(max(0, cx - bw / 2)), int(min(w, cx + bw / 2))
        y0, y1 = int(max(0, cy - bh / 2)), int(min(h, cy + bh / 2))
        if x1 > x0 and y1 > y0:
            tiny = cv2.resize(rgb[y0:y1, x0:x1], (blocks, blocks), interpolation=cv2.INTER_AREA)
            out[y0:y1, x0:x1, :3] = cv2.resize(tiny, (x1 - x0, y1 - y0), interpolation=cv2.INTER_NEAREST)
            out[y0:y1, x0:x1, 3] = 255
        return out
    process.missed = process.guessed = 0
    return process


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("mode", choices=["cutout", "censor"])
    parser.add_argument("video")
    parser.add_argument("output")
    parser.add_argument("--from", dest="first", type=int, default=0)
    parser.add_argument("--to", dest="last", type=int, required=True)
    args = parser.parse_args()
    if Path(args.output).resolve() == Path(args.video).resolve():
        sys.exit("The output would replace the original. Choose another name.")

    video = cv2.VideoCapture(args.video)
    if not video.isOpened():
        sys.exit(f"Can't open {args.video}")
    fps = video.get(cv2.CAP_PROP_FPS)
    for _ in range(args.first):  # reading is slower than jumping, but always lands on the right frame
        video.grab()
    process = {"cutout": cutout, "censor": censor}[args.mode](fps)
    encoder, count = None, 0
    while count < args.last - args.first:
        ok, bgr = video.read()
        if not ok:
            break
        frame = process(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB), count)
        if encoder is None:
            h, w = frame.shape[:2]
            encoder = subprocess.Popen(
                ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}", "-r", f"{fps:.5f}",
                 "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "20", "-row-mt", "1",
                 "-cpu-used", "3", "-auto-alt-ref", "0", args.output], stdin=subprocess.PIPE)
        encoder.stdin.write(frame.tobytes())
        count += 1
    if encoder is None:
        sys.exit("No frames in that range.")
    encoder.stdin.close()
    if encoder.wait():
        sys.exit("FFmpeg couldn't write the file.")
    print(f"{count} frames: {args.output}")
    if args.mode == "censor":
        if process.missed:
            print(f"WARNING: no face found in the first {process.missed} frames, so they aren't covered.")
        if process.guessed:
            print(f"No face found in {process.guessed} frames. They use its last position.")
        print("Watch it frame by frame before publishing. Detection can miss a face.")


if __name__ == "__main__":
    main()
