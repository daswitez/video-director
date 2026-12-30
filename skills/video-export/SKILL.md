---
name: video-export
description: Creates final video files for Instagram, TikTok, YouTube or a client, with the right size, loudness, subtitles and names, and checks them. Use when someone wants to export, compress, resize, deliver or publish a video, says a file is too big or looks bad after upload, or needs several formats.
license: MIT
---

# Export

`SKILL_FOLDER` below means the folder that holds this file. If `python` isn't found, try `python3`.

## Settings that work almost everywhere

| | Vertical (Reels, TikTok, Shorts) | Horizontal (YouTube) |
| --- | --- | --- |
| Size | 1080 x 1920 | 1920 x 1080, or 3840 x 2160 from 4K footage |
| Frame rate | Same as the footage | Same as the footage |
| Video | H.264, high quality | H.264, high quality |
| Sound | AAC, 48 kHz, about -14 LUFS | Same |

[YouTube Shorts](https://support.google.com/youtube/answer/15424877?hl=en) can be up to three minutes and must be square or vertical. A Short over one minute with an active copyright claim gets blocked, so take care with music. Other limits change often, so check the platform when one matters.

## Do it

```bash
python SKILL_FOLDER/scripts/export_video.py MASTER.mp4 --for vertical
python SKILL_FOLDER/scripts/export_video.py MASTER.mp4 --for youtube
```

It levels the sound, writes a new file beside the original, then checks size, length, sound and loudness. It won't stretch or crop. If the shape is wrong, it stops, because a new shape needs a new layout and not only a new size.

Keep a high quality master as well. Every platform compresses again, so sending an already compressed file makes it worse.

## When to call a specialist

Normal files for each platform are covered here. For these, a specialist usually goes further. Load it before building if it's installed, or offer it once if it isn't:

| The job | Skill | From |
| --- | --- | --- |
| Rendering from Remotion | `remotion-render` | remotion-dev/skills |
| Rendering from HyperFrames | `hyperframes-cli` | heygen-com/hyperframes |
| Unusual formats or conversions | `ffmpeg` | digitalsamba/agent-video-toolkit |

`references/skill-map.md` has more of them, and explains how to decide and how to hand over the work.

## Before handing over

- Watch the first and last two seconds. Black frames and cut-off words hide there.
- Check that the cover works as a small image, and inside the crop of the profile grid. `/video-cover` helps with both.
- Use names people understand: `topic_vertical_v2.mp4`.
- Include the subtitle file for YouTube.
- List the music and footage used, with their licenses. Clients will ask.

If AI made something that looks real, check the platform's labeling rule.

Uploading is the person's step. If they ask you to publish, confirm the account, the text and the time first.
