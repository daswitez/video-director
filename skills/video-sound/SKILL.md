---
name: video-sound
description: Improves the voice, music, sound effects and loudness of a video. Use when audio is noisy, quiet, uneven or echoey, when music covers the voice, when someone wants sound design or music that fits, or before exporting any video with speech.
license: MIT
---

# Sound

Read `references/sound/README.md` for the order of work, starting settings and what to use when.

## Start with the voice

Measure before changing anything:

```bash
ffmpeg -hide_banner -i INPUT -vn -af loudnorm=I=-14:TP=-1:print_format=summary -f null -
```

Then fix only what's wrong, in this order: noise, low rumble, boxy or sharp tone, uneven volume. A gentle start with FFmpeg:

```bash
ffmpeg -i INPUT -vn -af "highpass=f=80,afftdn=nr=8,acompressor=threshold=-20dB:ratio=3:attack=10:release=150" voice.wav
```

Too much noise removal sounds like talking underwater. A little room noise is better. Strong echo is hard to remove, so if it's bad, recommend recording again closer to the microphone.

## Plan the sound like the picture

Add a sound column to the edit plan. Mark where music starts, changes and stops, and where there's silence. One well-placed silence usually does more than five effects.

## Music

Suggest a feeling, a speed and instruments, then point to the sources in `video-setup`. Check the license for this use: personal, commercial, client or paid ad. Lower it under speech instead of using one level throughout.

## Effects

Match the weight of what happens. A small label gets a small sound. If removing an effect changes nothing, leave it out.

## Be honest about listening

You can measure loudness, peaks, silence and clipping. You may not be able to hear whether it feels right. Say what you measured, then ask the person to listen on a phone and on headphones, and give them the two or three times to check.
