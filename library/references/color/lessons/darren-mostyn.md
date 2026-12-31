# Darren Mostyn: which scope answers which question

Source: [How I ACTUALLY Read My Scopes](https://www.youtube.com/watch?v=6m3AR-hNsSw), 14:07. We read the full transcript and looked at 30 frames. This is a summary in our words, for DaVinci Resolve.

**Best for:** anyone who has the scopes open and doesn't know what to look for.

## One question, one scope

| Question | Scope | Why not another one |
| --- | --- | --- |
| Is the exposure right? Is there contrast? | [Waveform](https://www.youtube.com/watch?v=6m3AR-hNsSw&t=63s) | It follows the picture from left to right, so you can find the bright side of the room |
| Is it balanced? | [Parade](https://www.youtube.com/watch?v=6m3AR-hNsSw&t=187s) | Compare the tops of red, green and blue on something white |
| Are the darks lost? | [Histogram](https://www.youtube.com/watch?v=6m3AR-hNsSw&t=300s) | A pile against the left edge is easy to see. It doesn't say where in the picture |
| Is there too much color? Which one? | [Vectorscope](https://www.youtube.com/watch?v=6m3AR-hNsSw&t=380s) | Extreme saturation can look normal on a waveform |

Contrast also stretches the vectorscope, because adding contrast adds saturation. That doesn't make it a tool for measuring contrast.

## Three shots, read aloud: [9:20](https://www.youtube.com/watch?v=6m3AR-hNsSw&t=560s)

1. **A warm room.** Low contrast, little blue, and one red spike that turns out to be a sweater. Open the highlights a little, bring blue up, then make the red denser and slightly less saturated.
2. **A very yellow train.** Everything leans one way. The first tool tried makes it worse, so it's undone and another is used. The vectorscope guides, and the picture decides.
3. **[A car at night](https://www.youtube.com/watch?v=6m3AR-hNsSw&t=730s).** Nearly everything is in the bottom third, and that's right. Moving the trace to the center makes it "correct" and takes away the warmth of the night.

## What to take from it

- **Night should stay low.** Filling the scope isn't the goal.
- **Leave some room at the top.** Only the brightest point goes there.
- **Skin near its line is enough.** Being consistent between shots matters more than touching it.
- **Separate skin from the wall.** If the background sits opposite skin on the vectorscope, people stand out. A small change in the blue was enough.
- **Check what a spike is** before correcting it. It may be a sweater.
- **Play the shot** before grading. The light may change halfway.

## Our opinion

The third example is the most valuable minute, because automatic correction makes exactly that mistake, and an assistant reading only numbers would too. That's why `color_check.py` measures, and a person decides.
