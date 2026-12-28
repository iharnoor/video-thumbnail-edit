# Whiteboard Doodle Split thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `whiteboard-doodle-split` |
| Label | Whiteboard Doodle Split |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Whiteboard Doodle Split reference](reference.jpg)

`reference.jpg` is Alex Hormozi's YouTube thumbnail for ["How To Make More Money Than You Deserve (My 2027 Framework)"](https://www.youtube.com/watch?v=pwZJcLZc3_Y), cropped from a feed still to the artwork and scaled to 1280×720. It is a layout reference only: the face, the line and the doodles are not Harnoor's to reuse. The 17:37 badge comes from YouTube.

This is the same layout family as viral format **Whiteboard** (`styles/thumbnails/viral-formats/03-whiteboard.jpg`). Load this folder when an agent matches the slug `whiteboard-doodle-split`. When the video only needs the Gaudet "Whiteboard" recipe, that format still applies. Do not treat them as two different layouts.

## When it fits

Use when the video sorts ideas into a map: business types, tools, habits, or a framework with several named parts. The doodles show the categories. Skip it for a single claim, a news sentence, or a chart.

Triggers: `whiteboard-doodle-split`, Whiteboard Doodle Split, doodle whiteboard, split headline doodles, "IDIOT PROOF" layout.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Clean white canvas, about `#F4F4F4`, edge to edge. A pale desk line can sit along the bottom. |
| Face | Centred, chest-up, about 45% of the width. Hair near the top. Hands and a small gesture stay in frame. Looking into the lens. |
| Headline | Two words, bold black uppercase sans, about 120–150 px, in the top band. One word on each side of the head. Left word around x 64–430. Right word around x 850–1246. Cap height sits in y 21–179. Words never cross the eyes or the mouth. |
| Doodles | Hand-drawn black-ink icons with tiny one-word labels, filling both sides behind the subject. About 8–12 icons. Labels 20–24 px. They stay quieter than the two big words. |
| Colour | Black ink on white. One accent at most, such as the red marker in the hand. No second headline, no pill, no logo lockup. |
| Empty space | Keep the bottom-right 200×80 clear for the duration badge. |

## Typography and colour

| Token | Value |
| --- | --- |
| Display | Poppins Black or ExtraBold, `#111111`, uppercase, 120–150 px |
| Labels | Poppins or a plain handwritten face, `#111111`, 20–24 px |
| Field | `#FFFFFF` / `#F4F4F4` |
| Accent | One red mark at most, about `#E23B2F` |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Talking - Blazer - Both Hands Raised.png` or `Talking - Indoors - Hand Gesture and Glasses.png`. Don't mirror the photo. Never paste the sample creator's face from `reference.jpg`.
- **Doodles:** draw the categories from his own video. Don't reuse gym, restaurant, construction, medspa, or the other Hormozi icons.
- **Line:** two new words from his video that the video backs up. Don't reuse "IDIOT PROOF".
- **Check:** both words, his expression, and at least a few doodle labels should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Place him centred, chest-up, in front of the doodles.
4. Split a two-word uppercase headline across the head, clear of the eyes and mouth.
5. Fill both sides with black-ink doodles and one-word labels from his video.
6. Keep one accent at most. Leave the bottom-right 200×80 clear.
7. Export `thumbnail.jpg` at 1280×720. No YouTube badge, progress bar, or player chrome.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
