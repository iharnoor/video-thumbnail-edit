# Radar Chart + Two-Word Hook thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `radar-chart-two-words` |
| Label | Radar Chart + Two-Word Hook |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Radar Chart + Two-Word Hook reference](reference.jpg)

`reference.jpg` is Alex Hormozi's YouTube thumbnail for ["How to Achieve More in 1 Week than Most People Do in 24 Months"](https://www.youtube.com/watch?v=rRI0iH-cpjg), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the icons and the line are not Harnoor's to reuse. The feed still had a 15:47 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video compares several traits or options and argues that one matters most. The hook has to fit in two words. Skip it for a trend over time, a single number, or a process with steps.

Triggers: `radar-chart-two-words`, Radar Chart + Two-Word Hook, radar chart thumbnail, spider chart thumbnail, go fast thumbnail.

This is a different layout from `visual-graph`: that one shows a process or a chain. This one compares profiles on a radar chart. Use `highlight-pill-hockey-stick` for growth over time.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | His room on the left, fading from about x 500 to 700 into a near-black chalkboard on the right. Faint, blurred chalk notes sit behind the chart and are not meant to be read. |
| Face | Large, on the left. The head runs from about y 25 to 475, x 145–505, and the shoulders reach about x 712 at the bottom edge. Calm, front-on, eyes on the camera, one hand raised at chest height. |
| Headline | Two lowercase words, x 648–1180, y 42–200 including the descender. "go fast" on the reference. |
| Arrow | One curved white arrow from under the second word, about x 1070, y 185, to the chart at about x 1010, y 270. |
| Radar chart | Hand-drawn white five-sided grid, tilted, about x 668–1185, y 188–705. |
| Shapes | Three hatched shapes with round dots at the corners: blue, the largest, with a glow; orange; and yellow. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. YouTube's duration badge lands there. |

## Typography and colour

Type sizes sit in the skill's shared bands unless this table says otherwise: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px.

| Token | Value |
| --- | --- |
| Headline | Inter ExtraBold, lowercase, white, tight tracking, about 165 px font size, with a soft dark shadow. This is slightly larger than the shared Display band on purpose. |
| Grid and arrow | White, 4–10 px, hand-drawn |
| Accent | Blue about `#01ABFF` with a glow, for the winning shape only. This row replaces the shared Accent colour. |
| Other shapes | Orange about `#FF5500` and yellow about `#F0D603`, no glow |
| Field | Near-black board, about `#171312`. This row replaces the shared Field colour. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/), on the left. Start with `Neutral - Leather Jacket 04.png` or `Neutral - Leather Jacket 03.png`. Never generate or change his expression. Don't mirror. Never paste a face from `reference.jpg`.
- **Chart:** the traits and shapes have to match what he says in the video. Do not present made-up scores as measured data.
- **Chalk notes:** a few faint words or sketches from his own video, or none. Keep them faint. They don't count toward the six words.
- **Line:** a new two-word hook from his video. Don't reuse "go fast".
- **Check:** the two words, the glowing shape and his expression should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set his own room on the left, fading into a near-black board on the right.
4. Place Harnoor on the left, large, calm and front-on.
5. Set two heavy lowercase white words at the top right.
6. Draw the white radar grid under them, then the three shapes, with a glow on the winning one only.
7. Add one curved white arrow from the words to the winning trait.
8. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
9. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
