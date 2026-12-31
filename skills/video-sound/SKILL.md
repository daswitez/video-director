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
ffmpeg -n -i INPUT -map 0:v? -map 0:a:0 -c:v copy -af "highpass=f=80,afftdn=nr=8,acompressor=threshold=-20dB:ratio=3:attack=10:release=150" -c:a aac -b:a 256k clean.mp4
```

Too much noise removal sounds like talking underwater. A little room noise is better. Strong echo is hard to remove, so if it's bad, recommend recording again closer to the microphone.

## Plan the sound like the picture

Add a sound column to the edit plan. Mark where music starts, changes and stops, and where there's silence. One well-placed silence usually does more than five effects.

## Music

Suggest a feeling, a speed and instruments, then point to the sources in `video-setup`. Check the license for this use: personal, commercial, client or paid ad. Lower it under speech instead of using one level throughout. This does it automatically, and brings the music back in the pauses:

```bash
ffmpeg -n -i cut.mp4 -stream_loop -1 -i music.mp3 -filter_complex "[0:a]asplit[voice][guide];[1:a]volume=-14dB[low];[low][guide]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[music];[voice][music]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89:level=0[out]" -map 0:v -map "[out]" -c:v copy -c:a aac -b:a 256k cut-music.mp4
```

`-14dB` is the music alone. Lower it if the person has to concentrate to understand the voice, and repeat with a new file name.

## Effects

Match the weight of what happens. A small label gets a small sound. If removing an effect changes nothing, leave it out.

## When to call a specialist

Cleaning a voice, lowering music and setting loudness are covered here. For these, a specialist usually goes further. Load it before building if it's installed, or offer it once if it isn't:

| The job | Skill | From |
| --- | --- | --- |
| Several effects, or a mix made in code | `sound-design` | whaleyxbt/claude-motion |
| Cutting the picture to music | `beat-sync-editing` | iart-ai/motion-design-skills |
| Converting or extracting audio | `ffmpeg` | digitalsamba/agent-video-toolkit |

`references/skill-map.md` has more of them, and explains how to decide and how to hand over the work.

## Be honest about listening

You can measure loudness, peaks, silence and clipping. You may not be able to hear whether it feels right. Say what you measured, then ask the person to listen on a phone and on headphones, and give them the two or three times to check.
