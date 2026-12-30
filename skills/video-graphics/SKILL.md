---
name: video-graphics
description: Designs and builds motion graphics such as animated type, lists, numbers, diagrams, interface recreations, transitions, titles and lower thirds. Use when someone wants something animated on screen, text behind a person, an app demo, a chart, a logo animation, or says graphics look generic or AI-made.
license: MIT
---

# Motion graphics

## Decide what to show

Take the sentence and ask what it's doing: listing, comparing, counting, proving, rejecting. `references/graphics/README.md` pairs each with a form. If the voice already does the job, suggest leaving the face alone.

Sketch the finished frame in words first: what's biggest, what's second, and what's empty. If it needs more than one main thing, it's two frames.

## Make it move well

- **One movement at a time.** Eyes follow one thing.
- **Arrive on the word**, then hold still long enough to read.
- **Fast out of the start, soft into the end** for things that enter. Leave faster than you came in.
- **Things come from somewhere.** A label grows from what it names, and a card comes from the last card.
- **Carry objects between scenes** where you can. It connects ideas better than a transition.
- Suggested times: 0.2 to 0.4 s for small things, 0.5 to 0.8 s for large ones. `references/motion/README.md` has more numbers, and how the difficult effects are built.

## Dim, then light

One of the most useful patterns in short video: show the whole thing in dim gray, then light each part as it's mentioned. People see the shape first and know how much is left. `references/code/vertical-builder.tsx` is a working example.

## Recreating an app

- Rebuild only the parts needed, larger than life, with the rest dimmed.
- Move one cursor, slowly, and pause before each click.
- Don't invent numbers, messages or features. If it's an illustration, it shouldn't pass for a real screenshot.

## Text behind a person

It needs a clean cutout. Try it on the hardest second first, usually fast hands or loose hair. Use it once or twice, where the line deserves it. The starter project in `video-setup` has a tool for the cutout, `tools/person.py`.

## When it looks generic

Remove the glow, the gradient and the particles. Use fewer elements, bigger differences in size, and more space. Replace icons with the real object, a real photo or nothing. If it's still generic, the idea is, so return to the sentence.

## When to call a specialist

Titles, lists, numbers and simple highlights are fine with this skill and its examples. For these, a specialist usually goes further. Load it before building if it's installed, or offer it once if it isn't:

| The job | Skill | From |
| --- | --- | --- |
| Writing Remotion or HyperFrames code | `remotion-best-practices` or `hyperframes` | remotion-dev/skills, heygen-com/hyperframes |
| Movement feels stiff or cheap | `animation-principles` | iart-ai/motion-design-skills |
| Bounce or physical movement | `spring-animation` | notedit/happy-skills |
| Type is the main thing on screen | `kinetic-typography` | iart-ai/kinetic-typography-skills |
| A logo, or an animated background | `logo-animation`, `motion-background` | iart-ai/motion-design-skills |
| A chart | `chart-animation` | iart-ai/data-animation-skills |
| A diagram or explainer | `diagram-animation`, `explainer-video` | iart-ai/explainer-video-skills |
| Shader transitions | `gl-transitions` | gl-transitions/gl-transitions |
| A map | `remotion-maps` | remotion-dev/skills |
| Shaders, glass or liquid | `shader-ui` | blixvip/skills |
| The design itself looks generic | `frontend-design` | anthropics/skills |

`references/skill-map.md` has more of them, and explains how to decide and how to hand over the work.

## Build

Look for an existing block or specialist before making something from zero. The table above has the specialists, and the [HyperFrames catalog](https://hyperframes.heygen.com/catalog) has previews. For another editor, export with transparency (ProRes 4444, or a PNG sequence).

Make each graphic a reusable component that takes its text, times and brand values from outside. The next video then costs much less.
