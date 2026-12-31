# Skill map: who does what

These skills decide **what** to show and **why**. Specialists, written by other people, know **how** to build one kind of thing very well. This page says when to bring one in, and which.

## Does this need a specialist?

| Situation | Do this |
| --- | --- |
| The idea, plan or words aren't settled | Stay with our skills. A specialist would polish the wrong thing |
| One simple element, such as a title, a list or a zoom | Build it with our examples or the starter project |
| Writing code for Remotion or HyperFrames | Load that engine's official skill first. Its rules change, and remembered ones may be old |
| The job is a craft of its own: 3D light, shaders, maps, logos, springs, After Effects | Use the specialist |
| It's a large part of the video, or the moment people should remember | Use the specialist |
| A first try works but looks stiff, generic or cheap | Use the specialist for that problem, then compare |

## How to use one

1. **Look at the skills available in this session.** If one below is there, load it before writing code, and say so in a few words: "Using `spring-animation` for the bounce."
2. **If it isn't installed,** offer it once with its name, what it adds, its license and the command. Wait for a yes, because skills can run code. A newly installed skill may only appear in a new session.
3. **If they say no,** continue with what's here and say what will be simpler.
4. **Give it the decisions already made:** the plan, brand, word times, format and safe areas. It fills in the craft and doesn't restart the direction.
5. **Check the result** with `video-review`, as with anything else.

One specialist per job, and usually no more than two or three in a video.

## Choose the engine

| Situation | Suggested engine | Why |
| --- | --- | --- |
| A project already exists | Whatever it uses | Moving engines is rarely worth it |
| Synced talking head, templates, many versions of one video | **Remotion** | Reusable components and exact control by frame |
| Someone who knows HTML and CSS but not React | **HyperFrames** | Plain web files, no build step |
| They want ready-made blocks to adapt | **HyperFrames** | Its registry has hundreds |
| Cuts, vertical crops, captions, color, audio | **FFmpeg** alone, through the scripts in `video-edit`, `video-captions`, `video-color` and `video-export` | An animation engine would be extra work |
| Realistic 3D or complex models | **Blender**, then import the render | Three.js gets slow and hard to light |
| They finish in Premiere, Resolve, Final Cut or CapCut | Any, exporting transparent graphics | The person keeps control of the final edit |

Give one recommendation with the reason, instead of a list of options.

## Choose the specialists

### Building in an engine

| Job | Skill | Where |
| --- | --- | --- |
| Any Remotion code | `remotion-best-practices`, which leads to the other official ones | remotion-dev/skills |
| Remotion captions, maps, rendering | `remotion-captions`, `remotion-maps`, `remotion-render` | remotion-dev/skills |
| Any HyperFrames work | `hyperframes`, then `hyperframes-cli` | heygen-com/hyperframes |
| A ready-made block, before building by hand | `hyperframes-registry` | heygen-com/hyperframes |
| Moving a Remotion project to HyperFrames | `remotion-to-hyperframes` | heygen-com/hyperframes |
| Bringing in a Figma design | `figma` | heygen-com/hyperframes |
| After Effects | `ae-extendscript` to control it, `after-effects` for expressions and templates | blixvip/skills, iart-ai/motion-design-skills |

### Planning and direction

| Job | Skill | Where |
| --- | --- | --- |
| Choosing which lines of a talking head get a visual | `motion-plan` | blixvip/skills |
| One movement language for the whole video | `motion-art-direction` | iart-ai/motion-design-skills |
| Framing and where things enter | `shot-composition` | iart-ai/motion-design-skills |
| Color, gradients and grading for mood | `color-motion` | iart-ai/motion-design-skills |
| Avoiding a generic design | `frontend-design`, `theme-factory` | anthropics/skills |
| Writing the look down | `design-md` | moesuito/claude-skill-design-md |
| Rebuilding a reference to study its structure | `reverse-any-video` | heygen-com/hyperframes |

### Motion graphics

