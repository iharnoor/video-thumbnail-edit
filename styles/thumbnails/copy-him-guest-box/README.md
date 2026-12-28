# Copy Him Guest + Orange Box thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `copy-him-guest-box` |
| Label | Copy Him Guest + Orange Box |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Copy Him Guest + Orange Box reference](reference.jpg)

`reference.jpg` is Austin Marchese's YouTube thumbnail for ["How Claude Code's Creator Starts EVERY Project"](https://www.youtube.com/watch?v=KWrsLqnB6vA), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the guest face, the Claude pin, and the line are not Harnoor's to reuse. The feed still had a 12:17 duration badge, a right-edge scrollbar, and a "7 chapters" row; the saved reference has none of that chrome. Generated thumbnails must never include player UI.

Shared Austin Marchese system across this set: Claude / AI-tool branding, a short punch headline, and an orange accent box. Keep that orange box as a template colour carve-out: this README's Typography and colour table replaces the shared Accent and Field rows.

## When it fits

Use when the video says to copy one builder's method, with the person on the left and a two-line "COPY / HIM" shout on the right. Skip it for a desk demo, a chart, or a video with no person to copy.

Triggers: `copy-him-guest-box`, Copy Him Guest + Orange Box, copy him thumbnail, orange HIM box, guest copy thumbnail.

This is a different layout from `corkboard-pinned-sign`: that one is a corkboard with a taped paper sign. This one is a dark code field, the guest on the left, and "HIM" in a solid orange box.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Dark blurred code field, about `#1A1917`. |
| Face | Guest on the left, about 42% of the width, smiling, chest-up. The reference is a bald guest in a brown jacket with an orange Claude pin. |
| Headline | Huge white caps on the right. "COPY" on the first line. "HIM" in white inside a solid orange box about `#DA7757`. Display about 120–150 px. |
| Colour | White caps, one orange box, dark code field. No arrow, no second headline. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display two-line shout.

| Token | Value |
| --- | --- |
| Headline | Poppins Black, `#FFFFFF`, Display 120–150 px |
| Highlight | Solid orange box, about `#DA7757`, white word inside |
| Field | Dark blurred code, about `#1A1917` |
| Accent | One orange box. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/), in the left guest slot. That includes this COPY HIM guest slot unless he says to feature the guest. Start with `Smile - Black Puffer - Indoor.png` or `Smirk - Leather Jacket 01.png`. Don't mirror. Never paste a face from `reference.jpg`. The shout stays on the right, never across his eyes or mouth.
- **Guest:** use the real guest only when Harnoor says to feature that person, and only if he has the right to use the photo.
- **Line:** a new two-line caps shout from his video. Don't reuse "COPY HIM" unless that is his line.
- **Check:** the shout, the orange box, and his face should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`, unless he asked to feature the guest.
3. Set a dark blurred code field.
4. Place Harnoor on the left, smiling, chest-up.
5. Set huge white "COPY" on the right, with the second word in a solid orange box.
6. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
7. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
