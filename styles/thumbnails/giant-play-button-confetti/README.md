# Giant Play Button + Confetti thumbnail (for consideration)

**Status: for consideration.** Harnoor saved this reference on Dec 29, 2026. No thumbnail of his has been made in it yet, and it isn't a default. Suggest it when it fits, and mark it approved only after he approves one.

| Field | Value |
| --- | --- |
| ID | `giant-play-button-confetti` |
| Label | Giant Play Button + Confetti |
| Catalog | [styles/thumbnails/catalog.json](../catalog.json) |
| Reference | [reference.jpg](reference.jpg) · 1280×720 |

![Giant Play Button + Confetti reference](reference.jpg)

`reference.jpg` is kaye.creatives's YouTube thumbnail for ["100K Subscribers in 90 Days : 3 Steps to Grow Your YouTube Channel in 2027"](https://www.youtube.com/watch?v=omTkOkjWYyQ), identified from a feed screenshot and saved from the public 1280×720 still. It is a layout reference only: the face, the play button, and the line are not Harnoor's to reuse. The feed still had an 11:39 duration badge; the saved reference has none. Generated thumbnails must never include that badge or any other player chrome.

## When it fits

Use when the video is a YouTube growth or "I cracked the platform" hook: a seated creator beside a giant 3D red play button, red confetti, and a bottom caption with the last word in a red box. Skip it for a calm tutorial, a ranking, or a video that is not about YouTube.

Triggers: `giant-play-button-confetti`, Giant Play Button + Confetti, I hacked YouTube, giant play button thumbnail, red confetti caption.

## Layout

Measured from the reference at 1280×720.

| Part | Spec |
| --- | --- |
| Background | Bright white-to-grey studio, about `#F2F2F2`, with a soft floor shadow. |
| Face | Creator seated on the left, about the left 42% of the frame, cap optional, one hand at the cap. Eyes clear of the caption. |
| Prop | One giant glossy 3D red YouTube play button on the right, about `#E10600`, tilted, with a white triangle. |
| Confetti | Red rectangular confetti falling across the frame, quieter than the button and the caption. |
| Caption | Bottom band: white uppercase "I HACKED" plus "YOUTUBE" in a red rounded box, about 64–80 px. Keep it above the bottom-right keep-out. |
| Colour | White field, red button, red confetti, white caption, one red box. No second headline. |
| Empty space | Keep the bottom-right 200×80 clear of crucial detail. The saved reference has no duration badge there. |

## Typography and colour

Type sizes sit in the skill's shared bands: Display 96–150 px, Secondary 48–80 px, Labels 14–36 px. This layout uses a Secondary caption so the bottom line still reads at 160 px.

| Token | Value |
| --- | --- |
| Caption | Poppins ExtraBold or Black, `#FFFFFF`, about 64–80 px, uppercase |
| Caption box | Red rounded box, about `#E10600`, white type |
| Play button | Glossy red, about `#E10600`, white triangle |
| Field | Bright studio, about `#F2F2F2` |
| Accent | One red. This row replaces the shared Accent and Field colours. |

## Making it Harnoor's

**Face rule.** Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`, never the sample creator's face from the reference still.

- **Face:** his own, from [harnoor-faces](../harnoor-faces/). Start with `Smirk - Mint Tee and Black Jacket - Head Tilt.png` or `Serious - Claude Code - Glasses and Black Tee.png`. Don't mirror. Never paste a face from `reference.jpg`. Place him seated on the left, beside the play button. The caption stays below his chin, never across his eyes or mouth.
- **Prop:** a giant 3D play button, or the real platform mark from his video. Don't add extra logos.
- **Line:** a new 2–4 word bottom caption from his video, with the last word in the red box. Don't reuse "I HACKED YOUTUBE".
- **Check:** the caption, the play button, and his face should read at 160 px wide.

## Generation checklist

1. Load this README and `reference.jpg`.
2. Confirm the face is Harnoor's, from `styles/thumbnails/harnoor-faces/`.
3. Set a bright studio field.
4. Place Harnoor seated on the left.
5. Place the giant 3D red play button on the right, with red confetti.
6. Set the bottom caption, with the last word in a red box.
7. Leave the bottom-right 200×80 clear. Never add a duration badge or other YouTube UI.
8. Export `thumbnail.jpg` at 1280×720.

The shared canvas, file size and margin rules are in the [thumbnail skill](../../../.claude/skills/viral-thumbnail-formats/SKILL.md).
