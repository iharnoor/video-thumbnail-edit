# Feels Illegal + Dual Icons thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 29, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `feels-illegal-dual-icons` |
| Label | Feels Illegal + Dual Icons |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Feels Illegal + Dual Icons reference](reference.jpg)

`reference.jpg` is Jack Roberts's YouTube thumbnail for ["I Built a $10,000 Website With Antigravity + Nano Banana 3"](https://www.youtube.com/watch?v=ME4MPQGxluU), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the two app icons, and the line are not Harnoor's to reuse. The feed still had a 20:38 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video is a two-tool build that feels too easy: a centred creator holding one big 3D app icon in each hand, and a white headline across the top. Skip it for a single held object, a ranking, or a calm explainer.

Triggers: `feels-illegal-dual-icons`, Feels Illegal + Dual Icons, feels illegal thumbnail, dual 3D icons, two tools in hand.

This is a different layout from `held-icon-purple-pill`: that one holds one icon beside a purple pill. This one centres the creator and puts one large icon in each hand under a full-width headline.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Dark studio field, about `#0B0B0D`, with a faint warm edge light. |
| Face | Creator centred, chest-up, cap optional, holding one icon in each hand. Eyes clear of the headline. |
| Headline | Bold white uppercase sans across the top, about 110–140 px, edge to edge. The reference reads "FEELS ILLEGAL". The head can sit in front of the middle letters, but the eyes and mouth stay clear. |
| Icons | Two large glossy 3D app icons, one in each hand, about 280–340 px. The reference uses a white Antigravity tile on the left and a yellow banana tile on the right. |
| Colour | White headline, dark field, two colourful icons. No pill, no second line. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display headline.

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#FFFFFF`, Display 110–140 px, uppercase |
| Field | Dark studio, about `#0B0B0D` |
| Accent | The two icon colours. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Talking - Blazer - Both Hands Raised.png` or `Smirk - Leather Jacket 04.png`. Don't mirror. Never paste a face from `reference.jpg`. Place him centred, holding one icon in each hand. The headline stays above his eyes.
- **Icons:** the two real tools from his video. Don't reuse Antigravity or the banana icon unless those are his examples.
- **Line:** a new 2–3 word line from his video. Don't reuse "FEELS ILLEGAL".
- **Check:** the line, both icons, and his face should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a dark studio field.
4. Set a bold white uppercase headline across the top.
5. Place Harnoor centred, holding one real 3D tool icon in each hand.
6. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
7. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
