# Floating UI Cards + Top Serif thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `floating-ui-cards-serif` |
| Label | Floating UI Cards + Top Serif |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Floating UI Cards + Top Serif reference](reference.jpg)

`reference.jpg` is Ali Abdaal's YouTube thumbnail for ["Achieving Your Goals Is Hard Until You Build Systems Like This"](https://www.youtube.com/watch?v=rge7ggFAO88), cropped from a feed still to the artwork and scaled to 1280×720. It is a layout reference only: the face, the cards and the line are not Harnoor's to reuse. The 18:11 badge comes from YouTube.

The feed still had a YouTube **New** pill over the B in "Boring". The badge was painted out, but the top half of that B is still missing in `reference.jpg`. Copy the layout, not the damaged letter. Generated thumbnails must never include a New pill, a progress bar, or any other player chrome.

## When it fits

Use when the video's proof is a simple system the viewer can see: a checklist, a tracker, a habit grid, a 30- or 90-day plan. The two cards are the evidence. Skip it for news, a ranking, or a video with no UI to show.

Triggers: `floating-ui-cards-serif`, Floating UI Cards + Top Serif, floating cards, goals tracker thumbnail, "Boring, but it works" layout.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Dark moody studio, teal-grey, about `#2C3A3C`, with a soft practical lamp on the right. |
| Headline | Full-width white serif across the top, about 96–110 px, sentence case. Every word is white. One key word sits on a tomato-red bar, about `#CD3E44`, behind its lower part. The reference reads "Boring, but it works", with the bar behind "works" at about x 867–1253, y 94–144. Headline band about y 24–146. |
| Face | Centred, chest-up, under the headline. Eyes clear of the type. Looking into the lens, calm, never shocked. |
| Cards | Two tilted floating UI proof cards. Left: a checklist card, about x 70–430, y 250–560, slight counter-clockwise tilt. Right: a tracker grid, about x 850–1210, y 250–560, slight clockwise tilt. White cards, rounded corners, soft shadow. |
| Colour | White serif, one red bar behind the key word, white cards, green tracker marks. No second headline. |
| Empty space | Keep the bottom-right 200×80 clear for the duration badge. The right card sits above that keep-out. |

## Typography and colour

| Token | Value |
| --- | --- |
| Headline | Playfair Display, white `#FFFFFF`, 96–110 px |
| Key word | Same white serif, on a tomato bar about `#CD3E44` |
| Card titles | Poppins ExtraBold, `#1A1A1A`, 28–36 px |
| Card body | Poppins, `#333333`, 18–24 px |
| Tracker | Green about `#3DDC6A` on white |
| Field | Dark studio about `#243436` |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Talking - Indoors - Hand Gesture and Glasses.png` or `Serious - Claude Code - Glasses and Black Tee.png`. Don't mirror. Never paste the sample creator's face from `reference.jpg`.
- **Cards:** build UI from his own video. A real checklist and a real tracker from the lesson. Don't reuse "Goals / Work / Health / Family" or "90 days" unless that is his example.
- **Line:** a new serif line from his video, 6 words at most, with a red bar behind the key word. Don't reuse "boring, but it works".
- **Chrome:** no New badge, no phone status bar copied from someone else's mock if it adds clutter. A quiet time on a card is optional.
- **Check:** the headline, both cards, and his expression should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a dark studio field and a full-width white serif headline, with a red bar behind the key word.
4. Place him centred under the headline, eyes and mouth clear.
5. Float two tilted proof cards from his video, one on each side.
6. Leave the bottom-right 200×80 clear. Never add a New pill or other YouTube UI.
7. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
