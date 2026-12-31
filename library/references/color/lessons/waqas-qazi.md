# Waqas Qazi: foundation first, look last

Source: [Your Color Grades Look Bad Because You're Doing Everything in the Wrong Order](https://www.youtube.com/watch?v=iWWf5XMUj1Q), 25:56. We read the full transcript and looked at 30 frames. This is a summary in our words, for DaVinci Resolve.

**Best for:** a scene of several shots from one camera, and anyone who starts with a LUT.

## The idea

Three forest shots are graded twice. In the first pass, a film LUT goes on at once. Then it's too strong, so it's weakened, then contrast, then saturation, then a dark window, and every shot needs a different repair. In the second pass, the look arrives after everything matches, and one look works on all three.

## The order: [7:00](https://www.youtube.com/watch?v=iWWf5XMUj1Q&t=420s)

1. **Choose a hero frame,** the shot where we see the subject best. Everything is built around it.
2. **Normalize.** One transform in, from the camera's log to a wide working space, and one out, to Rec.709 gamma 2.4. In the example they're the first and last of six nodes.
3. **Balance, shot by shot.** Exposure and temperature, with the HDR offset. The forest was too green, and the hands showed it.
4. **Adjust.** Contrast around the right pivot, then overall saturation. The pivot shown is 0.336 for DaVinci Wide Gamut and 0.435 for Rec.709.
5. **Control single colors.** Greens and yellows come down, so the brown wood and the hands can be seen. The look will add strength later, so the prepared image should feel a little quiet.
6. **Check with charts.** [False color](https://www.youtube.com/watch?v=iWWf5XMUj1Q&t=1113s) on the same hand in every shot shows small exposure differences the eye misses.
7. **Look,** once, over the whole scene.

The same six named nodes are on every shot, so a change can be copied to the others and later corrections have a place.

## Signs that the order is wrong: [23:49](https://www.youtube.com/watch?v=iWWf5XMUj1Q&t=1429s)

- The LUT has to rescue the picture.
- Every shot needs a different fix.
- Matching feels impossible, which means it started too late.
- The list of nodes grows while the image gets worse.

## Our opinion

The false color check on one repeated object is the best trick here, and it's free in Resolve. The part about looks shows the creator's own paid plugin. Any look works at that step, including ours.
