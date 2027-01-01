---
name: white-ink-style
description: Use for White Ink, the Gemini switching reference or white sketches on black with a live presenter. Pair with Screen Edit for demos.
---

# White Ink

[Sample](../../../styles/screenshots/long-white-ink.jpg) · [Six frames](../../../styles/storyboards/white-ink.jpg) · [Drawing kit](kit/ink.py)

For a presenter explaining a process, give the viewer a single drawing to follow. Each new mark shows an action or its consequence. Keep the speaker's voice continuous as you move between the camera, the drawing and the real example.

## Reference

In [Why Everyone Is Switching to Gemini](https://www.youtube.com/watch?v=vhOw9vBFt58), look at these transitions.

- [00:20](https://www.youtube.com/watch?v=vhOw9vBFt58&t=20s) moves from the presenter to two outlines. The labels come next. Establish the comparison before naming either side.
- [01:01](https://www.youtube.com/watch?v=vhOw9vBFt58&t=61s) holds the drawing in place. A dashed line extends from an existing object to introduce another one.
- [02:24](https://www.youtube.com/watch?v=vhOw9vBFt58&t=144s) switches to a live left portrait. The list beside it gains one row at a time.
- [03:50](https://www.youtube.com/watch?v=vhOw9vBFt58&t=230s) shows two ways to handle the same input. Small checks appear in order so the viewer can trace the difference.

Borrow the timing and spacing. Draw fresh objects from the speaker's own example. Keep reference footage, branding and dialogue out of the edit.

## Cut the scene

1. Open on the original camera take. Leave the full hook clear. Return to full camera for opinions and punchlines.
2. Choose a recognizable object such as a microphone, file or receipt. Put it on black and leave room for the consequence. A wide diagram can use the full frame. For a running explanation, keep the live portrait on the left, about 35% of the width and 80% of the height with 4% left margin. Keep the whole head and shoulders visible. Use the right half for one compact illustration.
3. Draw the connection as the speaker explains the action. Preserve the object's location when the result appears. For two paths, align the same input on both rows. Give the finished result at least 1.5 seconds.
4. For a product or factual claim, show the actual source. Pair with [Screen Edit](../screen-edit/SKILL.md) for screen sync, captions, privacy and corrections. Show a readable crop of the relevant control, the action and the changed state. A sketch can explain what happened between those shots.
5. Only when requested, place the drawing inside a [Windows XP](../windows-xp-style/SKILL.md) evidence window. Fit the whole drawing to the content rectangle. Keep the desktop, camera and window controls outside the illustration.

## Premium polish

At 1920 × 1080 use black, warm white 4 px lines and one accent for the decision. Use Inter for short labels and Caveat for a handwritten note. Keep at most six words in a diagram. Leave a clear lower strip for captions if used. Reposition labels above it. Use a fixed seed for each path so the hand stays still during holds. Settle short reveals in 8–10 frames at 30 fps. Time each cue to a spoken word and move one thing at a time.

Keep a separate Final Cut lane per drawing, arrow, note, caption, live camera and real source. Use the [long-form checks](../../../docs/rules/long-form.md) and [Final Cut rules](../../../docs/rules/final-cut.md). Inspect at phone width. Check the cue frame, the result and the cut back to camera.

## Sound

Keep voice clear at −14 LUFS with at most 5 LU range. Keep the demo free of music. If the action benefits from sound, choose a short pencil stroke, page turn or soft click from Ocular. Use at most three per minute. Leave ordinary cuts, zooms and caption changes silent.

## Build a drawing

The [original example](kit/sample.py) uses a synthetic waveform. The top row contains a false start. After the circle and cut mark, the same remaining peaks appear below. No source footage or audio is required. Run from the repository root with Pillow installed.

```sh
python3 scripts/vedit.py py .claude/skills/white-ink-style/kit/sample.py
```

For a new example, add the kit directory to the Python import path. Pass a scene-relative frame number. Return one RGBA layer per independently editable object. Use the black composite only for preview.

```python
from PIL import ImageDraw
from ink import ACCENT, layer, reveal, stroke

def check(frame):
    mark = layer()
    stroke(ImageDraw.Draw(mark), [(805, 540), (920, 661), (1115, 409)],
           progress=reveal(frame, cue=24), color=ACCENT, width=8)
    return mark
```

The example's `parts(frame)` returns a dictionary of named layers. Use transparent frames for missing entries when rendering a full run. For the sample, render frames 0 through 224 to hold the final state for nearly two seconds.
