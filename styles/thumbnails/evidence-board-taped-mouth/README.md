# Evidence Board + Taped Mouth Word thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `evidence-board-taped-mouth` |
| Label | Evidence Board + Taped Mouth Word |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Evidence Board + Taped Mouth Word reference](reference.jpg)

`reference.jpg` is Theo - t3.gg's YouTube thumbnail for ["The Case Against SSH"](https://www.youtube.com/watch?v=iG5mGnMM0zc), as it appeared in Harnoor's feed on Dec 28, 2026. YouTube's public still for that video is a different thumbnail (a white terminal reading "SSH SUCKS"), so this one is upscaled from the feed screenshot. The crop leaves out the progress bar, and the 22:00 badge and rounded corners are patched, so the bottom-right corner is not original artwork. It is a layout reference only: the face, the board and the word are not Harnoor's to reuse. Generated thumbnails must never include a badge, a progress bar or any other player chrome.

## When it fits

Use when the video argues against one tool, protocol or company, or says something people aren't supposed to say. The subject's name has to fit on the tape: one word, about three to six letters. Skip it for a tutorial, a positive review, or a hook that needs a full sentence.

Triggers: `evidence-board-taped-mouth`, Evidence Board + Taped Mouth Word, evidence board thumbnail, taped mouth thumbnail, detective board, case against.

This is a different layout from `corkboard-pinned-sign`: that one puts the headline on a paper sign beside the face. This one puts one word on the tape, and the board is only background.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Brown corkboard almost covered by crumpled white papers and strips of newsprint, slightly darker toward the edges. |
| Face | Centred, tight, front-on. Hair touches the top edge, the head spans about x 380–930, and the eyes sit at about y 335. Raised, pinched brows, eyes on the camera. |
| Tape | One strip of black duct tape with torn ends over the mouth, about 300×140 px at x 513–812, y 474–612. Wrinkles and a soft sheen follow the face. Fits three or four letters. For five or six, set the word at 96 px and widen the strip to about 360 px, still centred on the mouth and below the nose. Keep at least 25 px of tape on each side of the word. |
| Headline | One white condensed caps word on the tape, about 105 px tall. "SSH" on the reference. |
| Papers | Six to eight pinned sheets with one thick black line icon each: cursor, @, cloud upload, download, globe, envelope, gear, 404 window. |
| Labels | Two or three yellow sticky notes and a few black marker captions, such as "COOKIE TRAIL" and "VPN". At most four labels, one or two words each. They are texture and don't count toward the six words. |
| String | Thin red string between push pins, running behind the head and never over the face. |
| Wardrobe | Plain white shirt with a dark strap, so the black tape is the strongest contrast. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. YouTube's duration badge lands there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. The tape word is the only Display text.

| Token | Value |
| --- | --- |
| Headline | Anton or a similar heavy condensed sans (not in `fonts/`, so install one first), `#FFFFFF`, Display 96–120 px, caps, one word |
| Tape | Black duct tape, about `#1A1A1A`, torn ends |
| Labels | Handwritten marker caps, black, 24–36 px |
| Field | Cork brown, about `#6B4423`, under white and newsprint papers |
| Accent | Red string, about `#B3202A`, and yellow sticky notes, about `#F2C62E`. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/), centred. Start with `Concerned - Leather Jacket 03.png` or `Serious - Balcony - Looking at Camera.jpg`, and ask him for a new photo if no front-facing one fits. Never generate or change his expression. Don't mirror. Never paste a face from `reference.jpg`.
- **Tape:** a separate layer over his real photo. This layout is the one exception to the rule that type never crosses the mouth. The tape stays below the nose, and nothing covers his eyes.
- **Board:** icons and notes from his own video's story. Don't copy Theo's notes. Any claim written on the board has to be true and in the video.
- **Word:** the name of the thing his video argues against. Don't reuse "SSH" unless that is the topic.
- **Check:** the tape word and his eyes should read at 160 px wide. The board only has to read as an evidence board.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`, with a real worried or serious expression.
3. Build the corkboard with papers, line icons, sticky notes, pins and red string.
4. Darken or soften the board slightly so the face stands out.
5. Place Harnoor centred and tight, eyes near y 335.
6. Lay the black tape over his mouth as its own layer, below the nose.
7. Set one white condensed caps word on the tape.
8. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
9. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
