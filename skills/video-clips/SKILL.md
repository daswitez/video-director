---
name: video-clips
description: Finds the best moments in a long video and turns them into vertical clips. Use when someone has a podcast, interview, YouTube video, webinar or stream and wants Reels, Shorts, TikToks, highlights or a week of content from it.
license: MIT
---

# Long video to clips

The value is in choosing. A few clips that stand alone beat twenty fragments.

## Find the moments

`SKILL_FOLDER` below means the folder that holds this file. Get a transcript with times, then read all of it before choosing:

```bash
python SKILL_FOLDER/scripts/transcribe.py podcast.mp4
```

An hour can take a while on a normal computer, so test one minute first and say how long the rest may take. A good clip:

- **Starts by itself.** No "as I was saying", and no missing "he" or "it".
- **Has one idea and a payoff.**
- **Has some tension:** a surprise, a disagreement, a confession or a clear answer.
- **Is still true alone.** If the full video adds an important "but", include it or skip the clip.

Listen for laughter, a change of tone and a pause before an answer. Those rarely show in text.

## Offer a short list

| # | From–to | First line | Why it works alone | Look | Risk |
| --- | --- | --- | --- | --- | --- |

Suggest three to six, ranked, and say which one you'd post first. Let the person choose before rendering.

## Cut them

`python SKILL_FOLDER/scripts/rough_cut.py clip-1.csv --size 1080x1920 --fill --out clip-1.mp4` joins the parts and crops them to vertical. The list has `file,start,end,x`, where `x` is the speaker's position from 0 to 1. Use a different `x` for each part when the speaker changes.

1. Start on the strongest sentence, even if it came later. Reordering is fine when the meaning stays the same.
2. Remove the setup, repeats and dead air.
3. Reframe for vertical. With two people, cut to whoever is speaking, or stack them.
4. Add a title only if the first line needs context.
   For an interview, the **Talk clip** and **Illustrated interview** looks in `references/short-form/README.md` are good starting points.
5. Finish with `video-captions`, `video-sound` and `video-review`.

Vary the look a little across a set, so a week of posts doesn't feel like one long post. With enough material, give each kind of clip its own series: lessons, funny moments, behind the scenes. Some large creators even use a separate account for each.

## Use a good clip twice

Simon Squibb's team told [one writer](https://callummcdonnell.substack.com/p/how-we-grew-simon-squibb-from-zero) that they keep their strongest clips and post them again about six months later, sometimes with a new edit. We couldn't check their numbers, but it's cheap to try. Change the first three seconds, and keep a list of what was posted and when.

For a podcast, the best moments can also become a trailer for the full episode. See `references/creators/steven-bartlett.md`.

## Skills that can help

Offer these if the person wants more automation. Both are MIT licensed, and both keep the choice of moments with the person.

- [louisedesadeleer/clipify](https://github.com/louisedesadeleer/clipify): finds moments, reframes to follow the speaker, adds captions
- [AgriciDaniel/claude-shorts](https://github.com/AgriciDaniel/claude-shorts): scores segments and renders captions with Remotion
- [browser-use/video-use](https://github.com/browser-use/video-use): cuts footage by conversation

`references/skill-map.md` explains when to call one and when this skill is enough.

Clipping someone else's content needs their permission. Instagram also limits recommendations for accounts that mostly post [content they didn't create](https://creators.instagram.com/original-content-guidelines/).
