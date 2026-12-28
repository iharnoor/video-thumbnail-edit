# Pointing Subject + Stacked White/Red Text Boxes thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `pointing-stacked-boxes` |
| Label | Pointing Subject + Stacked White/Red Text Boxes |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Pointing Subject + Stacked White/Red Text Boxes reference](reference.jpg)

`reference.jpg` is Sajjaad Khader's YouTube thumbnail for ["TOP 12 Highest Paying Jobs for the next 5 years (and jobs that have NO future)"](https://www.youtube.com/watch?v=Pvctslm6e_A), cropped from a feed still to the artwork and scaled to 1280×720. It is a layout reference only: the face, the pointing gesture, and the line are not Harnoor's to reuse. The feed still had a 19:34 duration badge; it was painted out of this reference. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video names a future-facing list, a ranking, or one hard number, and the hook is a close-up creator pointing at a two-tier stacked claim. Skip it for a calm explainer, a chart, a podcast trio, or a video with no number or short uppercase hook.

Triggers: `pointing-stacked-boxes`, Pointing Subject + Stacked White/Red Text Boxes, pointing stacked boxes, jobs of the future layout, white and red stacked boxes.

This is a different layout from **Minimal Studio Statement** (`minimal-studio-statement`): that one is a two-line statement in left negative space with no boxes. This one stacks a white headline box over a red stat box, and the subject points at them.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Dark warm blurred studio, about `#2E2823` at the top-right and `#3B332C` toward the lower right, edge to edge. Soft room blur, no props competing with the boxes. |
| Face | Close-up creator on the left half, chest-up, smiling or smirking into the lens. Head and shoulders fill the left ~50%. Eyes and mouth stay clear of the boxes. |
| Gesture | One hand in the lower centre, index finger pointing directly at the stacked boxes. The fingertip sits just left of the red box, about x 620–700. |
| Top box | Solid white rectangle, about x 640–1203, y 99–317. Bold black uppercase sans, two lines. The reference reads "JOBS OF THE" over "FUTURE". |
| Bottom box | Solid bright-red rectangle stacked directly under the white box, slightly inset, about x 674–1173, y 325–519. Bold white uppercase sans, two lines. The reference reads "$542,000/" over "YEAR". |
| Colour | White box, black headline, red box, white stat, dark field. No third box, no arrow, no pill, no logo lockup. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#111111`, uppercase, about 72–96 px, two lines inside the white box |
| Stat / hook | Poppins ExtraBold or Black, `#FFFFFF`, uppercase, about 64–88 px, two lines inside the red box |
| White box | `#FFFFFF` |
| Red box | Bright red about `#E73123` |
| Field | Dark warm studio about `#2E2823` / `#3B332C` |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Smirk - Leather Jacket 01.png`, `Smirk - Mint Tee and Black Jacket - Head Tilt.png`, or `Talking - Indoors - Hand Gesture and Glasses.png`. Don't mirror. Never paste the sample creator's face from `reference.jpg`. Keep the photo at its native aspect. If no pointing photo exists, place a smirk or talking cutout on the left and keep the gaze and gesture aimed at the boxes.
- **Boxes:** a new 2–4 word uppercase headline from his video in the white box, plus one checked number or short hook in the red box. Don't reuse "JOBS OF THE FUTURE" or "$542,000/YEAR". If the red box carries a money figure, check the figure first.
- **Check:** the two boxes, his expression, and the pointing hand should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a dark warm blurred studio field.
4. Place him close-up on the left half, smiling or smirking, pointing at the stacked boxes, eyes and mouth clear of the type.
5. Stack a solid white box with a bold black uppercase headline above a solid bright-red box with a bold white stat or hook.
6. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
7. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
