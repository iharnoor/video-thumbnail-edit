# Split Before/After Salary Bridge thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `split-salary-bridge` |
| Label | Split Before/After Salary Bridge |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Split Before/After Salary Bridge reference](reference.jpg)

`reference.jpg` is Maddy Zhang's YouTube thumbnail for ["Don't Become an AI Engineer in 2027 (Do This Instead)"](https://www.youtube.com/watch?v=LsBGATwMiL8), saved at 1280×720 from the same artwork as the feed still. It is a layout reference only: the face, the figures, and the icons are not Harnoor's to reuse. The feed still had a 10:37 duration badge; the saved reference has none. Generated thumbnails must never include that mark or any other player chrome.

## When it fits

Use when the video is a before-and-after jump, especially a pay or skill jump from one tool world to another. The two salary figures and the bridge arrow are the picture. Skip it for a video with no before and after.

Triggers: `split-salary-bridge`, Split Before/After Salary Bridge, salary bridge thumbnail, "$60K -> $450K" layout.

This is a different layout from viral format **Split Screen** (`split-screen`): Split Screen labels two eras. This one puts a giant before figure and after figure on a vertical split, joined by a curved arrow over the head.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Vertical 50/50 split. Left: dark code IDE. Right: light AI assistant UI. |
| Face | Centred, straddling the seam, smiling, chest-up. |
| Figures | Giant bright-yellow numbers with a black outline, one on each side. The reference reads "$60K" on the left and "$450K" on the right. |
| Bridge | A thick red curved arrow arching over the head from the left figure to the right figure. |
| Icons | One bold square icon under each figure. The reference uses Python on the left and Claude on the right. |
| Colour | Yellow figures, red arrow, dark left, light right. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

| Token | Value |
| --- | --- |
| Figures | Poppins Black, bright yellow about `#FFE600`, heavy black outline, display band 96–140 px |
| Arrow | Thick red curve, about `#FF0000` |
| Left field | Dark IDE |
| Right field | Light assistant UI |
| Icons | One square mark per side, from the video |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Smile - Black Puffer - Indoor.png` or `Talking - Blazer - Both Hands Raised.png`. Don't mirror. Never paste a face from `reference.jpg`.
- **Figures:** the real before and after numbers from his video, checked before they go on the image. Don't reuse "$60K" or "$450K" unless those are his figures.
- **Icons and screens:** the tools his video compares. Don't reuse the Python and Claude pair unless those are his examples.
- **Check:** both figures, the arrow, and his face should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Build a vertical 50/50 split: dark code on the left, light assistant UI on the right.
4. Place Harnoor centred on the seam, smiling, clear of the figures.
5. Set a giant yellow before figure on the left and after figure on the right, with black outlines.
6. Draw one thick red curved arrow over his head from the left figure to the right figure.
7. Put one square icon under each figure.
8. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
9. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
