# Cullen Kelly: build a system, then react

Source: [The simple thing most colorists never learn](https://www.youtube.com/watch?v=FB3lXE41R5k), 28:36. We read the full transcript and looked at 30 frames. This is a summary in our words, for DaVinci Resolve.

**Best for:** anyone with more than a few shots to grade.

## The idea

The same shot is graded twice. First by instinct: fix what bothers you, then the next thing, until you run out of ideas. Then with a fixed structure. The second is better and takes less effort, because most of it is prepared once and works for every shot.

## The three parts

**1. Image formation: [6:47](https://www.youtube.com/watch?v=FB3lXE41R5k&t=407s).** How camera footage becomes a picture for a screen. Color management, output transform and viewing LUT are names for nearly the same thing. On top of it goes a **look**, which here means creative changes that never vary from shot to shot. In the example, it's a curve with slightly cooler shadows and warmer highlights, turning around middle gray. Both sit at the **end** of the chain and are set **first**, so every correction is judged through them.

**2. The node order: [12:26](https://www.youtube.com/watch?v=FB3lXE41R5k&t=746s).**

| Order of work | Node | Does |
| --- | --- | --- |
| 1 | Prime | Exposure, then contrast |
| 2 | Balance. It sits before Prime in the chain | Color of the light |
| 3 | Saturation | How strong color is |
| 4 | Secondaries, side by side | One color at a time |
| 5 | Windows, side by side | One area at a time |

**3. The right tools: [14:23](https://www.youtube.com/watch?v=FB3lXE41R5k&t=863s).** Each control should change one thing and leave the others alone.

- **Exposure:** the HDR palette's global wheel, which behaves like the lens.
- **Contrast:** contrast with the pivot set to middle gray, so brightness doesn't move. It's 0.391 for ARRI LogC3, the space used here, and different in others.
- **Balance:** one adjustment, on a node set to linear gamma.
- **Saturation:** a node in HSV with only the second channel active. Colors get deeper instead of brighter.
- **Windows:** darken what distracts, instead of brightening the face. If exposure was set for the subject, the subject is already right.

## Two habits worth more than the settings

- **React.** At each step ask whether anything is needed. "Nothing" is a common answer.
- **Most gain for the least effort first.** If someone stops you halfway, the time was still well spent.

## Our opinion

The important difference from common advice is **when** the look goes on. Many tutorials add it last. Here it's first and everything is adjusted under it, which avoids correcting a shot twice. For a series with the same camera and room, that's the way we'd choose.

The video recommends the creator's own free viewing LUT and book. The method works without them.
