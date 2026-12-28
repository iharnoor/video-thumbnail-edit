# Desk Laptop + Arrow + Highlight Banner thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `desk-laptop-arrow-banner` |
| Label | Desk Laptop + Arrow + Highlight Banner |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Desk Laptop + Arrow + Highlight Banner reference](reference.jpg)

`reference.jpg` is Austin Marchese's YouTube thumbnail for ["Ask Claude These 5 Questions, You'll NEVER Waste Time Again"](https://www.youtube.com/watch?v=fFktpPMQzjI), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the laptop mark, and the line are not Harnoor's to reuse. The feed still had a 22:37 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

Shared Austin Marchese system across this set: Claude / AI-tool branding, a censored-swear punch headline, a hand-drawn arrow, and an orange accent box. Keep that orange box as a template colour carve-out: this README's Typography and colour table replaces the shared Accent and Field rows.

## When it fits

Use when the video is a desk demo: the creator at a laptop, one command across the top, and an arrow pointing at the machine. Skip it for a tight face crop, a chart, or a video with no desk shot.

Triggers: `desk-laptop-arrow-banner`, Desk Laptop + Arrow + Highlight Banner, desk laptop thumbnail, GET DONE banner, laptop arrow thumbnail.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Bright room, soft daylight, desk in the lower third. |
| Face | Creator seated at the desk, looking down at the laptop, slight smile. Cap optional. |
| Laptop | Open laptop in the lower centre-right, lid or screen showing the tool mark from the video. The reference shows the Claude logo on the lid. |
| Headline | Bold white caps across the top, about 96–120 px. The last word sits in a solid red-orange box. The reference reads "GET SH*T DONE", with "DONE" in the box about `#C44A28`. |
| Arrow | One curved white hand-drawn arrow pointing down at the laptop. |
| Colour | White caps, one orange box, white arrow, bright room. No second headline. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display banner.

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#FFFFFF`, Display 96–120 px |
| Highlight | Solid red-orange box, about `#C44A28`, white word inside |
| Arrow | Hand-drawn white curve pointing at the laptop |
| Field | Bright room, daylight |
| Accent | One orange highlight box. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Talking - Indoors - Hand Gesture and Glasses.png` or `Smile - Black Puffer - Indoor.png`. Don't mirror. Never paste a face from `reference.jpg`. Seat him at the desk. The banner stays above his head, never across the eyes or mouth.
- **Laptop:** his real machine, with the tool mark from his video. Don't reuse the Claude lid unless the video is about Claude.
- **Line:** a new 3–4 word caps line from his video, last word in the orange box. Don't reuse "GET SH*T DONE".
- **Check:** the banner, the arrow, the laptop, and his face should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a bright desk scene.
4. Place Harnoor seated, looking at the laptop.
5. Set a bold white caps banner across the top, last word in a red-orange box.
6. Point one curved white arrow down at the laptop.
7. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
