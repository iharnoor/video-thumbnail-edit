# Peeling App Icon Reveal + Giant Word Behind thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `peeling-app-icon-reveal` |
| Label | Peeling App Icon Reveal + Giant Word Behind |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Peeling App Icon Reveal + Giant Word Behind reference](reference.jpg)

`reference.jpg` is Enrico Tartarotti's YouTube thumbnail for ["Behind The Scenes Of Linear's INSANE Design (w. Linear Team)"](https://www.youtube.com/watch?v=icRjQePEa_A), cropped from a feed still to the artwork and scaled to 1280×720. It is a layout reference only: the Linear icon, the hand, the marker notes and the line are not Harnoor's to reuse. The feed still had a 32:56 duration badge; it was painted out of this reference. Generated thumbnails must never include that badge or any other player chrome.

The reference still is a faceless tactile icon-reveal, with no face. When generating a thumbnail for Harnoor's channel under his face rule, composite Harnoor's face on the side or peeking in beside the peeling icon unless he explicitly asks for a faceless variant.

## When it fits

Use when the video is a behind-the-scenes, a design teardown, or a product reveal, and one tactile object can carry the hook: an app icon, a device, a badge, a physical prototype. Skip it for a ranking, a chart, a calm studio statement, or a video with no object to peel or open.

Triggers: `peeling-app-icon-reveal`, Peeling App Icon Reveal + Giant Word Behind, peeling icon, giant word behind, "behind" Linear layout.

This is a different layout from viral format **Mystery Object** (`mystery-object`): Mystery Object puts a face beside a small held object and two stacked words. This one is a giant lowercase word behind a large peeling app-icon tile, with marker notes around the craft.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Bright white / light-grey studio, about `#C3C6D5` at the cooler edges and `#DDDDE7` toward the centre, with a subtle pixel / dot-grid. Soft vignette. No room furniture. |
| Headline | Giant bold bright-red lowercase sans spanning nearly edge to edge across the upper half, about 140–150 px, sitting *behind* the icon tile. The reference reads "behind", about x 116–1155, y 33–279. |
| Face | The reference has none. For Harnoor's channel, place his face on the left or right, or peeking in beside the icon, eyes and mouth clear of the giant word. Skip the face only if he asks for a faceless variant. |
| Icon | Large matte-black rounded-square 3D app-icon tile, centred, about x 441–842, y 251–643. Soft drop shadow. The reference uses Linear's embossed silver mark; use the real product from his video. |
| Peel | A real human hand reaches up from the bottom edge and peels back the bottom-right corner of the tile, revealing a warm orange-red underglow, about `#EB4C25`. |
| Annotations | Hand-drawn red marker notes around the icon: a measurement I-bar on the top-left corner, a circle around the bottom-left corner, and a curved arrow pointing at the peeled corner. Keep them quieter than the giant word. |
| Colour | Bright red word, black tile, silver mark, orange-red peel glow, red marker, light grid field. One accent family. No second headline, no pill, no logo lockup. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display word. Shared accent rules still apply: one accent, light field `#FFFFFF` family, white type unused here.

| Token | Value |
| --- | --- |
| Headline | Poppins Black or ExtraBold, bright red about `#E53343`, lowercase, Display 140–150 px |
| Field | Light grey / white pixel-grid, about `#C3C6D5` / `#DDDDE7` |
| Icon tile | Matte black rounded square, about `#1A1A1A`, with a silver or white product mark |
| Peel glow | Warm orange-red about `#EB4C25` |
| Marker | Same red family as the headline, hand-drawn, Labels-scale notes only if any type is added |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Puzzled - Beige Shirt - Studio.png`, `Surprised - Beige Shirt - Studio.png`, or `Talking - Indoors - Hand Gesture and Glasses.png`. Don't mirror. Never paste a face from `reference.jpg`. Place him on the side or peeking in beside the peeling icon unless he explicitly asks for a faceless variant. The giant word stays behind the icon and never crosses his eyes or mouth.
- **Icon:** the real app, device or object his video is about. Don't reuse Linear's mark unless the video is actually about Linear.
- **Hand and peel:** a real hand, his if a photo allows it, peeling one corner to show a warm underglow. Keep the three marker notes, or drop one if the 160 px read gets busy.
- **Line:** a new one-word lowercase headline from his video. Don't reuse "behind".
- **Check:** the word, the icon, the peel, and his face (when present) should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`, unless he asked for a faceless variant.
3. Set a bright light-grey pixel-grid studio field.
4. Set one giant bold lowercase bright-red word across the upper half, behind the icon.
5. Place a large matte-black rounded-square 3D icon tile in the centre, with the real product mark.
6. Peel the bottom-right corner with a real hand and a warm orange-red underglow.
7. Add the red marker I-bar, circle and curved arrow around the craft.
8. Place Harnoor's face on the side or peeking in, clear of the word, unless he asked for a faceless variant.
9. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
10. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
