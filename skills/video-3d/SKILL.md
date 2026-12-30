---
name: video-3d
description: Creates 3D shots for video, such as products, phones with real screens, 3D text and logos, exploded views, floating cards, particles or objects placed in real footage. Use when someone asks for 3D, depth, a product render, a camera move through space, Three.js or Blender.
license: MIT
---

# 3D

## First, does it need 3D?

3D is worth it when depth carries the idea: an object you want to touch, something that opens or assembles, a camera that travels between ideas. If a flat version says the same thing, it will be faster and often clearer.

## What makes it look good

In this order:

1. **Light.** Use a large main light from one side, a weaker one opposite, and one from behind to separate the object from the background. An environment image adds reflections, which metal and glass need.
2. **Camera.** One slow, motivated move. A longer lens (a field of view around 25 to 35 degrees) makes products look more expensive than a wide one.
3. **Contact.** A soft shadow where the object meets the ground. Without it, everything floats.
4. **Material.** Real surfaces are rarely perfectly smooth. Small variations in roughness help more than extra geometry.
5. **Restraint.** One object and one idea in the frame.

## Things people often want

| Shot | Approach |
| --- | --- |
| Phone or laptop with a real screen | Put the screenshot or video on the screen as a texture that ignores lighting, so its colors stay true |
| 3D text or logo | Extrude the font or SVG, add a small bevel so edges catch light |
| Exploded view | Move the parts along one axis, one after another, with labels after they stop |
| Cards or photos in space | Flat planes at different depths, with the camera moving instead of the cards |
| Particles becoming a shape | Fixed starting positions from a seed, moving to points on the target |
| An object over real footage | Match the lens and camera height first, then light direction, then shadow, then grain and blur |

## Rendering reliably

- Every movement comes from the current frame, never from a clock, `useFrame`, or unseeded randomness. Frames render out of order, so anything else flickers.
- Load models, textures and fonts before the first frame renders.
- Reuse geometry and materials instead of making new ones on every frame.
- In Remotion, use `<ThreeCanvas>` with a width and height, and `layout="none"` on any `<Sequence>` inside it. If 3D renders blank or slowly, try `--gl=angle`.
- Test one still before rendering the whole shot.

## When to use Blender

Choose it for realistic glass, fabric or liquid, detailed models, or physics. Render it as a video or image sequence with transparency, and treat the result as footage. Keep the camera settings if anything has to be matched later.

`references/code/product-turn.tsx` is a small working Remotion shot. `references/3d/README.md` has ideas and places to study.

## When to call a specialist

A simple object with a slow turn is fine with the example here. For these, a specialist usually goes further. Load it before building if it's installed, or offer it once if it isn't:

| The job | Skill | From |
| --- | --- | --- |
| Light and materials look flat or fake | `threejs-lighting`, `threejs-materials` | CloudAI-X/threejs-skills |
| Complex 3D movement | `threejs-animation` | CloudAI-X/threejs-skills |
| Particles or simulations | `web-sims` | whaleyxbt/claude-motion |
| A scene in Blender | `blender` | digitalsamba/agent-video-toolkit |

`references/skill-map.md` has more of them, and explains how to decide and how to hand over the work.
