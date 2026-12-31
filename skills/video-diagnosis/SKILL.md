---
name: video-diagnosis
description: Finds out why a video isn't working, then recommends the best skill for it, from this set or from other authors, with links. Use when someone describes a vague problem such as "my videos look amateur", "nobody watches" or "something feels wrong", asks what's wrong with their video, or asks which skill or tool fits before installing anything. To simply make or edit a video, use video-director.
license: MIT
---

# Diagnosis

`SKILL_FOLDER` below means the folder that holds this file. If `python` isn't found, try `python3`.

People describe symptoms. "I need better effects" often means the opening is slow or the voice is hard to hear. Find the cause first, then recommend the least that fixes it. This skill recommends, and `video-director` runs a whole project.

## 1. Look before asking

- Read the request, and look at what's in the project: footage, script, a finished video, results, a brand folder.
- If there's a video, look at frames from it and check its sound. If you can't open it, say so, and call the diagnosis a guess.
- See what's already installed:

```bash
python SKILL_FOLDER/scripts/check_setup.py
```

## 2. Ask only what changes the answer

Three questions at most, in one message, and only the ones the files don't answer:

1. What are you making, and where will people watch it?
2. What do you have now: an idea, a script, footage or a finished video?
3. What bothers you most, or what happened when you posted it?

If the request is already clear, skip this and answer.

## 3. Find the cause

Check in this order, because a problem higher up can't be fixed lower down: **idea, words, picture and sound, edit, graphics, cover.**

| What they say | Often the cause | How to check | Our skill |
| --- | --- | --- | --- |
| "I don't know where to start" | No clear first step | What exists already? | `video-setup` with no tools, `video-story` with only an idea |
| "It looks amateur" | Sound, light or too many styles | Listen without the picture, then look without sound | `video-sound`, `video-color`, `video-brand` |
| "I want it to look cinematic" | Light and choices first, color second | Is there one clear light and one main thing in the frame? | `video-youtube` for its cinematic references, then `video-color` |
| "The color is wrong" or "my shots don't match" | White balance, log or mixed cameras | Compare two neighboring shots as stills | `video-color` |
| "It's boring" or "it's slow" | Repeated ideas, a late start | Does it improve from the second sentence? | `video-script`, then `video-review` |
| "It feels flat" or "it's just information" | Events joined by "and then", nothing to wonder about | Can the viewer guess what comes next, and be wrong? | `video-story`, then `video-script` |
| "People leave in the first seconds" | The opening doesn't match the promise | Compare the title with the first five seconds | `video-script`, `video-shorts` |
| "Nobody clicks" | Title and cover | Look at the cover at phone size | `video-cover` |
| "Few views" | Could be the idea, the opening or the cover | Results from several videos | `video-learn` |
| "I want it like this creator" | A decision they like, not an effect | Ask which moment they like | `video-study` |
| "I want to do a challenge" or "a vlog that isn't boring" | No rule, no way to lose | Can they say the goal and the limit in one sentence? | `video-youtube` |
| "I need motion graphics" | An idea that's hard to picture, or a wish for energy | What would the viewer not understand without it? | `video-plan`, then `video-graphics` |
| "I want 3D" | Same question | Does turning the object explain something? | `video-3d` |
| "I have hours of footage" | Choosing, not effects | Is there a transcript? | `video-edit`, or `video-clips` for short ones |
| "The cuts feel wrong" or "it's all one speed" | Rhythm never changes, or cuts always land on the beat | Give each part an energy from 1 to 5 | `video-edit` |
| "The captions are wrong" | Transcription or timing | Read ten seconds against the voice | `video-captions` |
| "It looks bad after upload" | Export settings, or a file compressed twice | Check size and quality of the file they uploaded | `video-export` |
| "I want to do this every week" | Repeating the same work by hand | How many steps repeat? | `video-setup`, full workflow |
| "Something doesn't work" | A missing or old tool | The setup check | `video-setup` |

The causes here are common ones, not certainties. When two fit, name both and say how to tell them apart.

## 4. Choose the skills

- **One to start, two more at most.** A long list leaves the person where they began.
- **Ours first** when it covers the job. They're about decisions and work together.
- **Someone else's** when the job needs special knowledge, such as Remotion rules, 3D light or following a speaker's face. `references/skill-map.md` says which fits each job, and `references/tools.md` has the links and licenses. Prefer one that's already installed.
- **If neither has it,** search with `npx skills find "WORDS"`. Say that it isn't one we've looked at, and read its files before suggesting an install.
- **No skill at all** is a good answer when the fix is to record again closer to the microphone.

Use only links from those files or from a page you've opened. A remembered repository name may not exist.

## 5. Give the result

Keep it short enough to read on a phone:

```markdown
**What's happening:** the cause, in one or two sentences, and what shows it
**How sure I am:** sure, probably, or a guess, and what would confirm it
**Start with:** `/skill-name`, and what it will change
**Then:** one or two more, only if needed
**From other authors:** name, link, license, what it adds and the command to install it. Or "nothing needed"
**Leave for later:** what they asked for that won't help yet, and why
**First step:** something they can do in the next ten minutes
```

Then offer to begin with the first skill. If they say yes, use it, and carry over what you learned so they don't repeat themselves. Installing someone else's skill needs its own yes, because it can run code on their computer.

## Examples

**"My Reels look cheap, I want 3D text."** The file has echo in the voice and three different fonts. Start with `video-sound`, then `video-brand`. Leave 3D for later, because people would still hear the echo.

**"I have a two-hour podcast and need content for the week."** The cause is clear, so there are no questions. Start with `video-clips`, then `video-captions`. From other authors, [clipify](https://github.com/louisedesadeleer/clipify) (MIT) if they want the frame to follow the speaker automatically.

**"I want a video of my product turning, like an Apple ad."** Start with `video-plan` to decide what the turn shows, then `video-3d`. From other authors, `threejs-lighting` from [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) (MIT), because light is what makes it look real.
