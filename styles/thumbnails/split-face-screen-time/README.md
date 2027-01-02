# Split Face Screen Time thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Jan 2, 2027. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `split-face-screen-time` |
| Label | Split Face Screen Time |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Split Face Screen Time reference](reference.jpg)

`reference.jpg` is Sahil Bloom's YouTube thumbnail for ["Phone Addict? (Start this tonight)"](https://www.youtube.com/watch?v=B2IPxfoHwp8), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the Screen Time cards, and the 6h / 2h figures are not Harnoor's to reuse. The feed still had a 3:35 duration badge, a red progress bar, the YouTube title, and the channel row; the saved reference has none of that chrome. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video is a before-and-after habit or phone-use jump: one face split down the centre, a tired dark half with a high screen-time card, and a healthy light half with a lower screen-time card. Skip it for a salary jump, a two-era year split, or a calm explainer with no before and after.

Triggers: `split-face-screen-time`, Split Face Screen Time, split face screen time, Phone Addict thumbnail, 6h vs 2h.

This is a different layout from `split-salary-bridge`: that one puts giant yellow pay figures and a red bridge arrow over a smiling face. This one splits one face down the midline, dark tired on the left and light healthy on the right, with Screen Time cards. It is also different from viral format **Split Screen** (`split-screen`), which labels two eras.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Split | Hard vertical split near the centre. A thin bright seam sits about x 636, running the full height. Left is dark mode; right is light mode. |
| Left field | Near-black, about `#000000`, edge to the seam. |
| Right field | Soft white, about `#F2F1F7` at the top and `#FFFFFF` lower down, seam to the right edge. |
| Face | One chest-up portrait centred on the seam, about x 416–887 at eye height. Hair reaches the top of the frame. Shoulders fill the bottom. Eyes sit about 40% down. |
| Left face | Tired and desaturated, dull light, visible eye bags, serious closed mouth. |
| Right face | Same portrait, warm and healthy, brighter skin, slight smile. |
| Left card | Dark iOS Screen Time card behind the left half of the face. Grey "Screen Time" about x 77–279, y 87–109. Giant white "6h" about x 74–277, y 170–279. Dark bar chart with one blue bar about x 276–320, y 438–519. Weekday letters along the bottom of the chart. |
| Right card | Light iOS Screen Time card behind the right half of the face. Grey "Screen Time" about x 950–1213, y 87–109. Giant black "2h" about x 1007–1203, y 171–279. Light grey bars, a dotted avg line, and 8h / 4h / 0 labels on the right. |
| Colour | Black left, white right, one blue chart bar, grey labels. No second headline, no arrow, no logo lockup. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses Display figures and Label card titles. The figures are numbers, so they sit outside the six-word cap.

| Token | Value |
| --- | --- |
| Figures | Heavy sans, Display about 110–140 px. Left "6h" `#FFFFFF`. Right "2h" about `#111111`. |
| Card title | "Screen Time", Labels about 22–28 px, grey. Left about `#909395`. Right about `#6C6C6C`. |
| Left field | Near-black, about `#000000` |
| Right field | Soft white, about `#F2F1F7` to `#FFFFFF` |
| Accent | One blue chart bar, about `#003660`. This row replaces the shared Accent and Field colours. |
| Seam | Thin bright vertical line down the centre of the face |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/), on **both** halves. Start with one chest-up portrait such as `Serious - Balcony - Looking at Camera.jpg` or `Concerned - Black Puffer - Hand on Forehead.jpg`, split on the midline. Grade the left half tired and desaturated, with dull light. Grade the right half warm and healthy. Don't mirror. Never paste a face from `reference.jpg`. The Screen Time cards stay beside the face; type never crosses the eyes or mouth.
- **Cards:** drawn Screen Time cards in this layout, or a real screenshot from his video. Don't reuse the sample 6h and 2h figures unless those are his numbers.
- **Figures:** the real before and after screen-time numbers from his video, checked before they go on the image.
- **Check:** both figures, the dark/light split, and his face on both halves should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`, on both halves.
3. Build a hard vertical split: near-black on the left, soft white on the right, with a thin bright seam.
4. Place Harnoor chest-up on the seam. Left half tired and desaturated; right half warm and healthy.
5. Set a dark Screen Time card on the left with the high figure, dark bars, and one blue bar.
6. Set a light Screen Time card on the right with the low figure, light grey bars, and an avg line.
7. Keep every word off the eyes and mouth.
8. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
9. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
