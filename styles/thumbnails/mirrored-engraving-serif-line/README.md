# Mirrored Engravings + Lowercase Serif Line thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `mirrored-engraving-serif-line` |
| Label | Mirrored Engravings + Lowercase Serif Line |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Mirrored Engravings + Lowercase Serif Line reference](reference.jpg)

`reference.jpg` is Olga Loiek's YouTube thumbnail for ["I DREAM BIG BUT DO NOTHING. the neuroscience behind why & how to fix"](https://www.youtube.com/watch?v=tnVI3AFWPJw), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the icons and the line are not Harnoor's to reuse. The feed still had a 9:45 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video calmly explains why something happens in the mind, habits or the body, and what to do about it. One engraved object has to stand for the topic. Skip it for news, a warning, or a tool tutorial.

Triggers: `mirrored-engraving-serif-line`, Mirrored Engravings + Lowercase Serif Line, two brains thumbnail, mirrored engraving, this is how you finally start thumbnail.

This is a different layout from `split-serif`: that one splits the serif words around a studio portrait. This one keeps the whole line on top and puts a mirrored engraving on each side.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | A real, lived-in room, softly blurred, in cool grey-blue. No panel or gradient behind the type. |
| Face | Centred, about x 510–800. The hair starts at about y 97, just under the headline. A warm smile, head slightly tilted, eyes on the camera. |
| Headline | One lowercase line, x 66–1262, y 38–125 including descenders. "this is how you finally start." on the reference. |
| Engravings | One black-and-white engraving of a brain, about 435×355 px. Left copy at x 68–503, y 182–536. Right copy is the same image flipped, x 772–1207, same height. |
| Overlap | The engravings sit beside the face and may touch the hair or shoulders. They never cover the eyes or mouth. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. YouTube's duration badge lands there. |

## Typography and colour

Type sizes sit in the skill's shared bands unless this table says otherwise: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px.

| Token | Value |
| --- | --- |
| Headline | A soft, rounded serif such as Fraunces SemiBold, or Playfair Display from `fonts/`, lowercase, white, with a faint soft shadow |
| Size | About 90–100 px font size, set to fill the width. This may fall just under the shared Display band on purpose. |
| Engraving | Black ink on cream, no colour, no outline |
| Field | The blurred real room. This row replaces the shared Field colour. |
| Accent | None. The engraving carries the contrast. This row replaces the shared Accent colour. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/), in the centre. Start with `Smile - Leather Jacket 04 - Cutout.png`, cropped so the pointing hand is out of frame. Never generate or change his expression. Don't mirror. Never paste a face from `reference.jpg`.
- **Room:** his own room or set, blurred. Never the room from the reference.
- **Engraving:** one object that stands for his topic, from a public-domain or licensed source. Flip the engraving, never his photo.
- **Line:** a new lowercase line of 4–6 words from his video. Don't reuse "this is how you finally start." Check any science claim before it goes on the image.
- **Check:** the line, both engravings and his face should read at 160 px wide. Shorten the line if it does not.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set his own room as the background, softly blurred.
4. Place Harnoor in the centre, with his hair just under the headline.
5. Set one lowercase white serif line across the top.
6. Place one engraving on the left, and its flipped copy on the right at the same height, both clear of his eyes and mouth.
7. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
