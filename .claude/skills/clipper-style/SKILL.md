---
name: clipper-style
description: Use for Clipper, Antigravity split reels and standalone reels from technical long-form videos or walkthroughs. Apply the editorial steps even when another visual style is requested.
---

# Clipper

[XP](../../../styles/screenshots/clipper.jpg) · [Vista](../../../styles/screenshots/clipper-vista.jpg) · [Six beats](../../../styles/storyboards/clipper.jpg) · [Layout kit](kit/clipper.py)

Clipper uses a moving demo, a short headline and a live camera. The [Riley Brown reference](https://www.instagram.com/reels/Dhj1hPoBU8x/) informed that separation only. Keep the art, language, examples and motion original. Avoid Mac styling, traffic lights and copied layouts. Crop unrelated OS controls out of real recordings while preserving the app and its actions. The sample drawings stand in for real footage.

## Pick one desktop per reel

Randomly vary XP and Vista across reels. Shuffle pairs once per batch, save each reel’s assignment in `project.md` and reuse it across shots, reviews and exports. Give an added reel its own assignment without reshuffling earlier ones. Keep the same type, camera position, caption treatment and demo geometry across the series.

- **XP** uses blue beveled controls, a bright sky and layered rolling hills.
- **Vista** uses a glassy blue frame and curved bands of green and aqua light.

Use [Screen Edit](../screen-edit/SKILL.md) for source selection. Follow the [reel rules](../../../docs/rules/reels.md) and [Final Cut handoff](../../../docs/rules/final-cut.md).

## Turn a technical walkthrough into standalone reels

Use these steps whenever Harnoor asks for shorts from a technical long-form video. Keep the original long edit intact. Use the requested look for the visuals, or the XP or Vista Clipper split below if no look was specified.

**Length: 30 seconds to 2:59, covering one whole topic.** Let the topic set the length inside that range. A viewer should get the problem, the steps, the result and any limit that matters without needing another reel.

- **Under 30 seconds:** restore the missing setup, step, result or limit from the recording. If the recording has no more on that topic, join it with a closely related one or pick another. Reach the minimum with real content, never slowed footage, repeats or held frames.
- **Over 2:59:** cut false starts, repeated takes and dead air first. If it still runs long, split it into two topics that each stand alone.

1. **Find the benefit in the audio.** Read the whole transcript and watch the matching screen. For each candidate, complete “After watching this, I can …” with a specific task. Find the recorded sentence that explains the problem, the payoff or a useful question. Listen to the first few seconds with the screen hidden. A viewer should hear why the example matters.
2. **Give each reel a fresh start.** Skip chapter numbering like “Number three,” “next up” and references to an earlier tip. If the clearest benefit comes later, open with that complete spoken thought and its natural lead-in, then cut to the demonstration. Keep the original camera and voice together. Use the line once. If the recording lacks a clear opening, flag a pickup or choose another example. A written headline alone cannot supply the spoken hook.
3. **Vary the openings.** Occasionally use the recorded “making headlines” lead-in when it explains why a tool matters right now. Follow it immediately with what the viewer can do. Avoid repeating the same news intro across a batch. Keep any time-sensitive claim accurate.
4. **Prove one thing, completely.** Name the tool and show the actual input, action and visible result. For example, show the request for a second review, the issue it catches and the corrected output. Keep the spoken explanation and any limits that affect the result. If the source only shows a prompt, choose a different take or clearly label a worked example. Never imply that an imagined result came from the app.
5. **Check each export on its own.** Confirm it runs 30 seconds to 2:59 and finishes its topic. Shuffle the order. Can someone starting with any reel hear the benefit, reproduce the step and recognize success without the long video? Check the sound alone, then watch muted for visible cause and effect. Remove leftover chapter references and repeated hooks. Keep distinct examples, even when they use the same app.

For a new session, record each reel’s spoken opener, camera and screen time ranges, length, result, output path and review status in the video’s `project.md`. Keep approved cuts distinct from drafts. Resume from those notes before selecting more clips.

## Build one complete example

1. Pick one useful question that makes sense outside the long video. Preserve the spoken lead-in, camera movement and voice. Start with the presenter and a meaningful first demo frame together. Put the benefit or question on the white card immediately. Keep running captions faithful to the spoken words.
2. Frame the control and result tightly. Keep the window steady as a real action happens inside it. For an imagined example, label the window “Example” or “Simulated demo” throughout.
3. Show the decision, then the change. For an audio edit, select the silent region, close the gap, then play the join so the viewer can check both words. Update the headline on new ideas. Caption each phrase independently.
4. Hold the outcome long enough to inspect. The viewer should understand the payoff without a second reel or a link. When reviewing a batch, compare every hook and closing frame with a second reviewer at phone size.

## Frame map

Use 1080 × 1920 at 30 fps, Rec. 709. Coordinates are measured from the top left.

| Element | x, y | Size | Treatment |
| --- | --- | --- | --- |
| Stage | 0, 0 | 1080 × 1172 | XP or Vista desktop, right-side Windows controls and a source label |
| Demo | 40, 219 | 1000 × 520 | Live screen or an animated example, no baked-in talking head |
| Badges | centered at 518, 794 | 104 × 104 each | One to three relevant icons at 126 px spacing |
| Headline | 0, 848 | 1080 × 208 | Black Inter 805 on warm white, up to 77 px on one line or 68 px on two |
| Captions | 0, 1060 | 1080 × 104 | White Inter 805 up to 66 px with a 3 px dark stroke |
| Camera | 0, 1172 | 1080 × 748 | Full width, natural color, room above hair and below chin |

Use a short label for the window. Keep app controls visible. Place the most important details away from the right rail. Check the presenter’s highest head position before choosing a crop. Preserve hands when the gesture explains a step.

## Render and hand off

The kit needs Python, Pillow, NumPy and the repository’s variable Inter font. From the kit folder, pass Pillow images of the sizes above. Cache the stage and text layers by cue, then supply the matching demo and camera frames for every tick.

```python
from clipper import choose_themes, stage, title, caption, compose

themes = choose_themes(["audio", "review"], seed="tutorial-01")
base = stage("Audio editor · Example", [app_icon], theme=themes["audio"])
heading = title("Trim a long pause")
words = caption("I can trim this gap.")
frame = compose(base, demo_frame, heading, words, camera_frame)
```

Run `python3 .claude/skills/clipper-style/kit/preview.py` from the repository root to regenerate the XP and Vista previews and the six-frame storyboard. The demo and presenter are drawn locally with no external downloads.

For Final Cut, put the original camera on the spine. Keep the stage, moving demo, headline and captions on separate connected lanes. Separate badges when they animate. Save the opening title as an alpha movie on its own lane. Give dialogue and effects separate controls. Provide an SRT alongside the vertical MP4.

Check the opening, every source change, and the closing frame at phone size. Confirm the caption reflects the current words, the action is visible, audio stays in sync and no overlay crosses the face. Verify the XML and the MP4 use identical timing and crop.
