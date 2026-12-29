# You're Using It Wrong + App Tiles + Laptop thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `using-it-wrong-app-tiles` |
| Label | You're Using It Wrong + App Tiles + Laptop |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![You're Using It Wrong + App Tiles + Laptop reference](reference.jpg)

`reference.jpg` is Olga Loiek's YouTube thumbnail for ["WHY SOME PEOPLE GET SMARTER WITH AI (and most get dumber)"](https://www.youtube.com/watch?v=Kj7BBIP_6_k), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the icons and the line are not Harnoor's to reuse. The feed still had a 13:42 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video tells viewers they are using a familiar set of tools the wrong way, and then shows the better way. The tools have to be recognisable from their icons. Skip it for a single-tool review, a news story, or a tool list with no correction in it.

Triggers: `using-it-wrong-app-tiles`, You're Using It Wrong + App Tiles + Laptop, you're using ai wrong thumbnail, using it wrong, labelled app tiles.

This is a different layout from `overwhelmed-floating-icons`: that one has a tired creator under an arc of unlabelled icons on a light field. This one has a deadpan creator on the left, labelled tiles at the edges and a laptop. Use `feels-illegal-dual-icons` for a two-tool build.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | A real room, heavily blurred, in warm grey. |
| Face | Large, on the left. The head runs from about y 42, with the hair at about x 190–560 and the body at x 80–670. Deadpan, front-on, eyes on the camera. |
| Headline, line 1 | Light italic lead-in, x 505–1062, y 57–135 including descenders. "you're using AI" on the reference. |
| Headline, line 2 | One heavy lowercase punch word at the same width, x 503–1055, y 135–287 including the descender. "wrong" on the reference. |
| Laptop | One silver laptop, tilted anticlockwise, about x 555–1035, y 288–680, partly behind the shoulder. The reference shows a full calendar. |
| App tiles | Four rounded tiles, each about 200 px, tilted, with the app name under its mark and a soft white glow. One at the top left behind the hair, x 30–243, y 30–250. Three down the right: x 1067–1262, y 22–222; x 1034–1235, y 260–460; x 1028–1217, y 503–694. App names don't count toward the six words. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. YouTube's duration badge lands there. |

## Typography and colour

Type sizes sit in the skill's shared bands unless this table says otherwise: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px.

| Token | Value |
| --- | --- |
| Line 1 | Inter Light Italic, white, about 90 px font size, just above the Secondary band on purpose. The Inter in `fonts/` has no italic, so install the italic file or use it upright. |
| Line 2 | Inter ExtraBold, lowercase, white, tight tracking, about 200 px font size. This is larger than the shared Display band on purpose. |
| Shadow | Faint and soft behind both lines, so they hold against the blurred room |
| Field | The blurred real room. This row replaces the shared Field colour. |
| Accent | None in the type. The colour comes from the tiles' own brand marks. This row replaces the shared Accent colour. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/), on the left. Start with `Neutral - Leather Jacket 04.png` or `Serious - Balcony - Looking at Camera.jpg`. Never generate or change his expression. Don't mirror. Never paste a face from `reference.jpg`.
- **Tiles:** the real, current marks and names of tools his video covers, unaltered. Four at most.
- **Screen:** a real screen from his video, with private details removed.
- **Line:** a new lead-in and punch word from his video. Don't reuse "you're using AI wrong".
- **Check:** the punch word, his expression and the tile marks should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set his own room as the background, heavily blurred.
4. Place Harnoor on the left, large, deadpan and front-on.
5. Set the light italic lead-in, then the heavy lowercase punch word under it at the same width.
6. Place one tilted laptop with a real screen behind his shoulder.
7. Add up to four labelled app tiles. Move the lowest right tile up or left of the reference position, because the reference puts it under the duration badge.
8. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
9. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
