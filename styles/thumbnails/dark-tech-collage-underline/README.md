# Dark Tech Collage + Top Underlined Headline thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `dark-tech-collage-underline` |
| Label | Dark Tech Collage + Top Underlined Headline |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Dark Tech Collage + Top Underlined Headline reference](reference.jpg)

`reference.jpg` is Maddy Zhang's YouTube thumbnail for ["Learn Systems Programming Like a GENIUS and Not Waste Time"](https://www.youtube.com/watch?v=KZkpQTKW9zk), saved at 1280×720 from the same artwork as the feed still. It is a layout reference only: the face, the artifacts, and the line are not Harnoor's to reuse. The feed still had an 11:27 duration badge; the saved reference has none. Generated thumbnails must never include that mark or any other player chrome.

## When it fits

Use when the video teaches a technical stack and the picture is a centred creator flanked by the real tools, books, and boards. Skip it for a single-logo news take or a chart video.

Triggers: `dark-tech-collage-underline`, Dark Tech Collage + Top Underlined Headline, systems programming thumbnail, tech collage, "Don't Waste Time" layout.

This is a different layout from viral format **Overwhelm** (`overwhelm`): Overwhelm piles overlapping windows. This one keeps a black field and a symmetric artifact collage around a centred face.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Pure black, edge to edge. |
| Headline | Full-width bold white sans across the top, about 96–120 px. A hand-drawn red underline sits under the final word. The reference reads "Don't Waste Time". |
| Face | Centred, smiling, chest-up. Eyes and mouth clear of the headline. |
| Collage | Left: a language mark, a mascot, a terminal window, and a board. Right: a language mark, a mascot, a textbook, and a small cloud badge. The reference uses Rust, Linux, a terminal, a Raspberry Pi, C++, Ferris, a systems book, and AWS. |
| Colour | White headline, red underline, colourful artifacts, black field. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#FFFFFF`, title case, display band 96–120 px |
| Underline | Hand-drawn red stroke under the last word, about `#FF0000` |
| Field | `#000000` |
| Artifacts | Real tools, boards, and covers from the video |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Smile - Black Puffer - Indoor.png` or `Smile - Vatican - Navy Tee.jpg`. Don't mirror. Never paste a face from `reference.jpg`.
- **Collage:** the languages, boards, and books his video actually covers. Don't reuse Maddy Zhang's Rust, Pi, or textbook set unless those are his examples.
- **Line:** a new short line from his video, with the red underline on the last word. Don't reuse "Don't Waste Time".
- **Check:** the headline, his face, and the collage should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a pure black field.
4. Set a full-width bold white headline across the top, with a red underline under the final word.
5. Place Harnoor centred and smiling, clear of the headline.
6. Flank him with a symmetric collage of the real artifacts from his video.
7. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
