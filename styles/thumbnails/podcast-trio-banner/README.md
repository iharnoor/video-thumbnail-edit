# Podcast Trio Banner thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference in his Notion inspiration folder (moved into this repo Dec 27, 2026). No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `podcast-trio-banner` |
| Label | Podcast Trio Banner |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Podcast Trio Banner reference](reference.jpg)

`reference.jpg` is a third-party YouTube podcast thumbnail saved as layout inspiration (1280×720). The creator and video weren't given, so add the credit when known. It is a layout reference only: the faces, the microphones, and the line are not Harnoor's to reuse.

## When it fits

Use for a two-person podcast or interview episode focused on a third person, company, or controversial departure ("why they left", "what happened with X"). Skip it for solo tutorials, clean studio explainers, or chart-driven videos.

Triggers: `podcast-trio-banner`, Podcast Trio Banner, podcast trio, stacked banner question, yellow and navy podcast thumbnail.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Bright textured yellow flanks (`#FEC504`–`#FFC801`) cut inward at slight angles around a deep maroon top-centre wedge (`#4A0108`–`#79000F`) above a soft grey photo backdrop behind the centre subject. |
| Foreground faces | Host on the left third and guest on the right third, chest-up, slightly angled toward each other, each with a dark broadcast microphone rising from the bottom foreground. |
| Centre subject | Third person (the subject being discussed) framed lower-centre between the two hosts, beneath the headline banner. |
| Headline | Two stacked bold uppercase sans banners centred across the top. Line 1 sits in a bright yellow box (`#FED501`, about x 385–862, y 29–130) with deep navy type (about `#23377B`). Line 2 sits wider below it in a deep navy box (about `#23377B`, about x 285–945, y 131–234) with bright yellow type (`#FED501`) and a subtle dark drop shadow. 3 to 5 words total. |
| Colour | High-contrast yellow and deep navy banners on a yellow/maroon split backdrop. No extra badges, arrows, or pills. |
| Empty space | Keep the headline clear of the hosts' eyes and keep the bottom-right 200×80 clear of crucial detail for the duration badge. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Faces:** Harnoor as the host from [harnoor-faces](../harnoor-faces/) (if using a frame from the podcast, save the approved frame into `styles/thumbnails/harnoor-faces/` first), paired with the real guest on the opposite side and the real subject of the conversation in the centre. Never paste faces from `reference.jpg`.
- **Type:** Poppins ExtraBold or Black in all caps, alternating yellow-on-navy and navy-on-yellow banner boxes.
- **Line:** a short 3–5 word question from the actual episode. Don't reuse "WHY I LEFT LALLANTOP?".
- **Check:** all three faces and both banner lines read cleanly at 160 px wide.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
