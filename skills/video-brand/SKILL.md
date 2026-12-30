---
name: video-brand
description: Creates or reads a brand guide for video covering color, type, logo, movement and what to avoid. Use when someone wants their videos to look consistent or recognizable, has no defined style, shares a logo or brand file, or says a video doesn't look like them.
license: MIT
---

# Brand

A style is how a video is edited. A brand is whose video it is. This skill gives the person a file that every other skill can follow.

## Where it goes

In their own project, as `brand-NAME/brand.md`, with logos and fonts beside it. Never inside this skill, where an update could erase it and sharing would expose it.

If a brand folder, `DESIGN.md` or brand guide already exists, read it and offer only what's missing for video, which is usually movement, captions and sound.

## Making one

1. **Gather.** Their logo, website, past videos, and two or three videos they like. Ask what they'd hate to look like. That answer is often the most useful.
2. **Propose.** Give one direction with reasons instead of a menu. Choose colors from their logo or the light in their footage.
3. **Test it on video.** Make stills with real footage: one caption, one full-screen idea, one label beside the speaker. Colors that work on a website often fail over skin or dark rooms.
4. **Write it down** with `TEMPLATE.md`, in this folder, once they like it.

## What makes a brand work in video

- **One accent color** with one job. Two colors that both mean "important" cancel each other.
- **One font family** is enough. Check that it's readable at phone size and that its license allows video.
- **One movement habit.** Always cutting hard, or always settling softly, is recognizable even without a logo.
- **A short "never" list.** It prevents more mistakes than the rest of the file.

Check text contrast over the brightest and darkest frames. If it fails on one, define a plate or shadow for it.

## When to call a specialist

A small brand file needs only this skill. For these, a specialist usually goes further. Load it before building if it's installed, or offer it once if it isn't:

| The job | Skill | From |
| --- | --- | --- |
| Turning a website or brand guide into a design file | `design-md` | moesuito/claude-skill-design-md |
| No look at all, and they want options | `theme-factory` | anthropics/skills |
| Colors for movement, gradients and grading | `color-motion` | iart-ai/motion-design-skills |
| Defining how the brand moves | `motion-art-direction` | iart-ai/motion-design-skills |

`references/skill-map.md` has more of them, and explains how to decide and how to hand over the work.
