# Split Serif thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 28, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

![Split Serif reference](reference.jpg)

`reference.jpg` is the `@claude` (Anthropic) YouTube thumbnail for ["Why is AI moving so fast?"](https://www.youtube.com/@claude), cropped to the artwork and scaled to 1280×720. It is a layout reference only: the face, the line and the photo are not Harnoor's to reuse. The 4:03 badge comes from YouTube.

## When it fits

A calm explainer or a "why" question, where the speaker is the picture and the line is a short editorial question. It suits a studio talking-head more than a chart, a ranking, a product demo or a loud claim.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | A split complementary studio. Deep teal-blue on the left, about `#2A4F63`. Warm mustard-ochre wall and soft window light on the right, about `#A4845B`. The architectural edge sits behind the head, around x 860. Warm dark furniture in the foreground gives depth. |
| Face | Centred, mid-chest up, eye-level, about 40% of the width. Hair starts near y 56. Hands and a small gesture stay in frame at the bottom. Looking into the lens, mid-sentence, never shocked. |
| Line | One question, 6 words at most, split across the head. Left stack is right-aligned toward the hair: "Why is" then "AI". Right stack is left-aligned: "moving" then "so fast?". White editorial serif, about 96–110 px, cap height about 71 px. Left block around x 175–486, y 143–331. Right block around x 790–1159, y 260–416. |
| Depth | A letter may tuck behind the hair or a shoulder. Words never cross the eyes or the mouth. |
| Colour | White type only. No accent pill, no outline, no arrow, no emoji, no second headline. |
| Empty space | Keep the bottom-right 200×80 clear for the duration badge. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Talking - Blazer - Both Hands Raised.png` or `Talking - Indoors - Hand Gesture and Glasses.png`. Studio stills such as `Raised Brow - Beige Shirt - Studio.png` work when the gesture is already in the photo. Don't mirror the photo.
- **Backdrop:** build the split studio behind him, or grade a real room toward teal on one side and warm ochre on the other. Keep the light warm on the face.
- **Type:** Playfair Display (`fonts/playfairdisplay/PlayfairDisplay[wght].ttf`) at a high weight, white, sentence case. Instrument Serif is the fallback. No Poppins, no outline, no drop-shadow shout.
- **Line:** a new question from his own video that the video backs up. Don't reuse "Why is AI moving so fast?"
- **Check:** both stacks and his expression should all read at 160 px wide.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
