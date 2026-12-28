# Dark Icon Pile + Tilted Stamp thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `dark-icon-pile-stamp` |
| Label | Dark Icon Pile + Tilted Stamp |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Dark Icon Pile + Tilted Stamp reference](reference.jpg)

`reference.jpg` is Lama Dev's YouTube thumbnail for ["nobody wants your AI app..."](https://www.youtube.com/watch?v=nPSvUczm8M0), cropped from a feed still to the artwork and scaled to 1280×720. It is a layout reference only: the icons and the line are not Harnoor's to reuse. The feed still had a 10:27 duration badge and a thin right-edge scrollbar; both were painted out of this reference. Generated thumbnails must never include those marks or any other player chrome.

The reference still is an object-only icon pile, with no face. When generating a thumbnail for Harnoor's channel under his face rule, composite Harnoor's face or bust beside or peeking over the pile unless he explicitly asks for a faceless variant.

## When it fits

Use when the video is about app-store clutter, AI slop, vibe-coded junk, or a pile of lookalike products. The mound of icons is the picture. Skip it for a calm explainer, a ranking, or a video with no product pile to show.

Triggers: `dark-icon-pile-stamp`, Dark Icon Pile + Tilted Stamp, app junkyard, icon pile, slop stamp, "nobody wants your AI app" layout.

This is a different layout from viral format **Overwhelm** (`overwhelm`): Overwhelm puts a face in front of overlapping windows. This one is a dark icon mound with a tilted stamp word.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Deep dark purple-black, about `#04051A` at the edges and `#150811` toward the centre, edge to edge. Soft vignette, no room. |
| Headline | Big bold lowercase white sans across the upper third, about 110–140 px. The reference reads "app junkyard", about x 78–1196, y 110–279. |
| Face | The reference has none. For Harnoor's channel, place his face or bust beside the pile or peeking over it, eyes clear of the headline and the stamp. Skip the face only if he asks for a faceless variant. |
| Pile | A dense mound of colourful tilted glossy 3D app icons across the bottom half, cropped by the frame. One hero icon sits on top of the pile, about the centre. Soft shadow, slight rotation, no labels. |
| Stamp | One large tilted muted-gold / yellow bold word tucked behind the right side of the pile. The reference reads "slop", about `#97833C`, roughly x 820–1243, y 360–679. It stays quieter than the white headline. |
| Colour | White headline, gold stamp, colourful icons, dark field. No second headline, no pill, no logo lockup. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#FFFFFF`, lowercase, 110–140 px |
| Stamp | Poppins Black, muted gold about `#97833C`, tilted, large |
| Field | Dark purple-black about `#04051A` / `#150811` |
| Icons | Glossy 3D app marks, colourful, tilted, with a soft shadow |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Skeptical - Beige Shirt - Studio.png` or `Concerned - Leather Jacket 01.png`. Don't mirror. Never paste a face from `reference.jpg`. Place him beside the pile or peeking over it unless he explicitly asks for a faceless variant.
- **Icons:** draw or composite the apps his video is about. Don't reuse Lama Dev's pile or the purple sparkle hero unless those are his examples.
- **Line:** a new 2–3 word lowercase headline from his video, plus one short stamp word. Don't reuse "app junkyard" or "slop".
- **Check:** the headline, the pile, the stamp, and his face (when present) should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`, unless he asked for a faceless variant.
3. Set a deep dark purple-black field and a big lowercase white headline across the upper third.
4. Build a dense mound of colourful tilted glossy icons across the bottom half, with one hero icon on top.
5. Tuck one large tilted muted-gold stamp word behind the right side of the pile.
6. Place Harnoor's face or bust beside or peeking over the pile, clear of the headline and the stamp.
7. Leave the bottom-right 200×80 clear. Never add a duration badge, scrollbar, or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
