# Rising Curve

Harnoor’s approved white-background tutorial layout. Use it when the viewer faces a decision and the video teaches a practical next step.

| A · Time cost | C · Concrete outcome |
| --- | --- |
| [![Don’t Waste Your Time](A.jpg)](A.jpg) | [![Build Your First AI Agent](C.jpg)](C.jpg) |

## What to carry forward

- **A** opens with a worry. “Don’t Waste” sets up a cost and “Your Time” makes it personal. Pair it with a video title that names the task. The opening should quickly explain what saves time.
- **C** tells a beginner what they can make. “Build Your” leads into “First AI Agent”. Use this approach when the result itself is the draw.
- Both are approved creative directions. No audience test result or CTR winner has been recorded. To test the wording, keep the video title, portrait, expression, scale, logos, curve and colors fixed. Change the two lines together. Test a new expression in a separate round.
- Keep the leather jacket portrait large on the left, facing right toward the words. Mirror only the cutout. Use black Poppins Bold above the red block and put the payoff in white inside it. Aim for two or three words per line.
- Use three recognizable tools that appear in the video. The examples use Grok Bot, Codex and Claude, in that order. The arrow directs the eye to the black dot where red turns green. The curve is an illustration. Avoid implying measured growth.
- Review at 320 × 180. Check the gaze, hair edge, word spacing, icons and black dot. Leave the bottom right clear for YouTube’s duration overlay. Rewrite cramped copy before shrinking it.

## Render from the repository root

Use Python 3.10+ with Pillow and NumPy. The approved pair was reproduced using Python 3.12, Pillow 13.0.0 and NumPy 2.5.5. The renderer reads the repository’s Poppins Bold and leather jacket cutout directly. It runs locally without an image generation service.

```sh
python3 styles/thumbnails/rising-curve/render.py --out renders/agent
python3 styles/thumbnails/rising-curve/render.py --copy "Run Your" "First Workflow" --out renders/workflow
```

The first command exports A.jpg and C.jpg at 1280 × 720. The second exports custom.jpg. Use separate output folders for successive custom variants. Pass three square PNG paths after `--icons` to change the logo row. The supplied 125 px tiles were prepared from the Grok Bot and Codex app icons and the Claude mark. Keep each mark upright in its source PNG. The renderer tilts the row.

To verify the original pair, run `python3 styles/thumbnails/rising-curve/check.py`. The test compares decoded pixels, ignoring variable JPEG profile metadata.
