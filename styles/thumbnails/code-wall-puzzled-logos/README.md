# Code Wall + Puzzled Creator + Floating Tech Logos thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `code-wall-puzzled-logos` |
| Label | Code Wall + Puzzled Creator + Floating Tech Logos |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Code Wall + Puzzled Creator + Floating Tech Logos reference](reference.jpg)

`reference.jpg` is Andrew Codesmith's YouTube thumbnail for ["Something Strange Is Happening To The Job Market"](https://www.youtube.com/watch?v=KRCZLILRI5g), saved at 1280×720 from the same artwork as the feed still. It is a layout reference only: the face, the logos, and the line are not Harnoor's to reuse. The feed still had an 8:29 duration badge and a thin right-edge scrollbar; the saved reference has neither. Generated thumbnails must never include those marks or any other player chrome.

## When it fits

Use when the video is a puzzled take on a confusing tech or job-market shift, and the picture is a creator in front of a code wall with a few large tool logos. Skip it for a calm explainer, a ranking, or a video with no code backdrop.

Triggers: `code-wall-puzzled-logos`, Code Wall + Puzzled Creator + Floating Tech Logos, code wall thumbnail, "wtf is happening" layout.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Dark multi-column IDE code wall, edge to edge. Syntax colours stay dim so the headline and logos read first. |
| Headline | Bold lowercase white sans across the top, about 96–120 px. The reference reads "wtf is happening". |
| Face | Centred creator, looking upward, one finger to the lips. Eyes and mouth stay clear of the headline. |
| Logos | Four large floating marks: one on the left of the head, three stacked on the right. The reference uses a Gemini sparkle, OpenAI, Microsoft, and a Claude Code pixel mascot. |
| Colour | White headline, dark code, full-colour logos. No pill, no second headline. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#FFFFFF`, lowercase, display band 96–120 px |
| Field | Dark IDE, near `#0E0E0E` under the code |
| Logos | Real marks from the video, large, no labels |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Puzzled - Beige Shirt - Studio.png` or `Looking Up - Black Puffer - Kitchen.jpg`. Don't mirror. Never paste a face from `reference.jpg`.
- **Code wall:** a real editor from his video, or a generic dark IDE. Don't reuse Andrew Codesmith's code.
- **Logos:** the tools his video is about. Don't reuse the reference logo set unless those are his examples.
- **Line:** a new short lowercase line from his video. Don't reuse "wtf is happening".
- **Check:** the line, his puzzled look, and the logos should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Fill the frame with a dark code wall.
4. Place Harnoor centred, looking up, with a puzzled hand-to-face pose, clear of the headline.
5. Set a bold lowercase white headline across the top.
6. Float four large logos from his video around the head.
7. Leave the bottom-right 200×80 clear. Never add a duration badge, scrollbar, or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
