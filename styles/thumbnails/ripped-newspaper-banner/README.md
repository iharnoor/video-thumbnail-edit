# Ripped Newspaper + Highlighted Top Banner thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `ripped-newspaper-banner` |
| Label | Ripped Newspaper + Highlighted Top Banner |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Ripped Newspaper + Highlighted Top Banner reference](reference.jpg)

`reference.jpg` is Sandeep Swadia's YouTube thumbnail for ["I'm Begging You: Fall Behind on AI"](https://www.youtube.com/watch?v=d0b2sxvGz88). The feed still was titled "Feel Behind On AI? Please Watch This." It was cropped to the artwork and scaled to 1280×720. It is a layout reference only: the face, the newspaper and the line are not Harnoor's to reuse. The feed still had a 16:28 duration badge and a thin right-edge scrollbar; both were painted out of this reference. Generated thumbnails must never include those marks or any other player chrome.

## When it fits

Use when the video tells the viewer to ignore the noise around a new model, a launch, or a pile of AI news, and the picture is a physical newspaper ripped in two. Skip it for a ranking, a chart, a calm studio question, or a video with no newsprint prop.

Triggers: `ripped-newspaper-banner`, Ripped Newspaper + Highlighted Top Banner, ripped newspaper, IGNORE IT ALL, NEW AI MODEL, highlighted top banner.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Moody dark studio, edge to edge. Warm orange bokeh on the left, about `#24180C`. Cool dark blue-gray on the right, about `#243039`. No room clutter beyond the soft lights. |
| Headline | Full-width uppercase white sans across the top, behind the head, about 110–140 px, with a soft drop shadow. The reference reads "IGNORE IT ALL", about x 138–1165, y 13–143. |
| Highlight | A solid vivid-purple block behind the first word only. The reference block is about `#9350F2`, x 127–738, y 11–164. The rest of the line stays plain white. |
| Face | Centred creator, calm or deadpan, looking into the lens, mid-chest up. The head overlaps the lower edge of the headline band. Eyes and mouth stay clear of the type. |
| Prop | A physical newspaper ripped cleanly in two, one half in each hand, held up beside the face. Left half reads "NEW AI", right half reads "MODEL", in bold condensed black newsprint. Body copy stays small and quiet. The tear is a real ripped edge, not a straight cut. |
| Colour | White headline, one purple highlight, black newsprint, dark studio. No second headline, no pill, no logo lockup. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

| Token | Value |
| --- | --- |
| Headline | Poppins Black or Archivo Black (`fonts/archivoblack/ArchivoBlack-Regular.ttf`), `#FFFFFF`, uppercase, 110–140 px, soft drop shadow |
| Highlight | Solid vivid purple about `#9350F2`, tight to the first word, with a little padding |
| Newsprint labels | Archivo Black or Poppins Black, `#111111`, bold condensed, about 64–80 px |
| Field | Dark studio, warm left about `#24180C`, cool right about `#243039` |
| Accent | One purple highlight, about `#9350F2`. This row replaces the shared Accent and Field colours. No second accent. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Skeptical - Beige Shirt - Studio.png`, `Serious - Balcony - Looking at Camera.jpg`, or `Neutral - Leather Jacket 01.png`. Don't mirror. Never paste the sample creator's face from `reference.jpg`. Prefer a calm or deadpan expression. If the photo has no hands, composite his hands holding the torn paper, or pick a hands-visible photo such as `Talking - Indoors - Hand Gesture and Glasses.png` and keep the expression calm.
- **Prop:** a real torn newspaper, or a drawn newsprint sheet, with two short labels from his video. Don't reuse "NEW AI" / "MODEL" unless that is his line.
- **Line:** a new 2–4 word uppercase line from his video. Put the first word in the purple block. Don't reuse "IGNORE IT ALL".
- **Check:** the headline, the purple block, both newspaper halves, and his expression should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a dark studio field with warm orange bokeh on the left.
4. Place a full-width uppercase white headline across the top, with a solid purple block behind the first word only.
5. Centre Harnoor, calm, holding a newspaper ripped in two, one labeled half in each hand. Keep the eyes and mouth clear of the type.
6. Leave the bottom-right 200×80 clear. Never add a duration badge, scrollbar, or other YouTube UI.
7. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
