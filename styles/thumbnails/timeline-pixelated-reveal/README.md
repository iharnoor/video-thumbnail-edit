# Timeline + Pixelated Reveal + Shocked Face thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `timeline-pixelated-reveal` |
| Label | Timeline + Pixelated Reveal + Shocked Face |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Timeline + Pixelated Reveal + Shocked Face reference](reference.jpg)

`reference.jpg` is Theo - t3.gg's YouTube thumbnail for ["This Might Change Computers Forever"](https://www.youtube.com/watch?v=UJMrCTgJi0I), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the icons and the line are not Harnoor's to reuse. The feed still had a 25:09 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video presents something new as the next step after two things the viewer already recognises. The hidden third icon is the hook. Skip it when there is no real history to show, or when the new thing is already named in the title.

Triggers: `timeline-pixelated-reveal`, Timeline + Pixelated Reveal + Shocked Face, timeline thumbnail, pixelated reveal, blurred icon timeline, then and now icons.

This is a different layout from `mystery-object`: that one hides a single object. This one gives the hidden object a place in time.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Plain white, `#FFFFFF`. |
| Face | Cut-out on the right, large. Hair touches the top edge and the head starts at about x 845. Head turned toward the timeline, mouth open, eyes wide. |
| Timeline | Thick near-black line at about y 478–490, running from the left edge to x 700, with a tick above it at each date: about x 122, 391 and 694. |
| Icons | Sitting above the ticks and growing left to right: about 150×125 px, 172×172 px and 285×280 px. |
| Pixelated icon | The newest and largest, in blocks of about 14 px, so its colour reads but its identity does not. |
| Years | Black heavy numerals under the ticks, y 518–577, about 59 px tall. "1980", "2017" and "2026" on the reference. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. YouTube's duration badge lands there. |

## Typography and colour

Type sizes sit in the skill's shared bands unless this table says otherwise: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px.

| Token | Value |
| --- | --- |
| Years | Poppins Black (in `fonts/`) or Montserrat Black, about `#1A1A1C`, Secondary 56–80 px |
| Headline | None. The icons carry the hook. |
| Timeline | About `#1A1A1C`, 12 px thick |
| Field | White, `#FFFFFF` |
| Accent | The pixelated icon, cyan to deep blue on the reference. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/), on the right. Start with `Shocked - Leather Jacket 04 - Cutout.png`. Never generate or change his expression. Don't mirror. Never paste a face from `reference.jpg`.
- **Icons:** three real things from his video, in date order. Pixelate the real new icon; never invent one.
- **Years:** check every date before using it. Don't copy the years from the reference.
- **Check:** the three icons, the years and his expression should read at 160 px wide, and the last icon should still be unrecognisable at full size.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a plain white field.
4. Place a cut-out of Harnoor on the right, large.
5. Draw the timeline with three ticks, then set the checked years under them.
6. Place the three icons above the ticks, growing left to right.
7. Pixelate only the newest icon.
8. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
9. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
