# Crash Chart + Slashed Big-Tech Logos + Red Highlight Word thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `crash-chart-slashed-logos` |
| Label | Crash Chart + Slashed Big-Tech Logos + Red Highlight Word |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Crash Chart + Slashed Big-Tech Logos + Red Highlight Word reference](reference.jpg)

`reference.jpg` is Maddy Zhang's YouTube thumbnail for ["Do This in 2027 and You'll Be Ahead of 99% Developers"](https://www.youtube.com/watch?v=wqtxWt8PT1g), cropped from the feed still to the artwork and scaled to 1280×720. It is a layout reference only: the face, the logos, and the line are not Harnoor's to reuse. The feed still had an 11:15 duration badge, rounded feed corners, and a neighbouring carousel sliver; those were removed. The live YouTube thumbnail for that video is a different image, so this reference follows the saved feed still. Generated thumbnails must never include player chrome.

## When it fits

Use when the video is a warning that a market, skill, or set of companies is dropping, and the ask is to lock in. The crash chart and the slashed logos are the picture. Skip it for a calm tutorial or a video with no decline to show.

Triggers: `crash-chart-slashed-logos`, Crash Chart + Slashed Big-Tech Logos + Red Highlight Word, crash chart thumbnail, slashed logos, "Lock the F**k in" layout.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Black field with a glowing red downward crash grid across the lower half. |
| Logos | A row of four huge marks across the top, cut by one diagonal red strike. The reference uses Microsoft, Google, Meta, and Amazon. |
| Face | Centred, stressed, one hand on the cheek. Eyes clear of the logo row and the headline. |
| Headline | Full-width bold white sans along the bottom. One punch word sits in a bright red highlight box. The reference reads "Lock the F**k in". |
| Colour | White type, red strike, red highlight, red chart, black field. |
| Empty space | Keep the bottom-right 200×80 from covering the last word. The saved reference has no duration badge there. |

## Typography and colour

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#FFFFFF`, about 96–120 px |
| Highlight | Solid red box, about `#FF0000`, white word inside |
| Strike | Thick diagonal red line across the logo row |
| Chart | Red glow grid, falling white or red trace |
| Field | `#000000` |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Concerned - Black Puffer - Hand on Forehead.jpg` or `Concerned - Office - Mint Polo and Hand on Forehead.png`. Don't mirror. Never paste a face from `reference.jpg`.
- **Logos:** the companies or tools his video is about, slashed only if the video is about them falling. Don't reuse Maddy Zhang's logo row unless those are his examples.
- **Line:** a new short line from his video, with one punch word in the red box. Don't reuse "Lock the F**k in".
- **Check:** the slashed logos, his face, and the highlight word should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a black field and a red downward crash chart.
4. Place four large logos across the top and one diagonal red strike through them.
5. Place Harnoor centred, stressed, hand to the cheek, clear of the logos and the headline.
6. Set a full-width white headline along the bottom, with one punch word in a red highlight box.
7. Leave the last word readable and never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
