---
name: clipper-style
description: "Use when Harnoor asks for Clipper, Clipper reels or the Antigravity 9:16 split with a live demo, a white question card and the camera below."
---

# Clipper

[Frame](../../../styles/screenshots/clipper.jpg) · [Six beats](../../../styles/storyboards/clipper.jpg) · [Layout kit](kit/clipper.py)

The [Riley Brown reel](https://www.instagram.com/reels/Dhj1hPoBU8x/) inspired the separation of demo, headline and presenter. The Antigravity reel series uses an original dark window, warm and blue glows, an app badge and a white headline. The sample drawings stand in for camera footage. Use the presenter’s own footage, original wording, and the actual app for production.

Use [Screen Edit](../screen-edit/SKILL.md) for source selection. Follow the [reel rules](../../../docs/rules/reels.md) and [Final Cut handoff](../../../docs/rules/final-cut.md).

## Build one complete example

1. Pick one useful question that makes sense outside the long video. Preserve the spoken lead-in, camera movement and voice. Start with the presenter and a meaningful first demo frame together. Put the opening question on screen immediately.
2. Frame the control and result tightly. Keep the window steady as a real action happens inside it. For an imagined example, label the window “Example” or “Simulated demo” throughout.
3. Show the decision, then the change. For an audio edit, select the silent region, close the gap, then play the join so the viewer can check both words. Update the headline on new ideas. Caption each phrase independently.
4. Hold the outcome long enough to inspect. The viewer should understand the payoff without a second reel or a link. When reviewing a batch, compare every hook and closing frame with a second reviewer at phone size.

## Frame map

Use 1080 × 1920 at 30 fps, Rec. 709. Coordinates are measured from the top left.

| Element | x, y | Size | Treatment |
| --- | --- | --- | --- |
| Stage | 0, 0 | 1080 × 1172 | Ink background with copper and cyan pools, traffic lights and a source label |
| Demo | 40, 219 | 1000 × 520 | Live screen or an animated example, no baked-in talking head |
| Badges | centered at 518, 794 | 104 × 104 each | One to three relevant icons at 126 px spacing |
| Headline | 0, 848 | 1080 × 208 | Black Inter 805 on warm white, up to 77 px, one or two lines |
| Captions | 0, 1060 | 1080 × 104 | White Inter 805 up to 66 px with a 3 px dark stroke |
| Camera | 0, 1172 | 1080 × 748 | Full width, natural color, room above hair and below chin |

Use a short label for the window. Keep app controls visible. Place the most important details away from the right rail. Check the presenter’s highest head position before choosing a crop. Preserve hands when the gesture explains a step.

## Render and hand off

The kit needs Python, Pillow, NumPy and the repository’s variable Inter font. From the kit folder, pass Pillow images of the sizes above. Cache the stage and text layers by cue, then supply the matching demo and camera frames for every tick.

```python
from clipper import stage, title, caption, compose

base = stage("Audio editor · Example", [app_icon])
heading = title("Can AI trim|my pauses?")
words = caption("Listen to this gap.")
frame = compose(base, demo_frame, heading, words, camera_frame)
```

Run `python3 .claude/skills/clipper-style/kit/preview.py` from the repository root to regenerate the two illustrated JPEGs. The demo and presenter are drawn locally with no external downloads.

For Final Cut, put the original camera on the spine. Keep the stage, moving demo, headline and captions on separate connected lanes. Separate badges when they animate. Save the opening title as an alpha movie on its own lane. Give dialogue and effects separate controls. Provide an SRT alongside the vertical MP4.

Check the opening, every source change, and the closing frame at phone size. Confirm the caption reflects the current words, the action is visible, audio stays in sync and no overlay crosses the face. Verify the XML and the MP4 use identical timing and crop.
