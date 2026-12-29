# Two-Line Shout + Logo + Side Reaction thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `shout-over-logo-reaction` |
| Label | Two-Line Shout + Logo + Side Reaction |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Two-Line Shout + Logo + Side Reaction reference](reference.jpg)

`reference.jpg` is Theo - t3.gg's YouTube thumbnail for ["Anthropic is being weird again..."](https://www.youtube.com/watch?v=1O_OzyG6AuQ), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the icons and the line are not Harnoor's to reuse. The feed still had a 23:54 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video is a strong opinion about one company or product the viewer knows by its logo. The hook has to split into a short lead-in and one punch word. Skip it for a neutral review, a comparison of several tools, or a brand whose logo needs explaining.

Triggers: `shout-over-logo-reaction`, Two-Line Shout + Logo + Side Reaction, shout over logo thumbnail, they have to stop thumbnail, one logo reaction.

This is a different layout from `minimal-studio-statement`: this one has a white field, a brand logo and a cut-out face on the right. Use `crash-chart-slashed-logos` when there are several logos or a falling chart.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Plain white, `#FFFFFF`. No texture and no shadow behind the type. |
| Face | Cut-out on the right, large. Hair touches the top edge, the head starts at about x 880, and the shoulder comes in to about x 730 at the bottom edge. Uneasy grimace, eyes on the camera. |
| Headline, line 1 | Black heavy caps lead-in, x 93–812, y 47–113, about 66 px tall. "THEY HAVE TO" on the reference. |
| Headline, line 2 | One punch word set to the same width, x 94–812, y 137–322, about 185 px tall. "STOP" on the reference. |
| Logo | One flat logo, about 315×315 px at x 257–572, y 381–696, centred under the headline block. |
| Wardrobe | Dark shirt, so the face and shoulder hold against white. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. YouTube's duration badge lands there. |

## Typography and colour

Type sizes sit in the skill's shared bands unless this table says otherwise: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px.

| Token | Value |
| --- | --- |
| Headline | Poppins Black (in `fonts/`) or Montserrat Black, `#000000`, caps, both lines the same width |
| Line 1 | Secondary, 60–80 px |
| Line 2 | One punch word, 185 px visible cap height, not font size. Fit both lines to their visible bounds. This is larger than the shared Display band on purpose. |
| Field | White, `#FFFFFF` |
| Accent | The logo's own brand colour, about `#DA7757` on the reference. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/), on the right. Start with `Skeptical - Leather Jacket 01.png`, with `Concerned - Leather Jacket 01.png` as the fallback. Never generate or change his expression. Don't mirror. Never paste a face from `reference.jpg`.
- **Logo:** the real, current logo of the company his video is about, unaltered. One logo only.
- **Line:** a new lead-in and punch word from his video. Don't reuse "THEY HAVE TO STOP". It has to be an opinion he states in the video, not an unproven claim about the company.
- **Check:** the punch word, the logo and his expression should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a plain white field.
4. Place a cut-out of Harnoor on the right, large, with the type clear of his face.
5. Set the lead-in and the punch word in black caps, both to the same width.
6. Centre one real flat logo under the headline.
7. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
