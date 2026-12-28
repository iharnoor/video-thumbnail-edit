# Dual-Portrait Center Statement + Brand Credibility thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `dual-portrait-center-statement` |
| Label | Dual-Portrait Center Statement + Brand Credibility |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Dual-Portrait Center Statement + Brand Credibility reference](reference.jpg)

`reference.jpg` is Vaibhav Sisinty's YouTube thumbnail for ["Prompt Engineering Is Dead: How SpaceX Engineers Use AI Now (5 Rules, No Code)"](https://www.youtube.com/watch?v=eXatkJ2p0k8), cropped from a feed still to the artwork and scaled to 1280×720. It is a layout reference only: the faces, the line, the SpaceX mark, and the guest credit are not Harnoor's to reuse. The feed still had a 27:14 duration badge; it was painted out of this reference. Generated thumbnails must never include that mark or any other player chrome.

## When it fits

Use when the video is an interview or a two-person episode and the hook is one blunt two-line claim, with the guest's company or role as the credibility mark. The two faces frame the statement. Skip it for a solo tutorial, a ranking, a chart, or a video with no guest.

Triggers: `dual-portrait-center-statement`, Dual-Portrait Center Statement + Brand Credibility, dual portrait thumbnail, interview thumbnail, "Prompting is dead" layout.

This is a different layout from **Podcast Trio Banner** (`podcast-trio-banner`): that one adds a third subject and a stacked question banner. This one is two tight portraits with the statement, a brand mark, and the guest credit in the centre column.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Near-black field, about `#141416` at the edges and `#0B090C` behind the centre, edge to edge. A faint halftone dot grid glows behind the centre column. A large, quiet dark-grey brand emblem sits as a watermark behind the top of the headline. |
| Host | Tight close-up on the left edge, cropped by the frame, about the left third. Surprised or reacting expression, gaze toward the headline and the guest. The reference host fills roughly x 0–420, hair to the bottom edge. |
| Guest | Tight close-up on the right edge, cropped by the frame, about the right third. Calm, confident expression, looking at camera. The reference guest fills roughly x 860–1280. |
| Headline | Centred in the column between the faces. Two stacked lines of bold white sans. Top line about 110–140 px. Second line the same weight, white, inside a solid bright red box, about x 384–901, y 287–421, with roughly 16–20 px of padding. The reference reads "Prompting" over "is dead". |
| Brand | One clean white company wordmark, centred under the red box, about y 450–520. The reference reads "SPACEX". Use the real company from the video, or leave the mark off. |
| Credit | Guest name and title, centred at the bottom of the column, in white. Name bold, about 40–48 px. Title smaller, about 22–28 px. The reference reads "Lauren Tan" over "Principal Engineer, SpaceXAI". |
| Colour | White type, one red highlight box, dark field. No second headline, no pill, no arrow. |
| Empty space | Keep the bottom-right 200×80 clear of crucial type. The saved reference has no duration badge there. The guest's shoulder may occupy that corner, as in the reference. |

## Typography and colour

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#FFFFFF`, 110–140 px (display band 96–150) |
| Highlight | Solid red box. The reference red is about `#C53127`. On his thumbnail use the shared tomato accent `#FF5D4A` unless he asks to match the reference. White ink on the box. |
| Wordmark | White brand mark, secondary scale, centred. Not a second headline. |
| Guest name | Poppins ExtraBold, `#FFFFFF`, about 40–48 px (labels to secondary) |
| Guest title | Poppins, `#FFFFFF`, about 22–28 px (labels band 14–36) |
| Field | Near-black about `#0E0E0E` / `#141416` |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from styles/thumbnails/harnoor-faces/, never the sample creator's face from a reference still. On this layout he is the reacting host on the left, and the interview guest is on the right.

- **Host:** Harnoor's own face, on the left, as the reacting host. Start with `Studio, surprised` or `Mint, surprised` from [harnoor-faces](../harnoor-faces/). Don't mirror. Never paste the host from `reference.jpg`.
- **Guest:** the real interview guest on the right, from a photo he has the right to use. Never paste the sample guest from `reference.jpg`.
- **Line:** a new 2–4 word two-line statement from his video. Don't reuse "Prompting is dead".
- **Brand and credit:** the real company mark and the real guest's name and title. Don't reuse the SpaceX mark or "Lauren Tan" unless the video is actually about them.
- **Check:** both faces, the two-line statement, and the guest name should read at 160 px wide. Words never cross either face's eyes or mouth.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the left face is Harnoor's, from `styles/thumbnails/harnoor-faces/`, and the right face is the real guest.
3. Set a near-black field with a faint centre halftone and a quiet brand watermark behind the headline.
4. Place Harnoor tight on the left, reacting toward the centre, and the guest tight on the right.
5. Stack the two-line white headline in the centre column, with the second line in the red highlight box.
6. Centre the real company wordmark under the box, then the guest name and title.
7. Leave crucial type out of the bottom-right 200×80. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
