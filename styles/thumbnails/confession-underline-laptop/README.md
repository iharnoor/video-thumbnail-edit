# Confession Underline + Laptop Arrow thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `confession-underline-laptop` |
| Label | Confession Underline + Laptop Arrow |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Confession Underline + Laptop Arrow reference](reference.jpg)

`reference.jpg` is Austin Marchese's YouTube thumbnail for ["Paste This Into Claude, It'll Make You Build 10x Faster."](https://www.youtube.com/watch?v=TP73qyFWDcY), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the laptop mark, and the line are not Harnoor's to reuse. The feed still had a 15:12 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

Shared Austin Marchese system across this set: Claude / AI-tool branding, a censored-swear punch headline, a hand-drawn arrow, and an orange accent. On this layout the accent is the marker underline. Keep that orange as a template colour carve-out: this README's Typography and colour table replaces the shared Accent and Field rows.

## When it fits

Use when the video is a confession or a paste-this prompt: a three-line lowercase line on the left, an underline on the last words, an arrow to a laptop, and the creator looking down at the machine. Skip it for a bright desk banner, a corkboard, or a video with no laptop beat.

Triggers: `confession-underline-laptop`, Confession Underline + Laptop Arrow, confession thumbnail, orange underline laptop, "I'll tell you everything" layout.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Dark moody field, about `#1A120E`, with a warm glow near the laptop. |
| Face | Creator on the right, looking down at the laptop. Cap optional. |
| Headline | White lowercase three-line handwritten-feel sans on the left, about 72–96 px. The reference reads "f*ck it, / I'll tell you / everything". |
| Underline | One orange marker stroke under the last line, about `#E24A1A`. |
| Laptop | Open laptop lower-centre, lid showing the tool mark. The reference shows the Claude logo. |
| Arrow | One curved white hand-drawn arrow from the line down to the laptop. |
| Colour | White type, one orange underline, white arrow, dark field. No second headline. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses a Secondary-to-Display lowercase stack, about 72–96 px, so the three lines still read at 160 px.

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold, `#FFFFFF`, lowercase, about 72–96 px, three lines |
| Underline | Orange marker stroke, about `#E24A1A`, under the last line |
| Arrow | Hand-drawn white curve pointing at the laptop |
| Field | Dark moody, about `#1A120E` |
| Accent | One orange underline. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Talking - Indoors - Hand Gesture and Glasses.png` or `Serious - Claude Code - Glasses and Black Tee.png`. Don't mirror. Never paste a face from `reference.jpg`. Place him on the right, looking down at the laptop. The line stays on the left, never across his eyes or mouth.
- **Laptop:** his real machine, with the tool mark from his video. Don't reuse the Claude lid unless the video is about Claude.
- **Line:** a new three-line lowercase confession from his video. Don't reuse "f*ck it, I'll tell you everything".
- **Check:** the line, the underline, the arrow, the laptop, and his face should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a dark moody field.
4. Set a white lowercase three-line line on the left, with an orange underline under the last line.
5. Place the laptop lower-centre and point one curved white arrow at it.
6. Place Harnoor on the right, looking down at the laptop.
7. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
