# Held Icon + Purple Pill thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 29, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `held-icon-purple-pill` |
| Label | Held Icon + Purple Pill |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Held Icon + Purple Pill reference](reference.jpg)

`reference.jpg` is Damini Tripathi's YouTube thumbnail for ["100% FREE AI Video Editing Masterclass (No Subscriptions!) 🔥"](https://www.youtube.com/watch?v=6U1BE2dh3AU), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the app icon, and the line are not Harnoor's to reuse. The feed still had a 12:00 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video is a free-tool masterclass or a short how-to: a smiling creator on the left holding a 3D app icon, a black headline, a purple pill on the punch line, and a time subline. Skip it for a dark studio statement, a ranking, or a video with no held object.

Triggers: `held-icon-purple-pill`, Held Icon + Purple Pill, AI editing for free, purple pill thumbnail, held app icon.

This is a different layout from viral format **Mystery Object** (`mystery-object`): Mystery Object stacks two words beside a small held object. This one is a held 3D icon plus a three-part headline with a purple pill and a time subline.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Light lavender field, about `#E8DFF5`, with a soft paper texture. |
| Face | Smiling creator on the left, about the left 48% of the frame, chest-up, holding a 3D app icon toward camera. Eyes clear of the headline. |
| Icon | One large rounded-square 3D app icon in the hands, lower-centre left. The reference uses a white tile with a rainbow mark. |
| Headline | Bold black uppercase sans, top-right, Display 96–120 px. The reference reads "AI EDITING". |
| Pill | Purple-to-violet rounded pill under the headline, white uppercase "FOR FREE", Secondary 48–64 px. The reference pill runs about `#7B2CBF` to `#5A189A`. |
| Subline | Bold black uppercase under the pill, Labels 28–36 px. The reference reads "IN JUST 12 MINUTES". |
| Arrow | One small black curved arrow from the subline toward the held icon. |
| Colour | Black type, purple pill, lavender field, one colourful icon. No second headline. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display headline, a Secondary pill, and a Labels subline.

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#111111`, Display 96–120 px, uppercase |
| Pill | White Poppins ExtraBold on a purple pill, about `#6D28D9`, Secondary 48–64 px |
| Subline | Poppins ExtraBold, `#111111`, Labels 28–36 px |
| Field | Light lavender, about `#E8DFF5` |
| Accent | One purple pill. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Smile - Black Puffer - Indoor.png` or `Smile - San Francisco - Coffee in Hand.jpg`. Don't mirror. Never paste a face from `reference.jpg`. Place him on the left, holding the icon. The headline stays on the right, never across his eyes or mouth.
- **Icon:** the real tool from his video. Don't reuse the sample rainbow mark unless that is his tool.
- **Line:** a new 2–4 word headline, a short pill phrase, and a time or result subline from his video. Don't reuse "AI EDITING FOR FREE" or "IN JUST 12 MINUTES".
- **Check:** the headline, the pill, the icon, and his smile should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a light lavender field.
4. Place Harnoor on the left, smiling, holding the 3D icon.
5. Set the black headline, the purple pill, and the subline on the right.
6. Point one small curved arrow from the subline toward the icon.
7. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
