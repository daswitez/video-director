---
name: video-learn
description: Reads the results of a published video and turns them into decisions for the next one. Use when someone shares analytics, a retention graph or view counts, asks why a video did badly or well, compares versions of a hook, or wants to know what to change next.
license: MIT
---

# Learn from a published video

One video is a clue. Look for the simplest explanation, and change one thing next time.

## What to ask for

- **YouTube:** the retention graph, the percentage still watching at 30 seconds, click-through rate, and where viewers came from.
- **Shorts:** "stayed to watch", engaged views and average time watched. A view counts as soon as the video starts, so views alone say little.
- **Reels:** watch time, sends, likes, and the share of viewers who don't follow the account. Instagram's Adam Mosseri [named watch time, likes and sends](https://www.socialsamosa.com/news-2/instagram-reveals-key-factors-for-boosting-reach-8646916) as the top three signals in January 2025, with sends mattering more for reaching new people.

A screenshot is enough. Compare with the person's own recent videos, not with averages from the internet.

## Read it

| What you see | Likely cause | Look at |
| --- | --- | --- |
| Few clicks, good retention | Title or thumbnail | The promise, not the edit. See `/video-cover` |
| Many clicks, early drop | The opening doesn't match | The first 30 seconds |
| A sudden dip | People skipped something | Repetition, a long setup, an ad |
| A spike | People watched again | Something useful, or something unclear |
| Slow, steady loss | Normal | The slope compared with other videos |
| People stay but don't follow or send | Pleasant, not useful enough to share | The idea itself |

Watch the exact second where the line changes, next to the edit plan. Say what's evidence and what's a guess.

## Comparing versions

Compare only versions that differ in one thing, posted in similar conditions, after a similar time. Small numbers move by chance. If the difference is small, call it a tie.

## Keep the lesson

Add a few lines to `video-lessons.md` in the project:

```markdown
## [Video], [date]
- **Result:** the two numbers that matter
- **Probably because:** ...
- **Next time:** one change
```

After several videos, look for what repeats. Those patterns belong in the person's brand or style notes. Read this file before planning the next video.
