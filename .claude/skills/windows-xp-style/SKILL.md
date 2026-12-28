---
name: windows-xp-style
description: Use when Harnoor requests Windows XP, XP desktop visuals or the Predictions 2027 A+B look. Compose active windows, desktop transitions and matching animated diagrams. Pair with screen-edit for a full edit.
---

# Windows XP visuals

[Approved frame](../../../styles/screenshots/long-windows-xp.jpg) · [Six-panel storyboard](../../../styles/storyboards/windows-xp.jpg) · [Reusable Python kit](kit/xp.py)

For a full video, use [Screen Edit](../screen-edit/SKILL.md) for timing, sources and captions. For a visual insert, keep the surrounding edit intact.

## Desktop

- Start with the kit’s procedural sky and softened green hills, a blue taskbar with green Start button, bevels, title icons and window controls. Give the active source the saturated title bar. Dim the live camera bar. Keep real app pixels and camera colors intact.
- At 1280×720 use the camera content box (36,158,362,416) and the evidence box (430,100,814,474), in x, y, width, height. Track the face with headroom. Reserve the strip around y=604 for Inter captions and y=679 onward for the taskbar. Scale the entire layout proportionally. For vertical, rebuild with evidence above the live camera.
- Treat windows as functional. Name the active tab after the source, update the clock from timeline time and move focus on a real action. Expand from the taskbar in about 8 frames at 30 fps. A quiet click belongs on a visible action. Keep chrome still during reading.
- For an approved early graphic, stagger small windows in empty space on either side of the presenter. A 360×220 content area fits a single comparison or a moving object. Keep these light enough to see the filmed entrance.

## Predictions A+B variant

After the spoken hook, cascade short aligned windows from actual later scenes. The reference uses eight images held four frames each, then lands on a Blender desk. Keep one shape fixed across the cut. Move toward the CRT until its sketch fills the frame. Match tokens to coins, data to server stacks or an Enter press to a real result. Use a small number of these transitions at meaningful changes.

Alternate the desktop with dark, warm-accented presenter shots, deep navy data close-ups and interactive Excalidraw diagrams. Animate the pointer, selection and consequence in order. Let a statistic resolve beside its source. Return to a legible hold before another burst. The simpler XP desktop works without Blender.

## Kit

Use Python with Pillow, NumPy and OpenCV. Add this skill’s kit folder to the import path. Pass PIL RGB images already framed for their content. The helper preserves aspect ratio and returns a fresh preview image. Use separate layers for editable delivery.

```python
from xp import compose
frame = compose(camera, screen, "Jobs outlook", seconds=310)
```

For custom layouts use desk.copy(), win() and tab(). Keep titles short. Check the longest title against all three controls. On the original workstation, the approved references are predictions-2027/Predictions-2027-AB-v2.mp4, fullab.py, inkab.py and ab/Motion.blend. Inspect 00:06, 00:51–00:56, 06:19 and 16:59. Reuse the motion and replace the subject matter.
