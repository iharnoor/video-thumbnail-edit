# Held Phone Face Screen + Price thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 29, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `held-phone-face-screen-price` |
| Label | Held Phone Face Screen + Price |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Held Phone Face Screen + Price reference](reference.jpg)

`reference.jpg` is the Nothing and Carl Pei YouTube thumbnail for ["Nothing CEO Reviews iPhone Duo"](https://www.youtube.com/watch?v=LbeQAMkuVd0), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the phone, and the line are not Harnoor's to reuse. The feed still had a 9:02 duration badge, the YouTube title, and the channel row; the saved reference has none of that chrome. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video is a skeptical price or product take: two hands hold an open foldable toward the camera, the left half is the back of the phone, the right half is a screen with a deadpan face, and a black banner across the top carries a short white lead-in plus a red price. Skip it for a laptop demo, a ranking, or a calm explainer.

Triggers: `held-phone-face-screen-price`, Held Phone Face Screen + Price, held phone thumbnail, face on the phone screen, it's like $2000.

This is a different layout from `held-icon-purple-pill`: that one is a smiling creator holding a 3D app icon, with a purple pill. This one is a foldable held open, with the face inside the right-hand screen and a price on a black banner.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Soft white radial field, about `#F6F6F6` at the centre and `#E2E2E2` at the edges, edge to edge. |
| Hands | Two hands hold the open phone from the left and right, cut off by the frame. Fingers wrap the outer edges. |
| Phone | One open foldable, landscape, about x 250–1010, y 160–700. A centre hinge sits near x 640. |
| Back | Left half is the white back, with a camera bump in the upper left of that half and a faint logo in the centre. |
| Screen | Right half is the inner screen. A deadpan, skeptical face fills it, chest-up, looking slightly off camera, like a video call. A small camera hole sits in the top-right of the screen. |
| Banner | Black bar, about `#151515`, from about x 127–1153, y 18–139. It overlaps the top of the hands and the phone. |
| Headline | One line on the banner. White heavy sans "IT'S LIKE", then red "$2000...". White starts about x 161, y 37. Red runs about x 654–1015, y 28–124. |
| Colour | White and red type, black banner, white phone, light field. No second headline, no arrow, no logo lockup. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses one Display headline.

| Token | Value |
| --- | --- |
| Lead-in | Poppins ExtraBold or Black, `#FFFFFF`, Display 96–110 px, uppercase |
| Price | Poppins ExtraBold or Black, about `#FB0201`, Display 96–110 px |
| Banner | Black, about `#151515` |
| Field | Soft white radial, about `#F6F6F6` to `#E2E2E2` |
| Accent | One red price, about `#FB0201`. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Skeptical - Beige Shirt - Studio.png`, cropped chest-up so the face fills the right-hand screen. Don't mirror. Never paste a face from `reference.jpg`. The banner stays above the phone; it never crosses the eyes or mouth on the screen.
- **Phone:** the real product from his video, held open toward the camera. Don't reuse the sample foldable or its logo unless that is the product in the video.
- **Line:** a new short lead-in plus the price or number from his video, 6 words at most besides the number. Don't reuse "IT'S LIKE $2000...".
- **Check:** the banner, the held phone, and the face on the screen should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a soft white radial field.
4. Place two hands holding an open foldable toward the camera. Left half is the back; right half is the screen.
5. Put Harnoor's skeptical, deadpan face on the screen, chest-up, clear of the banner.
6. Set the black banner across the top, with a white lead-in and a red price.
7. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
