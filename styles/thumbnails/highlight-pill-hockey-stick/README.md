# Highlight Pill + Hockey-Stick Graph thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `highlight-pill-hockey-stick` |
| Label | Highlight Pill + Hockey-Stick Graph |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Highlight Pill + Hockey-Stick Graph reference](reference.jpg)

`reference.jpg` is Maddy Zhang's YouTube thumbnail for ["What I'd Learn Instead of Coding in 2027"](https://www.youtube.com/watch?v=q3U-KYNzCGM), cropped from a feed still to the artwork and scaled to 1280×720. It is a layout reference only: the face, the line, the icons and the curve are not Harnoor's to reuse. The 10:02 badge comes from YouTube.

Harnoor's approved [Rising Curve](../rising-curve/README.md) pair is the layout to ship when he wants that white-background tutorial thumbnail. Use this folder when he names Highlight Pill + Hockey-Stick Graph, or when an agent matches this slug to the Maddy Zhang reference. Do not mix the two recipes on one file.

## When it fits

Use when the video promises a turn: a skill, a tool, or a habit that compounds after a flat start. The curve is an illustration of that turn. Skip it for news, a ranking, or a video with no before-and-after.

Triggers: `highlight-pill-hockey-stick`, Highlight Pill + Hockey-Stick Graph, red highlight pill, hockey-stick curve, "Become Irreplaceable" layout.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Clean white, about `#FFFFFF`, edge to edge. |
| Face | Cutout on the left third, about x 0–480. Head and shoulders. Looking into the lens, calm. |
| Headline | Upper right. First line bold black, about 64–80 px. Second line white on a solid red highlight box. The reference reads "Become" over "Irreplaceable". Red box about x 420–1121, y 181–279. |
| Curve | Two lines that cross below the headline. A nearly straight black line rises gently and carries the icons. A separate exponential curve starts below it in red, crosses it at a black dot (about x 1030, y 567), then shoots up in green. A curved black arrow points down at the dot, from about x 968, y 320. |
| Icons | Two to four small tool or topic icons along the black line, from the video. The reference shows three. |
| Colour | Black type, one red highlight, black gentle line, red-to-green exponential curve. No second headline. |
| Empty space | Keep the bottom-right 200×80 clear for the duration badge. |

## Typography and colour

| Token | Value |
| --- | --- |
| Lead-in | Poppins ExtraBold or Black, `#111111`, 64–80 px |
| Payoff | Poppins ExtraBold, `#FFFFFF`, on a solid red box about `#E10600` |
| Curve | Red before the crossing dot, green after it. The gentle line it crosses is black |
| Field | `#FFFFFF` |
| Arrow | `#111111` |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with a cutout such as `Smile - Leather Jacket 04 - Cutout.png` or `Skeptical - Leather Jacket 02 - Cutout.png`. Place him on the left, facing the words. Don't mirror the logos. Never paste the sample creator's face from `reference.jpg`.
- **Line:** a new two-line promise from his video. Put the payoff word in the red box. Don't reuse "Become Irreplaceable".
- **Icons:** tools or topics he actually names. Don't reuse the sample icons.
- **Curve:** an illustration, not a measured chart. Don't imply real growth numbers unless the video shows them.
- **Check:** the red box, his face, and the inflection should all read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`. If Harnoor asked for Rising Curve, load that approved pair instead.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Place his cutout on the left third of a white field.
4. Set the two-line headline on the upper right, with the key word in a solid red highlight box.
5. Draw the gentle black line with two to four icons from his video, the red-to-green hockey-stick curve crossing it at a dot, and the curved arrow to that dot.
6. Leave the bottom-right 200×80 clear.
7. Export `thumbnail.jpg` at 1280×720. No YouTube badge, progress bar, or player chrome.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
