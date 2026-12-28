# Minimal Studio Statement thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `minimal-studio-statement` |
| Label | Minimal Studio Statement |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Minimal Studio Statement reference](reference.jpg)

`reference.jpg` is the Big Think Clips YouTube thumbnail for ["Your phone addiction is keeping you from achieving flow state | Arthur Brooks"](https://www.youtube.com/watch?v=KHd-luu3M8s), cropped from a feed still to the artwork and scaled to 1280×720. It is a layout reference only: the face, the line and the brand mark are not Harnoor's to reuse. The 33:25 badge comes from YouTube.

## When it fits

Use when one blunt sentence is the whole hook, and the speaker's face carries the rest. Talks, opinions, and "you are doing this" videos. Skip it when the video needs a chart, a product, or a multi-step framework on the thumbnail.

Triggers: `minimal-studio-statement`, Minimal Studio Statement, off-white studio statement, condensed uppercase left stack, "YOU'RE AN ADDICT" layout.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Ultra-clean warm off-white studio, about `#E8E4DC`, edge to edge. No props. |
| Face | Right two-thirds. Head and shoulders, about x 620–1280. Eyes about 40% down. Hands and a gesture in the lower right. Looking into the lens, serious. |
| Line | Tight bold condensed uppercase black, two lines, in the left negative space. About 72–96 px. The reference reads "YOU'RE AN" over "ADDICT", around x 187–560, y 208–417. Words never cross the face. |
| Brand mark | A small quiet mark in the bottom-left corner. On Harnoor's thumbnail, use his own mark or leave the corner empty. Do not paste the Big Think "BT" mark. |
| Colour | Black type on warm off-white. No accent pill, no arrow, no second headline. |
| Empty space | Keep the bottom-right 200×80 clear for the duration badge. |

## Typography and colour

| Token | Value |
| --- | --- |
| Display | A condensed bold sans, or Poppins Black tracked tight, `#111111`, uppercase, 72–96 px |
| Field | Warm off-white about `#E8E4DC` |
| Ink | `#111111` |
| Accent | None |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Serious - Balcony - Looking at Camera.jpg`, `Skeptical - Beige Shirt - Studio.png`, or `Neutral - Leather Jacket 04.png`. Place him on the right. Don't mirror unless the gaze would otherwise point out of frame; prefer a photo that already looks toward the line. Never paste the sample creator's face from `reference.jpg`.
- **Backdrop:** a clean warm studio or a graded still. Keep it empty.
- **Line:** a new two-line statement from his own video that the video backs up. Don't reuse "YOU'RE AN ADDICT".
- **Mark:** his own small mark, or none. Never the sample channel logo.
- **Check:** both lines and his expression should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Fill the frame with a warm off-white studio.
4. Place him on the right two-thirds, eyes and mouth clear.
5. Set a tight two-line uppercase statement in the left negative space.
6. Add a small corner mark only if it is his. Leave the bottom-right 200×80 clear.
7. Export `thumbnail.jpg` at 1280×720. No YouTube badge, progress bar, or player chrome.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