| Job | Skill | Where |
| --- | --- | --- |
| Movement that feels stiff, floaty or cheap | `animation-principles` | iart-ai/motion-design-skills |
| Bounce, elasticity, many items moving together | `spring-animation` | notedit/happy-skills |
| Animating frames that are already designed | `motion-animate` | blixvip/skills |
| Animated type | `kinetic-typography` | iart-ai/kinetic-typography-skills |
| Lower thirds | `lower-thirds` | iart-ai/tiktok-video-skills |
| A logo | `logo-animation` | iart-ai/motion-design-skills |
| A logo or brand promo, start to finish in Remotion | `remotion-motion-graphics` | Boriwatopal/agent-skill-remotion-motion-graphics |
| Animated backgrounds | `motion-background` | iart-ai/motion-design-skills |
| Shader accents, liquid or glass effects | `shader-ui` | blixvip/skills |
| Transitions | `gl-transitions`, or `remotion-transitions` for custom ones | gl-transitions/gl-transitions, ashad001/remotion-transitions |
| Explainers and diagrams | `explainer-video`, `diagram-animation` | iart-ai/explainer-video-skills |
| Charts | `chart-animation` | iart-ai/data-animation-skills |
| A hand-made, playful look | `motion-video` | mos-ski/motion-video-skill |
| A whole studio-style piece in Remotion | `extreme-motion-design` | dev-isaacmello/extreme-motion-design |
| Generative art | `algorithmic-art` | anthropics/skills |
| Real textures, models and references, so it doesn't look generated | `motion-assets` | blixvip/skills |
| Effects that follow a face or sit behind a person | `effects`. Its license is unclear for paid work | Vibha-Ramprakash/claude-video-effects |

### 3D

| Job | Skill | Where |
| --- | --- | --- |
| Light, materials, movement in Three.js | `threejs-lighting`, `threejs-materials`, `threejs-animation` | CloudAI-X/threejs-skills |
| Particles, machines and simulations | `web-sims` | whaleyxbt/claude-motion |
| Blender | `blender` | digitalsamba/agent-video-toolkit |

### Footage, captions and sound

| Job | Skill | Where |
| --- | --- | --- |
| Cutting raw footage | `video-use` | browser-use/video-use |
| Clips from a long video | `clipify` or `shorts` | louisedesadeleer/clipify or AgriciDaniel/claude-shorts |
| Hooks, pace and loops for vertical video | `short-form-video` | iart-ai/tiktok-video-skills |
| Karaoke or highlighted captions | `caption-animation` | iart-ai/tiktok-video-skills |
| Cutting to music, J-cuts, speed ramps | `beat-sync-editing` | iart-ai/motion-design-skills |
| Sound effects and mixing | `sound-design` | whaleyxbt/claude-motion |
| Correcting and grading color | Our `video-color` first. `color-grade` to fit a correction by measurement | isaacrowntree/color-grade-ai |
| Working inside DaVinci Resolve | `davinci-resolve-mcp`, a connection and not a skill | samuelgursky/davinci-resolve-mcp |
| Converting, resizing, extracting audio | `ffmpeg` | digitalsamba/agent-video-toolkit |

### Product films, covers and critique

| Job | Skill | Where |
| --- | --- | --- |
| A product video from a website or app | `video-shotcraft` | Vincentwei1021/video-shotcraft |
| YouTube titles, hooks and thumbnails | `title-craft`, `hook-writing`, `thumbnail-design` | thecraighewitt/skills |
| Making the thumbnail image | `thumbnail` | blixvip/skills |
| Critique and correction rounds | `review-loop` | whaleyxbt/claude-motion |
| A full directed process with quality checks | `make-awesome-video` | NewTurn2017/make-awesome-video |

Install any of them with `npx skills add OWNER/REPO --skill NAME`. Links and licenses are in the `video-setup` skill, in `references/tools.md`. The job matters more than the name: if another installed skill does it, use that one.

`motion-pipeline`, `make-awesome-video` and `extreme-motion-design` run a whole video their own way. Use one of them **instead of** `video-director`, not together.

Two repositories use the name `threejs-animation`. Installing both can overwrite one, so choose one.

The skills in this set all start with `video-`, such as `video-shorts`, so they don't clash with others. If one is missing, offer to install it with the same `npx skills add` command, or do that step with what's here.

## Common combinations

- **Everything, as code:** the full workflow in `video-setup`, with a starter project.
- **YouTube talking head:** Whisper, one engine, its official skill. Add `motion-plan` if the plan feels thin.
- **Reels from a long video:** Whisper, FFmpeg, `short-form-video`, `caption-animation`.
- **Explainer without footage:** one engine, `explainer-video`, `animation-principles`.
- **Product film:** Remotion with `@remotion/three`, `threejs-lighting`, `sound-design`.
- **Graphics for another editor:** one engine, exporting ProRes 4444 or another format with transparency.

## When skills disagree

They will, because each was written by someone with different taste. Keep the person's request first, then the brand, then the direction agreed in the plan. Within what's left, prefer the calmer advice, since adding energy later is easier than removing clutter.
