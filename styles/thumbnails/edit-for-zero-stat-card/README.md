# Edit For Zero + Stat Card thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 29, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `edit-for-zero-stat-card` |
| Label | Edit For Zero + Stat Card |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Edit For Zero + Stat Card reference](reference.jpg)

`reference.jpg` is Jad M.H's YouTube thumbnail for ["How to Make Money Clipping GTA 6 Videos (Turned Into A Free Skill)"](https://www.youtube.com/watch?v=5-SDYLlGZFw), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the app icons, the views card, and the line are not Harnoor's to reuse. The feed still had a rounded card and title text below; the saved reference is the artwork only. Generated thumbnails must never include a duration badge or other player chrome.

## When it fits

Use when the video is a free-tool or $0 edit hook: a bold headline with the price in a yellow highlight, a short app-icon equation, a dark views or result card, and the creator pointing at that card. Skip it for a calm studio statement, a ranking, or a video with no free-versus-paid beat.

Triggers: `edit-for-zero-stat-card`, Edit For Zero + Stat Card, edit for zero, $0 highlight thumbnail, views stat card.

This is a different layout from `start-using-this-logo-chain`: that one is a dotted chain ending on a rising chart. This one is a headline, a crossed-out paid tool plus two free tools, and a dark result card.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Light speckled off-white field, about `#F4F1EC`. No room furniture. |
| Face | Creator on the left, about the left 40% of the frame, chest-up, pointing right at the stat card. Eyes clear of the headline. |
| Headline | Bold black uppercase sans across the top-right, about 96–120 px. The reference reads "EDIT FOR $0", with `$0` in a yellow rounded highlight, about `#FFE14A`. |
| Equation | Three rounded app icons in a row under the headline, joined by black plus signs. The first icon is a paid tool crossed out with a thick red X. The reference uses a crossed-out editor, a GTA VI tile, and the YouTube icon. |
| Stat card | Dark rounded card under the equation, about `#1A1A1A`. Small white "Views", a large white number, a green up arrow, and a smaller white comparison line. The reference reads 876.5K and "25.5K more than usual". |
| Arrow | One thick black hand-drawn curved arrow from the headline down to the stat card. |
| Colour | Black headline, yellow price highlight, red X, dark card, green arrow, light field. No second headline. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display headline and a Secondary number on the card.

| Token | Value |
| --- | --- |
| Headline | Poppins ExtraBold or Black, `#111111`, Display 96–120 px, uppercase |
| Price highlight | Yellow rounded box, about `#FFE14A`, black `$0` |
| Stat number | Poppins ExtraBold, `#FFFFFF`, about 64–80 px |
| Card labels | White, Labels 18–28 px |
| Field | Light speckled off-white, about `#F4F1EC` |
| Accent | Yellow price highlight plus the green up arrow. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Talking - Indoors - Hand Gesture and Glasses.png` or `Smile - Black Puffer - Indoor.png`. Don't mirror. Never paste a face from `reference.jpg`. Place him on the left, pointing at the card. The headline stays above and to the right of his eyes and mouth.
- **Equation:** the real tools from his video. Cross out the paid one only if the video actually replaces it. Don't reuse GTA VI or YouTube unless those are his examples.
- **Card:** a real number from his video, or leave the card off if he has no figure. Don't reuse 876.5K.
- **Line:** a new 2–4 word line from his video, with the price or punch word in the yellow highlight. Don't reuse "EDIT FOR $0".
- **Check:** the line, the icons, the card, and his point should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a light speckled off-white field.
4. Place Harnoor on the left, pointing right at the stat card.
5. Set a bold black uppercase headline with the punch word in a yellow highlight.
6. Run the three-icon equation, with a red X on the paid tool if the video replaces it.
7. Place the dark result card and point one curved black arrow at it.
8. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
9. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
