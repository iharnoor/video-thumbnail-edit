# Glowing Eye Closeup Confession thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 29, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `glowing-eye-closeup-confession` |
| Label | Glowing Eye Closeup Confession |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Glowing Eye Closeup Confession reference](reference.jpg)

`reference.jpg` is Nate Herk's YouTube thumbnail for ["The AI Business I'd Start in 2027 With $0"](https://www.youtube.com/watch?v=A7vPE_5yWxE), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the sparkle iris, and the line are not Harnoor's to reuse. The feed still had a 15:48 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video is a blunt confession or a tell-all: an extreme half-face closeup on the right, a glowing product sparkle in the iris, and a three-line white shout on the left. Skip it for a laptop demo, a ranking, or a calm explainer.

Triggers: `glowing-eye-closeup-confession`, Glowing Eye Closeup Confession, glowing eye thumbnail, sparkle iris, extreme eye closeup.

This is a different layout from `confession-underline-laptop`: that one is a three-line lowercase confession beside a laptop, an orange underline, and a looking-down creator. This one is an extreme eye closeup with a glowing sparkle iris and no laptop.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Near-black field, about `#00090A`, edge to edge. |
| Face | Extreme half-face closeup filling the right side, cut off at the top, right, and bottom of the frame. The visible eye sits about x 780–1120, y 250–500. Cool blue rim light, about `#2473B5`, runs down the left of the face. |
| Iris | The iris is replaced by a glowing orange sparkle, about `#E86A28`, with a white many-point burst at the centre. The reference uses a Claude-style sparkle. |
| Headline | Bold white sans on the left, three lines, about 110–140 px. The reference reads "F*ck it / I'll tell you / Everything", starting about x 61, y 134. The second and third lines may overlap the temple and cheek. They never cover the glowing eye. |
| Colour | White type, cool blue rim, orange sparkle, dark field. No second headline, no arrow, no laptop. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display headline.

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#FFFFFF`, Display 110–140 px, three lines, title case |
| Sparkle | The product mark from his video, glowing in the iris |
| Rim light | Cool blue, about `#2473B5`, on the left of the face |
| Field | Near-black, about `#00090A` |
| Accent | One orange sparkle, about `#E86A28`. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Serious - Balcony - Looking at Camera.jpg`, cropped tight to one eye so the half-face fills the right side and is cut off by the frame. Don't mirror. Never paste a face from `reference.jpg`. The glowing eye stays clear of the headline.
- **Sparkle:** the product mark from his video, glowing in the iris. Don't reuse the Claude sparkle unless the video is about Claude.
- **Line:** a new three-line shout from his video, 6 words at most. Don't reuse "F*ck it I'll tell you Everything".
- **Check:** the line, the glowing iris, and the half-face should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a near-black field.
4. Crop Harnoor's face to an extreme half-face closeup on the right, cut off by the frame, with cool blue rim light on the left of the face.
5. Replace the iris with a glowing product sparkle from his video.
6. Set a bold white three-line headline on the left. Keep it off the glowing eye.
7. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
