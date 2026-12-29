---
name: grid-card-explainer-style
description: 'Use when Harnoor says Grid Card Explainer or "the numbered diagram explainer", or for a 9:16 presenter-led tech explainer with numbered ivory diagram cards above him and short full-screen dark 3D diagrams.'
---

# Grid Card Explainer (from a reference reel)

Learned from one Instagram reel Harnoor linked on Dec 28, 2026 ([Allen Tran, @allenvert, reel DhT6lkloxJc](https://www.instagram.com/reel/DhT6lkloxJc/), posted Dec 24, 2026): a 53 s presenter-led answer to a viewer question about AI and programming. The reel, the transcript and the notes are never committed. This skill takes the techniques only: none of the footage, frames, lines, comment or the programming-language argument.

Explainer is the usual default for presenter-led videos. Use this when Harnoor asks for it, or when it suits the format better (see AGENTS.md, **Picking a style**).

**Core idea:** Harnoor answers one curious question in numbered reasons. He stays on a locked-off, bright full-frame shot, with an ivory graph-paper diagram card floating above his head and white phrase captions on his chest. Each reason expands once into a full-screen dark navy diagram with simple 3D shapes, then returns to the same card, which keeps the same chapter number. Best for a comment reply, a "why doesn't X happen" question, or a tech take with two to four reasons. 40–70 s. Not for faceless experiments (Night Terminal), vlogs, or a quote with a turn (Documentary Red). Not Split Stage: that shows real screenshots as proof above the speaker, with no dark full-screen chapter diagrams. Not Graph Paper: the grid is only inside the cards. Not Mist Board: that is mostly full-screen boards.

Screenshot: [styles/screenshots/grid-card-explainer.jpg](../../../styles/screenshots/grid-card-explainer.jpg). Storyboard: [styles/storyboards/grid-card-explainer.jpg](../../../styles/storyboards/grid-card-explainer.jpg). Sample stills: [styles/samples/grid-card-explainer/](../../../styles/samples/grid-card-explainer/).

## What the reference measured

Measured on Dec 28, 2026 with ffprobe, ffmpeg loudness and scene detection, frame differencing, contact sheets, pixel sampling and a faster-whisper transcript. All coordinates are for 1080×1920.

| Thing | Number |
|---|---|
| Length, format | 53.10 s, 1,593 frames, 1080×1920, 30 fps, VP9 (BT.709). Audio AAC stereo 44.1 kHz. File 9.06 MB. |
| Speech | About **227 words, ~255 wpm**, very fast and continuous, from frame 0 to the end. Most gaps 0.2–0.3 s; one longer gap of about 0.7 s just after the hook (9.3–10.0 s), before the first reason. |
| Layout changes | **9 layout segments**: 5 presenter segments and 4 full-screen dark diagrams. Average **5.90 s**, median **4.43 s**, range 2.47–11.53 s. Dark diagrams take about **15.2 s (29%)**. |
| Shots | **12 shots**, counting 3 presenter jump cuts at 3.00, 7.97 and 8.83 s. Average **4.42 s**, median **3.80 s**, range **0.87–11.20 s**. |
| Visual beats | **16** when the 4 presenter top-card changes (9.33, 19.30, 40.50, 50.60 s) are also counted. Average **3.32 s**, median 3.2 s. Content inside each card changes more often than that. |
| Scene detection | ffmpeg `select` scene score: 25 flagged frames above 0.15, 1 above 0.25, 0 above 0.30. The low threshold also flags motion inside the diagrams. Most layout changes are dissolves, so the counts above come from reviewing frame differences and frames. |
| Face | One presenter, centred, looking into the lens, gesturing throughout. About 71% presenter time. |
| Captions | Burned-in white `#FAFBFB`, one centred line, usually 1–4 words. Glyph top around **y 1035**, centre around **y 1068**. Not shown as running captions during the dark diagrams. |
| Loudness | **−14.1 LUFS** integrated, loudness range **1.9 LU**, true peak **−2.3 dBFS**. Nearly dual mono (L/R correlation 0.997). |

## Structure (53 s reel)

| Time | Picture | Job |
|---|---|---|
| 0–3.93 s | Presenter. Big two-line hook title above his head from frame 0. A dark code editor over his lap types code, then turns into highlighted binary with a blue glow. | Spoken question plus a written version of it, illustrated immediately. |
| 3.93–8.83 s | Same title. The editor cross-fades into a dark viewer-comment card; the comment starts fading around 7.97 s and is gone by 8.83 s. | Shows where the question came from, then states the speaker's position. |
| 8.83–9.33 s | Presenter only, for half a second. | A short breath before the explanation. |
| 9.33–19.27 s | Chapter 01. Top card, dark diagram at 11.53–14.70 s, back to the same card. | First reason. |
| 19.30–30.40 s | Chapter 02. Top card, dark diagram at 25.90–30.33 s, back to the same card. | Second reason, a size comparison. |
| 30.40–40.47 s | Chapter 03. A fresh top card, dark diagram at 32.80–37.17 s, back to the card. | Third reason and a rhetorical question. |
| 40.50–50.57 s | Unnumbered "what's next" card, dark loop diagram at 44.47–47.70 s, return to the card to draw the implication. | Opens the topic into a bigger question. |
| 50.60–53.10 s | Closing card: a large typed monospace command states the conclusion, with a tiny CTA line beneath. | Answer, then ask for a comment and a follow. |

The times of dissolves are given at their midpoint. The shape to keep is **question hook → viewer comment or source → 2–4 numbered chapters, each card → dark diagram → same card → bigger question → typed conclusion on the presenter**. One continuous voice carries every change.

**Hook.** The first frame already contains the title, the first caption and the lower evidence card. The spoken line asks the question within 3 s. The title uses ordinary heavy black sans text and turns its last, surprising word into multicoloured cut-out letters, with one small object sticker beside it. Nothing waits for an intro.

## Layout

- **Full frame 1080×1920, one presenter.** Front-facing, seated or standing at eye level, centred near x 540. Head roughly y 545–950; eyes around y 735. Chest and hands stay visible down to the bottom. Leave the space above the head empty for the title and cards. The reference background is softly blurred.
- **Framing stays constant.** The jump cuts join takes without obvious punch-ins. No visible zoom, pan, shake or Ken Burns move on the presenter.
- **Hook title:** centred, two lines, spanning about x 108–970. Line 1 glyphs y 329–411; line 2 y 425–535. A small sticker (about 135×155 px) sits to the left of line 2. The title, including every collage letter, is static from frame 0 and disappears at 8.83 s.
- **Opening lower cards:** dark rounded cards over the lap, below the captions. Editor about x 150–930, y 1140–1492 (780×352). Comment card about x 160–920, y 1170–1465 (760×295). Corner radius about 16–22 px, soft dark shadow. Nothing overlaps the face.
- **Top diagram cards:** fixed box **x 100–979, y 186–521 (880×336)**. 2 px near-black border, about 16 px corner radius, small L-shaped registration marks at the four inner corners. Faint ivory square grid, about 14–16 px.
  - Header: numbered monospace eyebrow at top left, e.g. `01 · SECTION NAME`, baseline around y 224. Right-aligned elapsed chapter timer `T+07.25`. A thin horizontal rule at y 236 separates the header.
  - Title: one serif line starting at x 135, around y 265. One emphasised word in green italic.
  - Diagram: y 305–500, three or four elements at most, with padding of about 35 px.
- **Captions:** centred at x 540, on the chest. Glyph top **y 1035**, about 55% down the frame. Keep the face clear above them.
- **Dark full-screen diagrams:** left-aligned header at **x 150**. Small spaced monospace eyebrow at y ~202–217, repeating the chapter number and name. Bold sans headline on one line around y 235–295. The main 3D illustration sits around y 380–1100, often bleeding off the left and right edges. Monospace labels sit below it, around y 1240–1410. The bottom ~450 px is mostly empty.
- **Safe zones:** keep Harnoor's essential labels inside the reel safe area in `docs/rules/reels.md`. The reference puts its main information above y 1465.

## Palette

Semantic colour. Green drives the light cards; blue and teal drive the dark diagrams; coral marks a drawback.

| Role | Hex |
|---|---|
| Hook title | `#000000` |
| Hook collage letters | Multicoloured: blue, black, brown, green, purple, mustard, red. Opening title only. |
| Light card paper | `#F5F6F1` to `#F7F8F2`; grid only slightly darker |
| Light card border and main text | `#14202B` to `#273442` |
| **Green** — active nodes, keyword emphasis, the working path | `#127B57` |
| Pale green highlight | `#D7FBEE` behind code or an emphasised word |
| Secondary or absent element | Grey dashed outline, about `#8A9096` |
| Dark board edges | `#080D13` |
| Dark board centre glow | `#0E2132` to `#123049`, soft radial gradient |
| **Blue** — main subject on dark boards, keyword | `#41B6F8` to `#43B7FC` |
| 3D blue object / dark blue blocks | `#50A9D4` to `#69B9DC` / `#0A4B84` to `#2B6AA1` |
| Teal — secondary objects and completed loops | `#47A9A5` to `#73C2BD` |
| **Coral** — costs, slowdowns, drawbacks | `#FA5B48` |
| Eyebrows and sublabels on dark | `#757D87` to `#A0A6AE` |
| Data-stream accents | Pastel blue, pink, yellow, peach, mint and lavender bars |
| Opening editor and comment cards | `#1E1E1E`, with blue glow `#2F96D6` on the editor |
| Captions and dark-board headline | `#FAFBFB` |

## Type

Fonts are matched by look, not identified. Glyph boxes are measured; font sizes are suggested starting points.

| Role | Reference look | Kit font | Size at 1080 |
|---|---|---|---|
| Hook title | Very bold, tight grotesk sans, black | **Inter** (`fonts/inter/`) 800–900, tight tracking | ~100–105 px (cap height ~82 px) |
| Hook collage word | Mixed serif, slab and sans letters, each on its own cut paper | Mix Playfair Display, Archivo Black, Bodoni Moda and Inter; rotate each letter −8° to +8° | ~85–105 px |
| Top card title | Plain serif, one italic coloured word | **Instrument Serif** or **Playfair Display** regular + italic | ~46–50 px (glyphs ~32–41 px) |
| Dark board headline | Bold, tight grotesk sans | **Inter** 700–800 | ~76–82 px |
| Card diagram nodes | Medium sans; tiny uppercase monospace subtitle | Inter 500–600 + monospace | ~32–38 px; subtitle ~18–20 px |
| Eyebrows, timers, diagram labels | Uppercase or lowercase monospace; eyebrows letter-spaced | **JetBrains Mono** (`fonts/jetbrainsmono/`, OFL) | ~18–22 px on cards; ~28–38 px on dark boards |
| Code | Monospace | Same monospace | ~26–30 px; closing command ~58–64 px |
| Captions | Semibold/bold geometric sans, tight tracking | **Poppins SemiBold** (`fonts/poppins/`) or Inter 600–700 | ~72–76 px (glyphs 57 px, up to 73 px with descenders) |

The tiny card labels in the reference are harder to read on a phone. Harnoor's builds should raise essential card text to at least 28 px.

## Captions

- **Phrase by phrase, not word by word.** The whole phrase appears at once, fully opaque, and is replaced by the next phrase in one frame. No karaoke, no coloured active word, no pop, bounce, pill or outline.
- Usually **1–4 words**; one four-word phrase in the reference nearly reaches both sides (x 156–927). Mostly the transcript's natural case, continuing lowercase mid-sentence. Keep question marks; drop most full stops.
- Typical hold **0.3–1.1 s**, median about **0.6 s**. Each phrase starts with the spoken phrase. Example: 0.00 s first three words, 0.57 s next three, 0.97 s next three, 1.53 s next three.
- One centred line at the chest. A very subtle dark shadow keeps it readable when a hand passes behind it.
- **Reference behaviour on dark diagrams:** running captions disappear; the large diagram headline and labels carry the point. Captions return with the presenter.
- **Harnoor's builds:** every short has running captions and an SRT. On dark diagrams, keep the same white captions at the same position (centre y ~1068) or move them to y ~1500, below the diagram labels. Pick one and keep it consistent. Captions stay on their own lane.
- Use at most about 22 characters per line (x 150–930) so a phrase never crowds the edges; split longer phrases rather than shrinking the type.

## Graphics

No filmed B-roll. The only footage is the presenter; everything else is custom motion graphics.

- **Hook sticker:** one small illustrated object that names the topic, lightly shadowed. Build by cutting out an original or licensed object. Use collage lettering only here.
- **Lower editor (`editor_card()`):** dark code window with red, yellow and green dots, one tab, line numbers and a status bar. Type a few lines with a cursor. At about 2.3 s a blue glowing outer border appears, and from 2.3 to about 3.2 s the text changes progressively from the top line to the bottom into the contrasting representation, without flipping or moving the window.
- **Comment card (`comment_card()`):** dark rounded card, grey avatar circle, small grey header, three lines of off-white text, grey time and reply row. Use Harnoor's real comment with the username hidden, or a clearly illustrative question.
- **Top card (`grid_card()`):** the same shell for every chapter. The timer starts at `T+00.00` when a chapter starts and continues when the video returns from its dark diagram.
- **Flow diagram:** start with an empty card, then add one node or connector on the spoken word. Main node is solid green with white text; supporting nodes are white with thin grey or green outlines; a missing or weak path is grey and dashed. Small dots travel along the connectors.
- **Code example inside a top card:** nested off-white window with three tiny dots and a filename. Type 2–4 lines, highlight the relevant token in pale green, and add a small green tag at the right. Replace the snippet with a denser contrasting version to show the difference.
- **Data stream (`stream()`):** hundreds of pastel rounded dashes fly in perspective toward or away from a central translucent wireframe sphere. The stream fills a wide horizontal band; use it for volume, training or collection.
- **Block comparison (`compare()`):** a small teal pile beside a much larger blue tower made of falling cubes, on a faint perspective floor. Coral rectangular badges below list the drawbacks, each underlined by a short coral bar.
- **Transformer (`transform()`):** a laptop or screen feeds data into a rotating blue organic shape inside a thin wireframe cube, and ordered data comes out the other side.
- **Loop (`loop()`):** a central blue polyhedron inside a wireframe cage. Teal cubes appear one by one around it as each step is named, joined by spokes; a teal elliptical ring closes the loop at the end, with a small white dot travelling along it.
- **Closing card (`final_prompt()`):** clear the card body and type one large monospace line: green prompt, dark command text, green argument, blinking block cursor. Put the short CTA in small grey monospace underneath. For Harnoor, make that CTA readable or leave the CTA to the spoken line and captions.
- Hide other people's names, emails, keys and notifications. Use Harnoor's own examples.

## Motion and cuts

- **Presenter ↔ dark diagram: linear cross-dissolve**, about **7 frames (0.23–0.25 s)**. No wipe, whip, flash or black frame. The voice continues across it.
- **Presenter jump cuts:** one-frame cuts at the same framing, used to tighten speech.
- **Top card entrance and chapter swaps:** the card appears fully formed in one frame. In the reference, chapter swaps leave a **single frame** with no card (at 19.27, 40.47 and 50.57 s). For Harnoor's builds, replace one card directly with the next; don't reproduce that blank flicker.
- **Card contents:** nodes fade in, connectors draw, text types character by character. Each element lands on the word that names it. Suggested entrance: 4–7 frames, ease-out.
- **Lower opening cards:** code types in steps, followed by the top-to-bottom conversion at 2.3–3.2 s. The editor cross-fades to the comment card in about 4 frames.
- **Dark diagrams:** objects rotate slowly in 3D, blocks fall into place, particles stream continuously. Camera is essentially fixed; the objects themselves move.
- **Pace:** follow the speech. Show the presenter for 2.5–7 s between diagrams after the opening, and hold each dark diagram **3–4.5 s**. Return to the same card to complete the chapter. Don't cut to music.
- **Ending:** the reference ends on the presenter immediately after the spoken CTA, with the completed closing card still above him. Hold Harnoor's last frame for about 0.5–1 s so the conclusion can be read.

## Colour grade

- Bright natural daylight, slightly cool cyan-teal sky, vivid green grass, warm natural skin. Moderate contrast and saturation; not a stylised film grade.
- **Presenter overlay:** a light cyan-teal tint over the upper frame and a strong **dark navy-black gradient** over the lower frame. The gradient becomes noticeable around y 1200–1350 and reaches near `#08151B` at y 1500–1920, tying the footage to the dark diagrams. It's an approximate judgment because the subject also wears dark clothing.
- Keep faces natural. Apply the footage grade and bottom gradient only to the presenter; place cards, titles and captions above them so they stay clean.
- Indoor footage works too if the wall behind him is plain and lighter than his clothing.

## Sound

**From the whole mix only.** The video analysis could only inspect visual frames and could not hear the audio. No stem split. The audio is nearly continuous speech, so gaps don't give a clean read of any background bed. **The original music and SFX were not identified;** the mix below is recommended for Harnoor's builds, not a measurement of the reference.

| Thing | Number |
|---|---|
| Mix | −14.1 LUFS, loudness range 1.9 LU, true peak −2.3 dBFS, nearly dual mono |
| Voice | Dry, close, heavily compressed; about 255 wpm. Conversational and definite. |
| Bed and SFX | Indeterminate from the signal alone. No silent gaps at −30 dB for 0.2 s or longer. Stereo side energy is very low; no reliable tempo found. |

How to mix this style (recommended for Harnoor's builds):

- **Voice:** lead, −14 LUFS, high-pass around 80–100 Hz, compress for a steady level. Remove filler and pauses over 0.3 s. Speak at his natural pace; don't time-stretch to 255 wpm.
- **Music:** one quiet, clean electronic or minimal pulse bed, 18–20 LU under the voice, running continuously under both layouts. Duck it further if any word gets masked.
- **SFX:**
  - **Soft keyboard ticks** while code or a comment types.
  - **Short digital tick** when a diagram node or tag appears.
  - **Soft air whoosh** on the dissolve into a dark diagram.
  - **Low soft thumps** as comparison blocks land, grouped into one short sound.
  - **Single confirm click** on the closing command.
- **Cap:** about 8–10 a minute. None on caption swaps or plain jump cuts.
- **Final mix:** −14 LUFS / −1 dBTP.

## Premium polish

Applies [What makes it premium](../../../README.md#what-makes-it-premium):

- **Two layouts, one numbering system:** the top card and its dark diagram share a chapter number, topic and meaning.
- **Show the mechanism moving.** Every card builds during the sentence; don't leave a static narration card up for a whole chapter.
- **Colour has a meaning:** green for the working path, blue for the abstract subject, teal for secondary parts, coral only for drawbacks.
- **One focus at a time:** either the presenter is introducing the point or the diagram is showing it.
- **Nothing over the face.** Keep the top cards above the head and captions on the chest.
- **End on the completed conclusion**, with the presenter on screen. In the reference he points up toward the closing card.

## Build notes

- Kit `kit/gridcard.py`: draws 1080×1920 overlays with Pillow. Functions: `hook_title()`, `editor_card()`, `comment_card()`, `grid_card()`, `flow()`, `code_card()`, `stream()`, `compare()`, `transform()`, `loop()`, `final_prompt()`, captions and bottom gradient. Use Remotion or SVG for smoother 3D if a build needs it.
- `kit/sample.py <repo>` renders drawn sample stills, a 540×960 gallery screenshot and a 6-panel storyboard, using a made-up script ("Why does a cache miss cost more?"). Storyboard: hook, comment, first card, dark comparison, returned card, typed close. Match the Night Terminal kit's conventions; reruns are reproducible.
- `kit/sample.py <repo> --animatic out.mp4` also renders the sample as a silent video (needs ffmpeg). Don't commit the MP4.
- **Remotion:** one 1080×1920, 30 fps composition. Use the presenter video as the base, then fixed overlay sequences. Cross-dissolve by overlapping sequences for 7 frames and interpolating opacity. Derive card timers, typing and diagram reveals from `useCurrentFrame()` and word timestamps.

**FCPXML lanes (layer everything).** Every overlay is its own connected clip on its own named lane:

1. Spine: presenter footage.
2. **Look Grade** (lane 1): presenter footage only, including the bottom gradient.
3. **Opening Cards**: lower editor and comment cards.
4. **Grid Cards**: one clip per chapter, above the head.
5. **Dark Diagrams**: full-screen diagrams, one clip per chapter.
6. **Title**: hook title, separate so it can be turned off.
7. **Captions**: alpha `.mov`s, plus an SRT.
8. **Music** and **SFX** on their own audio lanes. Snap to the 1/30 s grid, no "/" in names, validate against Final Cut's DTD.

Deliver the usual set: FCPXML, LUT, SRT, preview, and graphics to `~/Movies/FCP/<name>-graphics/`.

**What changed from the reference.** The structure is borrowed; the content never is. In Harnoor's builds:

- **His footage and his voice.** His own question, reasons and examples.
- **His title.** Harnoor's short-title rule is 4–5 words maximum; the reference title is 6 words. Write a shorter title in the same two-line treatment.
- **Captions throughout**, including dark diagrams, plus an SRT.
- **Larger essential labels** inside the top cards.
- **No one-frame blank** between card swaps.
- **Drawn samples** in this repo, never a frame from the reference.
- List what changed in each build's `project.md`.

## Not measured or verified

- **Fonts** are matched by look.
- **Positions** are good to about 10 px; hex values come from compressed frames.
- **The footage grade** is judged visually; the original ungraded footage isn't available.
- **Internal graphic animation durations** are approximate; the suggested easing is for recreation.
- **Music and sound effects haven't been identified.** The analysis could not hear the audio, and there was no stem split. Recommended audio is in **Sound**.
- **No Harnoor reel has been built in this style yet.** The kit's stills are rendered and checked; the Final Cut lane plan has not been imported.
- This is one 53 s reel, so some details may be specific to that video.
