---
name: video-review
description: Checks a rendered video by looking at real frames, pacing, timing, text, sound and format, then turns feedback into specific changes. Use after any render, before exporting or posting, or when someone says a video feels slow, too busy, cheap, or like AI made it.
license: MIT
---

# Review

`SKILL_FOLDER` below means the folder that holds this file. If `python` isn't found, try `python3`.

Rendering without errors doesn't mean the video works. Look at real frames.

## Look

1. Run `python SKILL_FOLDER/scripts/pacing.py VIDEO` to get a sheet of frames and an estimate of the pacing. It writes to a new folder beside the video.
2. Open the sheet and look at it at phone size.
3. In the starter project from `video-setup`, `npm run frames` takes the frames where each phrase starts and lands, with their numbers on them.
4. Take separate frames just before, during and after each key moment.

## Check

**Meaning**
- Does the first second make sense without sound?
- Does each graphic say something the voice doesn't already say?
- With the graphics hidden, is anything lost? If not, remove them.

**Craft**
- Do things land on their word?
- Is any text cut off, overlapping, or covering the face?
- Can the text be read on a phone, for long enough?
- In vertical video, is the space for the app's buttons clear?
- Do colors, type and movement stay consistent with the plan?

**Sound**
- Is every word clear over the music?
- Are cuts in the voice clean, without clicks or missing breaths?
- Is the loudness consistent? Around -14 LUFS is a common target for online video.

**File**
- Are length, resolution, frame rate and audio what was asked for?

## Signs it was made automatically

- Everything enters with the same fade
- Every sentence has a graphic
- A highlighted word in every line
- Glows, gradients and particles with no reason
- Numbered labels where there's no sequence
- Icons that repeat the word beside them

## Turning feedback into changes

| They say | Try first |
| --- | --- |
| "It drags" | Remove a repeated idea, then shorten the longest shots |
| "Too much" | Remove every second graphic |
| "Make it premium" | Fewer elements, longer holds, no bounce, better light |
| "More energy" | Stronger contrast between shots, earlier cuts, faster entrances |
| "It feels like AI" | Use the list above |
| "Let it breathe" | Add a pause after the main point, not everywhere |

Fix what was asked and check that part again. Say what you checked and what still needs a person's ear or eye. Listening is one of those, unless you really measured it.

## When to call a specialist

One careful look needs nothing else. For these, a specialist usually goes further. Load it before building if it's installed, or offer it once if it isn't:

| The job | Skill | From |
| --- | --- | --- |
| Several rounds of critique and correction | `review-loop` | whaleyxbt/claude-motion |
| The movement is the problem | `animation-principles` | iart-ai/motion-design-skills |
| The design looks generic | `frontend-design` | anthropics/skills |

`references/skill-map.md` has more of them, and explains how to decide and how to hand over the work.

## Report it simply

Start with the verdict: ready, or not yet. Then list at most five changes, the most important first, each with a time and a fix. A long list hides the change that matters.
