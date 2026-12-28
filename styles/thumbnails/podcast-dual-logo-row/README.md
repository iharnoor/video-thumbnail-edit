# Two-Host Podcast + Logo Row + Red CTA Box thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `podcast-dual-logo-row` |
| Label | Two-Host Podcast + Logo Row + Red CTA Box |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Two-Host Podcast + Logo Row + Red CTA Box reference](reference.jpg)

`reference.jpg` is the Aman Manazir and Maddy Zhang YouTube thumbnail for ["ex-Google Senior Engineer: How to Get Hired So Fast It Feels Illegal"](https://www.youtube.com/watch?v=8LrPEDriEkc), saved at 1280×720 from the same artwork as the feed still. It is a layout reference only: the faces, the logos, and the line are not Harnoor's to reuse. The feed still had a 35:22 duration badge and a thin right-edge scrollbar; the saved reference has neither. Generated thumbnails must never include those marks or any other player chrome.

## When it fits

Use when the video is a two-person podcast or interview about getting hired, and the picture is both speakers, a row of company logos, and a short CTA. Skip it for a solo talking head or a three-person trio. For a podcast about a third person or company, consider [Podcast Trio Banner](../podcast-trio-banner/README.md) instead.

Triggers: `podcast-dual-logo-row`, Two-Host Podcast + Logo Row + Red CTA Box, two-host podcast thumbnail, "watch this" layout.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Warm studio, bookshelves, both speakers seated with broadcast mics. |
| Logos | A horizontal row of white rounded-square company tiles across the top, behind the heads. The reference shows Amazon, a partial tile, Netflix, Google, and Microsoft. |
| Faces | Two hosts, left and right, looking toward camera or each other. Eyes clear of the logo row and the headline. |
| Headline | Two-line lowercase white sans across the lower third. The final CTA sits in a bright red highlight box. The reference reads "if you have 0–3 yrs of experience, watch this!". |
| Colour | White type, red CTA box, warm room, white logo tiles. |
| Empty space | Keep the CTA readable. The saved reference has no duration badge in the bottom-right. |

## Typography and colour

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#FFFFFF`, lowercase, about 64–80 px so two lines fit |
| CTA box | Solid red, about `#FF0000`, white words inside |
| Logo tiles | White rounded squares, real marks, no captions |
| Room | Warm studio light |

The reference line is longer than the shared six-word limit. His generated line should stay short enough to read at 160 px, with the CTA in the red box.

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** Harnoor is the host, or one of the two speakers. Use his face from [harnoor-faces](../harnoor-faces/). Start with `Talking - Indoors - Hand Gesture and Glasses.png` or `Talking - Park - Black Jacket.png`. The other speaker is the real guest from the episode, and only if Harnoor has the right to use that photo. Don't mirror. Never paste either sample face from `reference.jpg`.
- **Logos:** the companies his episode is about. Don't reuse the reference logo row unless those are the episode's companies.
- **Line:** a new short CTA from the episode. Don't reuse "if you have 0–3 yrs of experience, watch this!".
- **Check:** both faces, the logo row, and the red CTA should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm Harnoor is one of the two speakers, with his face from `styles/thumbnails/harnoor-faces/`.
3. Set a warm two-host studio shot with broadcast mics.
4. Place a row of white rounded-square logo tiles across the top, behind the heads.
5. Set a two-line lowercase white headline across the lower third, with the CTA in a red highlight box.
6. Keep type off both faces.
7. Never add a duration badge, scrollbar, or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
