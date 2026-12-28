# Overwhelmed Creator + Floating Icons thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `overwhelmed-floating-icons` |
| Label | Overwhelmed Creator + Floating Icons |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Overwhelmed Creator + Floating Icons reference](reference.jpg)

`reference.jpg` is Tina Huang's YouTube thumbnail for ["Here's the AI Roadmap You Actually Need"](https://www.youtube.com/watch?v=mn0agTT8lG8), cropped from a feed still to the artwork and scaled to 1280×720. It is a layout reference only: the face, the icons, the keyboard and the line are not Harnoor's to reuse. The feed still had an "Earns commission" pill and a 25:32 duration badge; both were painted out of this reference. Generated thumbnails must never include those badges or any other player chrome.

## When it fits

Use when the video is about tool fatigue, random learning, or too many AI apps, and the hook is an exhausted creator plus a short roadmap or method. Skip it for news, a ranking, a calm studio statement, or a chart.

Triggers: `overwhelmed-floating-icons`, Overwhelmed Creator + Floating Icons, floating icons, exhausted creator, "Stop Learning AI Randomly" layout.

This is a different layout from viral format **Overwhelm** (`overwhelm`): Overwhelm piles overlapping windows around a centred face. This one uses a reclining creator, one tactile prop, and an arc of floating app icons.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Clean bright white / light-gray field, about `#E2E7EA` at the top and `#E4E9ED` on the left, edge to edge. Soft studio light, no room clutter. |
| Headline | Full-width bold dark sans across the top, about 96–120 px, title case. Dark ink about `#282C2F`. The reference reads "Stop Learning AI Randomly", about x 56–1249, y 22–159. |
| Accent | One red underline under the punch phrase, about `#C13C33`, y 115–122. The reference underlines "AI Randomly", about x 698–1198. The stroke is not a highlight block. |
| Face | Creator reclining across the lower two-thirds, head resting on a tactile prop in the foreground, looking into the lens, tired rather than shocked. Eyes and mouth stay clear of the headline. |
| Prop | One physical object under the head. The reference uses a mechanical keyboard, about the lower-left foreground. |
| Icons | An arc of 5 tilted glossy 3D app/tool icons orbiting behind the head. Soft shadow, slight rotation, no labels. The reference shows ChatGPT, Gemini, a purple tool mark, Cursor and Claude. |
| Colour | Dark headline, one red underline, light field, colourful icons. No second headline, no pill, no logo lockup. |
| Empty space | Keep the bottom-right 200×80 clear. The saved reference has no duration badge there. |

## Typography and colour

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#282C2F`, 96–120 px |
| Underline | Tomato about `#C13C33`, one stroke under the punch phrase |
| Field | Light gray about `#E2E7EA` / `#E4E9ED` |
| Icons | Glossy 3D app marks from his video, tilted, with a soft shadow |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Concerned - Office - Mint Polo and Hand on Forehead.png` or `Concerned - Black Puffer - Hand on Forehead.jpg`. Don't mirror. Never paste the sample creator's face from `reference.jpg`. If no reclining photo exists, place a tired cutout in the same lower-centre band, head toward the prop, at the photo's native aspect.
- **Icons:** use the tools his video actually names. Don't reuse Tina Huang's five marks unless those are his tools.
- **Prop:** one object from his video (keyboard, laptop, notebook). Don't copy her keyboard unless that is his example.
- **Line:** a new 4–6 word line from his video, with a red underline under the punch phrase. Don't reuse "Stop Learning AI Randomly".
- **Check:** the headline, his expression, and the icon arc should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a clean light field and a full-width dark sans headline, with a red underline under the punch phrase.
4. Place him reclining or tired in the lower two-thirds, head on one tactile prop, eyes and mouth clear of the type.
5. Float 5 tilted glossy icons from his video in an arc behind the head.
6. Leave the bottom-right 200×80 clear. Never add a commission pill, duration badge, or other YouTube UI.
7. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
