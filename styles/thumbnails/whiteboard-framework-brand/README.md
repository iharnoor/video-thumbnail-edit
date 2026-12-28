# Whiteboard Framework + Brand Header thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `whiteboard-framework-brand` |
| Label | Whiteboard Framework + Brand Header |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Whiteboard Framework + Brand Header reference](reference.jpg)

`reference.jpg` is Eric Partaker's YouTube thumbnail for ["Everything I Learned at McKinsey in 23 Minutes"](https://www.youtube.com/watch?v=wZTtiAcdSRo), cropped from a feed still to the artwork and scaled to 1280×720. It is a layout reference only: the face, the brand name, the framework and the line are not Harnoor's to reuse. The 22:56 badge comes from YouTube.

## When it fits

Use when the video teaches a numbered method borrowed from a known firm, school, or playbook, and the whiteboard itself is the proof. Skip it when there is no real framework to draw, or when the hook is a single emotional sentence.

Triggers: `whiteboard-framework-brand`, Whiteboard Framework + Brand Header, numbered whiteboard, prestige serif header, "Think like them" layout.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | A real whiteboard filling the frame, off-white, with a thin horizontal rule under the header. |
| Header | Prestige serif across the top, dark navy, about 72–96 px. The reference reads "McKinsey & Company". On Harnoor's thumbnail this is the source or the topic, never a borrowed firm name unless the video is actually about that firm. |
| Framework | Three numbered columns behind the presenter. Each column: a circled number, a short coloured marker title, a one-line subtitle, and a simple chart. Marker colours in the reference: red, blue, green. |
| Face | Centred, chest-up, in front of the middle column. Hands and a gesture in frame. Looking into the lens. |
| Bottom line | Overlay across the lower third. Bold white sans for the setup words, gold/yellow italic serif on the emphasis word. The reference reads "Think like" in white and "them" in gold italic. About 96–120 px. Keep it clear of the eyes and mouth. |
| Colour | Whiteboard neutrals, three marker colours on the board, white + gold on the overlay. No extra pill. |
| Empty space | Keep the bottom-right 200×80 clear for the duration badge. |

## Typography and colour

| Token | Value |
| --- | --- |
| Header | Playfair Display or a similar prestige serif, navy about `#1B2A4A`, 72–96 px |
| Board titles | Marker-style sans, coloured, about 28–40 px |
| Overlay setup | Poppins ExtraBold, `#FFFFFF`, 96–120 px |
| Overlay emphasis | Playfair Display Italic, gold about `#E0B43A` |
| Board | `#F7F7F5` |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Talking - Indoors - Hand Gesture and Glasses.png` or `Talking - Blazer - Both Hands Raised.png`. Don't mirror. Never paste the sample creator's face from `reference.jpg`.
- **Board:** draw the three steps from his own video. Don't reuse McKinsey, 80/20, or "Think like them".
- **Header:** the real source he is teaching from, or a short topic line. Do not imply a firm made or sponsored the video.
- **Line:** a new overlay from his video. Mix white sans with one gold italic emphasis word.
- **Check:** the header, the three steps, and the overlay should all read at 160 px wide. If the board text dies at that size, enlarge the three titles and drop the small subtitles.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Build a whiteboard with a prestige serif header and a numbered 3-step coloured-marker framework.
4. Place him centred, in front of the middle step, eyes and mouth clear.
5. Set the bottom overlay: white sans plus one gold italic emphasis word.
6. Leave the bottom-right 200×80 clear.
7. Export `thumbnail.jpg` at 1280×720. No YouTube badge, progress bar, or player chrome.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
