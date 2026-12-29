# Holy Sht Sparkle + App Icon thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 29, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `holy-sht-sparkle-icon` |
| Label | Holy Sht Sparkle + App Icon |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Holy Sht Sparkle + App Icon reference](reference.jpg)

`reference.jpg` is Jeff Su's YouTube thumbnail for ["The NEW Google Gemini is Insane (Master it in 15 Minutes)"](https://www.youtube.com/watch?v=4U6uNznuO98), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the app icon, the sparkle, and the line are not Harnoor's to reuse. The feed still had a 15:17 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video is a shocked first look at a new tool: a white shout headline with a product sparkle standing in for one letter, a big 3D app icon, a curved arrow, and a smiling creator on the right. Skip it for a calm masterclass, a ranking, or a video with no single tool icon.

Triggers: `holy-sht-sparkle-icon`, Holy Sht Sparkle + App Icon, holy shit thumbnail, sparkle letter, Gemini icon arrow.

This is a different layout from `held-icon-purple-pill`: that one holds the icon beside a purple pill. This one puts the icon lower-left, a sparkle in the headline, and a curved arrow pointing at the icon.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Saturated blue field, about `#1E4ED8` to `#163A9A`, darker toward the edges. |
| Face | Smiling creator on the right, about the right 40% of the frame, chest-up. Eyes clear of the headline. |
| Headline | Bold white uppercase sans across the top-left, about 110–140 px. The reference reads "HOLY SH✦T", with a four-point Gemini sparkle replacing the I. |
| Icon | One large rounded-square 3D app icon lower-left, about 320–380 px. The reference uses a white tile with a peeling dark corner and a rainbow mark. |
| Arrow | One thick white curved arrow from the creator toward the icon. |
| Colour | White headline, blue field, rainbow sparkle and icon, white arrow. No second headline. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display headline.

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#FFFFFF`, Display 110–140 px, uppercase |
| Sparkle | The product mark from his video, standing in for one letter |
| Arrow | Thick white curve pointing at the icon |
| Field | Saturated blue, about `#1E4ED8` |
| Accent | The sparkle and icon colours on the blue field. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Smile - Black Puffer - Indoor.png` or `Talking - Indoors - Hand Gesture and Glasses.png`. Don't mirror. Never paste a face from `reference.jpg`. Place him on the right, smiling. The headline stays on the left, never across his eyes or mouth.
- **Icon:** the real tool from his video. Don't reuse the Gemini icon unless the video is about Gemini.
- **Sparkle:** the product mark from his video, only if a letter swap still reads at 160 px. Otherwise keep the word whole.
- **Line:** a new 2–3 word shout from his video. Don't reuse "HOLY SH*T".
- **Check:** the line, the icon, the arrow, and his smile should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a saturated blue field.
4. Set a bold white uppercase headline on the left, with a product sparkle only if it still reads.
5. Place the 3D app icon lower-left and point one white curved arrow at it.
6. Place Harnoor on the right, smiling.
7. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
