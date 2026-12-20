---
name: telepathy-style
description: Use for Telepathy, Telepath UI or gesture-driven 9:16 product explainers with alternating split and full-screen visuals.
---

# Telepathy

Read the repo's AGENTS.md before editing. Use [the storyboard](../../../styles/storyboards/telepathy.jpg) for pacing and the [render kit](kit/README.md) for editable controls. Inspired by [DJ Seo’s interface demo](https://x.com/djseo/status/2134345773592760558).

## Layout and timing

Keep a 1080 × 1920 canvas at 30 fps. Switch on a change in the idea or action. Repeat the following pattern through the explanation.

1. **Half screen.** Show a live state in the top 960 pixels. Put the speaker below with shoulders visible and clear space above the hair. Open with the topic in the glass pill.
2. **Full screen.** Expand the demonstration when the action starts. Follow one cursor through the interaction. Use a real screen capture for product claims. Reserve the five colored meters for a sequence with distinct inputs.
3. **Half screen.** Bring the speaker back as the cursor selects the exact phrase being explained. Keep the selection and its short action label clear of the seam.
4. **Full screen.** Hold one sentence or the actual result for at least 1.5 seconds. Start the next cycle on a new question.

Use the kit's plates export above the camera for a timed sequence. Change half_screen ranges to match the script. The record is a preview of the camera slot. Keep the camera audio continuous and the controls, captions and sound separately editable.

## Type and color

Helvetica Neue Light for states and closing lines, Regular for text. Use a midnight-to-slate field, translucent white controls and a pale blue selection on white. Reserve saturated color for active inputs. For shorts, put one to three words of sentence-case captions in white on a dark translucent pill at the seam. Move to the lower safe area on full-screen beats. Supply an SRT.

## Sound

Use a connection tone, soft tap and release chime. Limit to six accents per minute outside the short musical demo. Keep changes in layout silent and dialogue clear.

## Premium polish

Settle pointer moves within ten frames. Give readable text at least 1.5 seconds. Check both sides of every layout change for clipped controls, face framing and caption collisions. Verify the transparent lower slot over camera footage before export.

## Captioned technical explainers

Use [the Rattle kit](kit/README.md#rattle-captioned-explainer) for code walkthroughs. Open on the speaker with a small topic pill. Show a code signature above the speaker, select the relevant type, expand to a full-screen diagram, then bring the face back. Keep paired conditions visible while their focus changes. End with a single action above the speaker.

At 1080 × 1920, set Helvetica Neue Medium at 69 px, shrinking long phrases to 888 px. Use a 124 px tall translucent midnight pill centered at y=920 on a split and y=1460 on a full shot. Keep technical phrases together. Move captions at the layout cut, even mid-phrase. Review the [example frames](../../../README.md#telepathy) for spacing.
