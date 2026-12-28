# Glow Node Graph + Bottom Caption thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `glow-node-graph-caption` |
| Label | Glow Node Graph + Bottom Caption |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Glow Node Graph + Bottom Caption reference](reference.jpg)

`reference.jpg` is Austin Marchese's YouTube thumbnail for ["Stanford's Graph Method Explained: How to 10x Your Claude Productivity"](https://www.youtube.com/watch?v=5nB8Rs4l0_M), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the Stanford mark, the mascot nodes, and the line are not Harnoor's to reuse. The feed still had a 13:10 duration badge, a right-edge scrollbar, and a "13 chapters" row; the saved reference has none of that chrome. Generated thumbnails must never include player UI.

Shared Austin Marchese system across this set: Claude / AI-tool branding, a censored-swear punch headline, and a red-orange accent. On this layout the accent is the radial glow behind the node graph. Keep that red-orange as a template colour carve-out: this README's Typography and colour table replaces the shared Accent and Field rows.

## When it fits

Use when the video explains a graph, agent network, or method that "works", and one bottom caption can carry the proof. Skip it for a light tutorial, a corkboard, or a video with no network to draw.

Triggers: `glow-node-graph-caption`, Glow Node Graph + Bottom Caption, glow graph thumbnail, node graph caption, "This Sh*t Works" layout.

This is a different layout from viral format **Visual Graph** (`visual-graph`): Visual Graph is a small side diagram. This one fills the frame with a glowing node network behind a centred face and a full-width bottom caption.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Dark field with a red-orange radial glow behind the head, about `#1A0C08` at the edges and `#E24A1A` at the glow. |
| Face | Centred smiling creator, chest-up. Cap optional. Eyes clear of the caption. |
| Graph | White connector lines fanning left and right, with small pixel mascot nodes. One larger logo tile on the left. The reference uses the Stanford mark and Claude-like pixel nodes. |
| Headline | Bold white bottom caption, full width, about 96–120 px. The reference reads "This Sh*t Works". |
| Colour | White caption, red-orange glow, white graph lines, dark edges. No second headline, no arrow. |
| Empty space | Keep the bottom-right 200×80 from covering the last word. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display caption.

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#FFFFFF`, Display 96–120 px |
| Field | Dark edges about `#1A0C08`, radial glow about `#E24A1A` |
| Graph | White connector lines, small pixel nodes, one larger logo tile |
| Accent | One red-orange glow. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Smile - Black Puffer - Indoor.png` or `Surprised - Beige Shirt - Studio.png`. Don't mirror. Never paste a face from `reference.jpg`. Centre him. The caption stays below his chin, never across the eyes or mouth.
- **Graph:** nodes and one logo from his video. Don't reuse the Stanford mark or Claude mascots unless the video is actually about them.
- **Line:** a new 3–5 word bottom caption from his video. Don't reuse "This Sh*t Works".
- **Check:** the caption, the glow, the graph, and his smile should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a dark field with a red-orange radial glow.
4. Draw a white-line node graph fanning out on both sides, plus one logo tile from his video.
5. Place Harnoor centred, smiling, chest-up.
6. Set one bold white bottom caption.
7. Leave the bottom-right 200×80 from covering the last word. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
