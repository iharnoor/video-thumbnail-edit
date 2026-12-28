# Start Using This + Logo Chain + Rising Chart thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `start-using-this-logo-chain` |
| Label | Start Using This + Logo Chain + Rising Chart |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Start Using This + Logo Chain + Rising Chart reference](reference.jpg)

`reference.jpg` is Austin Marchese's YouTube thumbnail for ["The NEXT Wave of AI Agents is Already Here"](https://www.youtube.com/watch?v=LMwmGtMTa_o), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the app icons, and the line are not Harnoor's to reuse. The feed still had a 10:59 duration badge, rounded corners, and a neighbouring-thumbnail sliver on the right; the saved reference has none of that chrome. Generated thumbnails must never include a duration badge or other player UI.

Shared Austin Marchese system across this set: Claude / AI-tool branding, a short punch headline, a hand-drawn arrow, and an orange or red accent. On this layout the accent is the rising green chart and the glowing end tile. Keep those oranges and the chart green as a template colour carve-out: this README's Typography and colour table replaces the shared Accent and Field rows, the way a labeled template keeps its own highlight colour.

## When it fits

Use when the video is a "start using this tool" hook, a chain of apps that ends on the one that matters, or a next-wave AI-agents explainer. Skip it for a calm studio statement, a ranking, or a video with no tool chain to show.

Triggers: `start-using-this-logo-chain`, Start Using This + Logo Chain + Rising Chart, start using this, logo chain thumbnail, rising chart thumbnail.

This is a different layout from viral format **Visual Graph** (`visual-graph`): Visual Graph puts a short title beside a simple node line. This one is a light blurred UI field, a two-line black headline, a dotted logo chain, and a rising candlestick chart on the right edge.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Light blurred UI / docs field, about `#DCE0E3` to `#EEF1F3`. Soft, no hard room edges. |
| Face | Smiling creator, bottom-left, about the left 38% of the frame, chest-up. Cap optional. Eyes clear of the headline. |
| Headline | Bold black two-line sans, top-centre to top-right of the face. The reference reads "Start Using / This", about 96–120 px. |
| Chain | A dotted red-to-orange line through three or four rounded app-icon tiles, ending on one glowing blue square. The reference uses ChatGPT, Gemini, Claude, then a blank glowing tile. |
| Arrow | One hand-drawn black arrow pointing down at the last tile. |
| Chart | Rising green candlestick chart hugging the right edge, about `#2EC42F`. |
| Colour | Black headline, light field, dotted warm chain, green chart, one blue glow. No second headline. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display headline.

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#111111`, Display 96–120 px, two lines |
| Field | Light blurred UI, about `#DCE0E3` |
| Chain | Dotted warm line, about `#E24A2A` into `#F0A020` |
| End tile | Glowing blue square, about `#3B82F6` |
| Chart | Rising green candles, about `#2EC42F` |
| Accent | Chart green plus the glowing end tile. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Smile - Black Puffer - Indoor.png`, `Smile - Vatican - Navy Tee.jpg`, or `Surprised - Beige Shirt - Studio.png`. Don't mirror. Never paste a face from `reference.jpg`. Place him bottom-left. The headline stays above and to the right of his eyes and mouth.
- **Chain:** the real tools from his video, ending on the one the line is about. Don't reuse ChatGPT / Gemini / Claude unless those are his examples.
- **Line:** a new 2–4 word line from his video. Don't reuse "Start Using This".
- **Check:** the line, the chain, the chart, and his smile should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a light blurred UI field.
4. Place Harnoor bottom-left, smiling, eyes clear of type.
5. Set a bold black two-line headline in the upper centre-right.
6. Run a dotted warm chain through the real tool tiles, ending on one glowing square.
7. Point one hand-drawn black arrow at that last tile, and add the rising green chart on the right edge.
8. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
9. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
