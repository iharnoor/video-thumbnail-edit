# Corkboard Pinned Sign + COPY HIM thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `corkboard-pinned-sign` |
| Label | Corkboard Pinned Sign + COPY HIM |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Corkboard Pinned Sign + COPY HIM reference](reference.jpg)

`reference.jpg` is Austin Marchese's YouTube thumbnail for ["Stop Building Claude Projects Nobody Wants. Copy Alexandr Wang Instead"](https://www.youtube.com/watch?v=ZAe1nZKChfE), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the pinned icons, and the line are not Harnoor's to reuse. The feed still had an 18:26 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

Shared Austin Marchese system across this set: Claude / AI-tool branding, a short punch headline, and an orange accent. On this layout the accent is the orange border of the taped paper sign. Keep that orange as a template colour carve-out: this README's Typography and colour table replaces the shared Accent and Field rows.

## When it fits

Use when the video says to copy one person's method, and the proof can sit on a corkboard: a taped sign, a few pinned tool tiles, one face. Skip it for a chart, a calm studio portrait, or a video with no "copy this person" hook.

Triggers: `corkboard-pinned-sign`, Corkboard Pinned Sign + COPY HIM, corkboard thumbnail, COPY HIM sign, pinned sign thumbnail.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Brown corkboard, about `#6B4423` to `#8A5A32`, edge to edge. |
| Face | Subject on the left, about 40% of the width, chest-up, slight smile. The reference is Alexandr Wang. |
| Sign | White paper with a torn lower edge, thick orange border about `#E36A2C`, taped at the corners, centre-right. |
| Headline | Huge black caps, two lines, "COPY / HIM" on the reference, about 110–140 px. |
| Pins | Three or four rounded app-icon tiles around the sign, each with a red push pin. The reference uses a handwriting app, Claude, a ring app, and Meta. |
| Colour | Cork brown, white paper, orange border, black caps, red pins. No second headline. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display two-line shout.

| Token | Value |
| --- | --- |
| Headline | Poppins Black, `#111111`, Display 110–140 px, two stacked caps lines |
| Sign | White paper, orange border about `#E36A2C`, tape at the corners |
| Field | Corkboard brown, about `#6B4423` |
| Pins | Red push pins, about `#D32F2F` |
| Accent | One orange sign border. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/), in the left subject slot. That includes this COPY HIM guest slot unless he says to feature the guest. Start with `Smile - Black Puffer - Indoor.png` or `Smirk - Mint Tee and Black Jacket - Head Tilt.png`. Don't mirror. Never paste a face from `reference.jpg`. The sign never crosses his eyes or mouth.
- **Pins:** the real tools or the person his video is about. Don't reuse Alexandr Wang's board unless the video is actually about him, and only then if Harnoor asked to feature that guest.
- **Line:** a new two-word caps line from his video. Don't reuse "COPY HIM" unless that is his line.
- **Check:** the sign, the pins, and his face should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`, unless he asked to feature the guest.
3. Set a brown corkboard field.
4. Place Harnoor on the left, chest-up.
5. Tape a white paper sign with an orange border centre-right.
6. Set a huge black two-line caps headline on the sign.
7. Pin three or four real tool tiles around the sign with red push pins.
8. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
9. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
