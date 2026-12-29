# Giant Word Behind Tired Creator thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 29, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `giant-word-behind-tired` |
| Label | Giant Word Behind Tired Creator |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Giant Word Behind Tired Creator reference](reference.jpg)

`reference.jpg` is Damini Tripathi's YouTube thumbnail for ["How I Manage My Multi-Crore Agency (RAW VLOG #1) 🔥"](https://www.youtube.com/watch?v=1kif-h0dMF8), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the room, and the word are not Harnoor's to reuse. The feed still had a 17:10 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video is a raw, tired, or behind-the-scenes take: one giant word behind a creator leaning on a desk, hand on head, in a warm room. Skip it for a peeling icon, a ranking, or a bright tutorial with no fatigue beat.

Triggers: `giant-word-behind-tired`, Giant Word Behind Tired Creator, RAW thumbnail, giant yellow word, tired creator at desk.

This is a different layout from `peeling-app-icon-reveal`: that one puts a giant word behind a peeling app icon. This one puts one giant word behind a tired creator at a desk, with no icon and no marker notes.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Warm home-office photo, about `#C4A882` on the wood and `#3A4A3A` in the chair. Soft, lived-in, not a studio sweep. |
| Headline | One giant bold yellow uppercase word behind the creator, Display 140–150 px, spanning nearly edge to edge. The reference reads "RAW", about `#F5D000`. The word sits behind the head, never across the eyes or mouth. |
| Face | Tired creator leaning on a white desk, hand on forehead, about the lower two-thirds of the frame. Eyes clear of the word. |
| Desk | White desk along the bottom edge, with the arms resting on it. |
| Colour | Yellow word, warm room, white desk. No second headline, no pill, no icon. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display word at the top of that band, spanning nearly the full width so it still reads behind the head at 160 px.

| Token | Value |
| --- | --- |
| Headline | Poppins Black, about `#F5D000`, uppercase, Display 140–150 px, one word |
| Field | Warm home-office photo |
| Desk | White, along the bottom |
| Accent | One yellow word. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Concerned - Black Puffer - Hand on Forehead.jpg` or `Concerned - Office - Mint Polo and Hand on Forehead.png`. Don't mirror. Never paste a face from `reference.jpg`. Place him leaning on the desk, hand on head. The giant word stays behind him, never across his eyes or mouth.
- **Room:** a real warm room or a still from his video. Don't reuse the sample office.
- **Line:** one new word from his video. Don't reuse "RAW".
- **Check:** the word and his tired expression should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a warm home-office field.
4. Place one giant yellow word behind him, clear of his eyes and mouth.
5. Place Harnoor leaning on the desk, hand on head.
6. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
7. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
