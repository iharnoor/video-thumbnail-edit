# Whiteboard Wall + Pointing Creator + Yellow Punch Word thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `whiteboard-wall-yellow-punch` |
| Label | Whiteboard Wall + Pointing Creator + Yellow Punch Word |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Whiteboard Wall + Pointing Creator + Yellow Punch Word reference](reference.jpg)

`reference.jpg` is Eric Partaker's YouTube thumbnail for ["I've Coached 1,000+ CEOs And Learned This"](https://www.youtube.com/watch?v=XX_kS3HebxQ), cropped from a feed still to the artwork and scaled to 1280×720. It is a layout reference only: the face, the framework, and the line are not Harnoor's to reuse. The feed still had a 24:45 duration badge; it was painted out of this reference. Generated thumbnails must never include that badge or any other player chrome.

This is a different layout from **Whiteboard Framework + Brand Header** (`whiteboard-framework-brand`), also an Eric Partaker still. That one uses a prestige serif brand header, three coloured-marker columns, and a white-plus-gold overlay. This one is a full-wall numbered framework grid with dashed dividers, a pointing creator, and a yellow-box punch word. It is also different from viral format **Whiteboard** and from **Whiteboard Doodle Split**, which put loose doodles behind the face rather than a numbered wall of sections.

## When it fits

Use when the video teaches a framework, a business system, a productivity method, or an "X rules" explainer, and the whole system can sit on one board behind him. Skip it when there is no real framework to draw, or when the hook is a single emotional sentence with no board.

Triggers: `whiteboard-wall-yellow-punch`, Whiteboard Wall + Pointing Creator + Yellow Punch Word, whiteboard wall, yellow punch word, "Stop Working Harder" layout, frameworks, business, productivity, X rules.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Full-bleed wall-sized hand-drawn whiteboard, off-white about `#E8E8E6`, filling the frame. Numbered sections in black marker caps, separated by dashed dividers. The reference shows "1) 10X GOAL" with a green 10X curve and a red ORDINARY line, "2)" a model panel with an airplane doodle, "3) 80/20 FOCUS" with a funnel, "4) RIGHT PEOPLE" with an org chart, and "REMOVE THE BOTTLENECK". Draw his own sections. Keep the dense "whole system on one board" feel, quieter than the headline. |
| Face | Centred, waist-up, in front of the board, slightly blocking the middle sections. Confident slight smile, looking into the lens. One hand points toward the camera in the foreground. |
| Headline | Huge bold white sans across the bottom third, with a dark shadow. The setup words sit on the left. The punch word sits in a solid bright yellow highlight box, black text. The reference reads "Stop Working" then "Harder". About 96–130 px. Keep it clear of the eyes and mouth. |
| Colour | Whiteboard neutrals, black marker, one green and one red on the board drawings, white headline, yellow punch box. One accent. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. Shared accent rules still apply: one accent, light field `#FFFFFF` family, white type `#FFFFFF`.

| Token | Value |
| --- | --- |
| Headline setup | Poppins ExtraBold or Black, `#FFFFFF`, Display 96–130 px, dark shadow |
| Punch word | Poppins Black, ink about `#111111`, on a solid yellow box. Reference yellow about `#F6E84A`. Harnoor's accent may use sticky yellow `#FFE066` with ink `#221E1C`. |
| Board titles | Marker-style sans, black, Labels 18–28 px, numbered |
| Board drawings | Black marker, plus one green and one red on the charts |
| Board | Off-white about `#E8E8E6` |

## Subject placement

The pointing creator is the subject. For Harnoor, that person is always Harnoor.

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Talking - Indoors - Hand Gesture and Glasses.png` or `Talking - Blazer - Both Hands Raised.png`. Don't mirror. Never paste the sample creator's face from `reference.jpg`. Place him centred, waist-up, pointing toward the camera, eyes and mouth clear of the headline.
- **Board:** draw the numbered sections from his own video. Don't reuse 10X GOAL, 80/20 FOCUS, RIGHT PEOPLE, or "Stop Working Harder".
- **Line:** a new 2–4 word line from his video. Setup words in white. One punch word in the yellow box.
- **Check:** the pointing hand, his face, the yellow punch word, and at least two board titles should read at 160 px wide. If the board dies at that size, enlarge the section titles and drop the small chart labels.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`, as the pointing creator. Never the sample creator's face.
3. Build a full-wall numbered whiteboard grid with dashed dividers from his video.
4. Place him centred, waist-up, pointing toward the camera, slightly blocking the board.
5. Set the bottom headline: white sans setup words, one punch word in a solid yellow box with dark text.
6. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
7. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
