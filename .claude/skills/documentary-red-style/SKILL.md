---
name: documentary-red-style
description: Harnoor's "Documentary Red" short-form video style, learned from a reference reel (Dec 2026). A spoken quote or story cut like a 20-second documentary in three colours. Warm paper with a thin header, page number and source line for the setup and the resolution, a near-black room for the heavy middle, one crimson. Black-and-white cutouts stand on a perfect red disc, the captions are the design (thin small lead-ins, one huge heavy key word), and an object acts out each key word (a card is sliced on "cut", lamps go out, balls pour, a word is struck through). Boards whip past with motion blur or open through a red circle, and the last line holds still. Use when Harnoor asks for Documentary Red, "the documentary style", "paper, black and red" or "the On failure reel" (no style is the default, so also pick it when it fits the video best).
---

# Documentary Red (from a reference reel)

Learned from one Instagram reel Harnoor linked on Dec 25, 2026 ([vibha.in.progress, posted Dec 24](https://www.instagram.com/reel/DhVKgvfNlo1/)). It films a monitor where an AI chat edits a 2009 Barack Obama speech, and this style is the edited clip on that monitor, not the reel around it. The reel, the rectified panel and the notes are never committed. This skill takes the techniques only: none of the speech, footage, frames, picture plates or lines.

No style is the default (Dec 8, 2026): use this when Harnoor asks for it, or pick it yourself when it suits the video best (see AGENTS.md, **Picking a style**).

**Core idea:** the words are the picture. Nobody explains anything. The voice says a line, the line is set in type as it is spoken, and one object does literally what the key word says. The light tells the story: paper while things are fine, a dark room when they are not, paper again when it resolves. Best for one short strong thought with a turn in it: a quote, a speech clip, a lesson from a failure, the emotional open of a longer piece. 15–40 s. Not for tutorials, demos or news with many named things, because there is nowhere to show a real screen.

Screenshot: [styles/screenshots/documentary-red.jpg](../../../styles/screenshots/documentary-red.jpg). Storyboard: [styles/storyboards/documentary-red.jpg](../../../styles/storyboards/documentary-red.jpg). Sample stills on Harnoor's photos: [styles/samples/documentary-red/](../../../styles/samples/documentary-red/).

## What the reference measured

Measured on Dec 25, 2026 on the edited clip, cropped and straightened from the filmed monitor to 540×960, with frame differencing, a per-word sharpness curve and pixel sampling. Pixel values are scaled ×2 to 1080×1920. Speech and loudness come from the analysis notes on the full reel (ffmpeg ebur128, faster-whisper). Rows marked *judged* come from reading frame strips.

| Thing | Number |
|---|---|
| Length, format | 21.27 s, 638 frames, 1080×1920, 30 fps |
| Speech | 77 words, **224 wpm**, first word at 0.00 s, last word ends 20.64 s. Sentence gaps 0.22 and 0.40 s. |
| Setups | **14**, about **1.5 s each** |
| Ground share | Dark room about **67%**, paper about **29%** (three visits: 0–2.0, 3.7–5.2, 18.5 s–end), full red field about **4%** (16.5–17.4 s, once) |
| Whips | 5 directional slides with motion blur, **0.35–0.50 s** (11–15 frames) each: sideways within an act, vertical between paper and dark |
| Hard changes | Two: a cut at 5.65 s and lights snapping off at 6.43 s. The first move from paper to dark is a **whip at 1.80–2.20 s**, not a hard cut. |
| Dissolves and circles | 3 short dissolves (about 6.6, 8.0, 11.8 s); red circle moves at 10.3–10.7 (shrinks), 16.1–16.5 (grows to full red) and 18.4–18.7 s (opens to paper) |
| Word entrance | **Sharpens from a blur in 4–6 frames** (0.13–0.20 s) on the word, in place. No slide, no scale. It leaves by blurring away in about 3 frames. |
| Type height | Lead-ins about 62 px tall, key words about **156 px** tall: a 2.5× jump. "successful" is 954 px wide, 88% of the frame. |
| Red disc | 874 px across, top edge at y 706, centred |
| End | The last word is sharp at 20.5 s; type and board then hold still for **0.77 s**. The speaker's footage keeps moving. |
| Loudness | −14.1 LUFS integrated, loudness range 4.0 LU, true peak −0.9 dBFS, nearly mono (the whole mix) |

## Structure (21 s reel)

1. **Setup, 0–1.8 s. Paper, page 1.** The speaker as a black-and-white cutout on the red disc. A thin line, then the huge key word above his head. A sideways whip to a photo card with a red block behind it for the next noun.
2. **Weight, 1.8–3.6 s. Dark.** The page whips up and the room is black: the same face, no disc, a giant blurred copy of the key word behind him. On the heavy word the light on him drops and the word lands across his chest.
3. **Example, 3.7–8 s.** Back to paper, page 2, for the named person: his name across a photo card. On "cut" the card and the name are **sliced straight across** and the lower half slides sideways; the word itself is red. A whip to a corridor with one red door, a hard cut to a bench under one spotlight, then an arena whose lights go out in steps as the number is said.
4. **Scale, 8–10.5 s.** An object close-up for the action, then dozens of the same object pour past, in front of and behind the word, over a red disc that keeps growing.
5. **Voice, 10.5–11.8 s.** The disc shrinks onto a circular portrait with a thin white ring: he is about to be quoted.
6. **Quote, 11.8–16 s. One held shot.** The quote stacks line by line on the left. Each repeat is one miss; the payoff word is the one that goes in. A red dot in the last object grows until the frame is red.
7. **Turn, 16.5–18.4 s.** The only full red beat, with the speaker back. Whip to a crumpled paper ball, the key word on it, struck through in red.
8. **Resolution, 18.5–21.3 s. Paper, page 3.** The opening frame again. The small line blurs away, the last two words land huge, the final one in red, and nothing else moves.

The shape to keep is **paper → dark → paper**, opening and closing on the same frame with different words.

## Layout

- **Header (paper only):** name left, topic centre, page number right at y 190, over a hairline at y 210, margins 66 px. The number goes up by one per paper visit, not per shot.
- **Footer (every ground):** the source line, centred at y 1868. It credits the clip or the photo on screen.
- **Type band:** y 280–600, always above the head. Lead-in baseline y 350, key word baseline y 548. Paper acts centre it; dark acts set it flush left at x 66 (the quote stack steps about 92 px a line).
- **Person on paper** (`disc()`, `cutout()`): disc 874–910 px across, centred on the head, top edge near y 700. The cutout stands on the bottom edge with the hair just inside the disc's top edge and the shoulders running off both sides. Never show the cut side of a sleeve.
- **Person in the dark:** same cutout, no disc, head top near y 600, chest free for the heavy word (y 1500–1730).
- **Photo card** (`photo_card()`): about 760×920, upper left at x 120, y 600. The red block sits 76 px right and 66 px up behind it and stops about three quarters of the way down.
- **Centre stage** (dark, no face): the object or disc centred on y 960, the key word across its middle.
- **Depth:** paper or room, then ghost word, disc, cutout, foreground object. Words may pass behind a head or an object. They never cross a face; on the chest is fine.

## Palette

Three colours. The reference is a camera pointed at a monitor, so its values run grey and green; the kit uses clean ones.

| Role | Reference reads | Kit |
|---|---|---|
| Paper | `#DADCCB` | `#ECE9DE`, edges to `#D6D3C6` |
| Dark room | `#090B0B` | `#090B0B`, dark red `#2E060E` in the corners only |
| **Accent: crimson** (disc, card block, one word, rim, strike, wipes) | `#B40C2E` to `#C01030` | `#BA0F2E` |
| Ink on paper | near black | `#121211` |
| Type on dark and red | white, faint glow | `#FAF9F5` |
| Photos | black and white | one grade for all (`mono()`) |

- **Every photo and clip is black and white**, from the same grade, so an archive clip, a phone photo and a stock plate look like one film.
- **Red is on one object per shot** (the disc, the card block, the rim, the strike). A red word on top of that happens twice a reel: the action word ("cut") and the last word. All other type is black or white.
- The last word is full crimson once it settles. It only looks rose while it sharpens.

## Type

Fonts are matched by look, not identified: a tight neo-grotesque in the Helvetica family, in two weights only.

| Role | Reference look | Kit font | Size at 1080 |
|---|---|---|---|
| Lead-ins | Thin, sentence case, tight | **Inter Display** at weight 250 (`fonts/inter/`, OFL) | 84 px |
| Key word | Heavy, lowercase, very tight | Inter Display at weight 740 | up to 208 px, shrunk to fit 948 px wide |
| Red word inside a line | Same heavy weight | Inter Display 740 | 132–150 px |
| Header, footer | Medium, tiny | Inter Display 450–520 | 20–23 px |

- **The jump is the style.** Thin at 84 against heavy at 208, nothing in between except one 132–150 px word in a left-set line.
- Tracking −4.5% on lead-ins and −5.5% on key words.
- For native Final Cut titles, Helvetica Neue Thin and Bold are the closest installed fonts.

## Captions (kit: `run()`, `hero()`)

**The kinetic type is the running caption.** Every spoken word appears on screen, on its word, so there is no second caption line.

- **Build in place.** Each word arrives at its ASR onset and holds until the thought ends. The line's spacing is final from the first word, so nothing reflows.
- **One key word per phrase** goes huge: the noun, the verb or the number the line is about. Lead-ins stay thin. A small bold word inside a thin line ("of **takes**") is the middle step.
- **Quote stack:** repeats stay on screen and pile up, thin "and" with a bold repeat, one line per repeat.
- **Sentence case**, capital on the first word of the sentence only, no commas. The one full stop is on the last word.
- **Title by 2 s:** the opening line is the title, so write or pick an opening phrase of 4–5 words that works alone ("Start with a **bad draft**"). If the voice opens on something longer, set the title above the head and run the first caption on the chest at y 1545 until the title clears.
- **Every word kept.** For a quote or someone else's speech, never change, reorder or drop a word; tighten only the pauses.
- Deliver the type as alpha MOVs on a "Captions" lane (the opening on "Title"), plus an SRT with the full lines.

## Graphics (kit: `kit/documentaryred.py`)

**One object per key word, and it does the word.** Read the script, underline 6–8 words, and give each a thing that performs it. If you can't say the object in five words, use a face or a photo instead.

- **Disc and cutout** (`disc()`, `cutout()`, `clean_edge()`): the opening and closing frame. Cut Harnoor out with `scripts/remove-background`, grade with `mono()`, pull the edge in 2 px.
- **Photo card** (`photo_card()`): a real photo, black and white, hard red block behind. A name or place can run across it in white, below any face.
- **Slice** (`sliced()`): "cut", "split", "half", "broke". Card and name are cut straight across through the name and the lower half slides 46 px in 4 frames. Once a reel.
- **Ghost word** (`ghost()`): the key word again at 520 px, blurred, 16% opacity, cropped by the frame, behind the person. One per act.
- **Lights** (`lights()`): "lost", "nobody", "alone". A row of lamps that go out one after another, 0.1 s each, about 0.24 s apart, while the word stays lit.
- **Pour** (`pour()`): "hundreds", "thousands". The same object falls past in two layers, one behind the type and one in front, over a disc that grows the whole time. Front objects stay out of the reading band.
- **Portrait** (`portrait()`): the ringed circle that says "now he speaks". The shrinking disc lands on it.
- **Tries** (sample: `basket()`, `again()`): one miss per repeat, and the last one goes in. White wire outline, red rim, one ball.
- **Crumple and strike** (`crumple()`, `strike()`): the idea being thrown out, on a paper ball that turns slowly, with a red line pulled through the word on the verb.
- **Red field** (`red_field()`): the turn. Once a reel, under 1.5 s.
- The samples draw everything. In a build, use a **real black-and-white photo or clip** wherever the thing exists (the room, the page, the first version) and draw only the action. Harnoor's rules apply: real sources, credited in the footer, no private people's faces, and check every claim. A famous line is still a claim: look it up before animating it.
- **Someone else's speech** needs a source that allows reuse (an official or public-domain recording). Note the source and terms in `project.md` and put name, source and year in the footer.

## Motion and cuts

- **Whip** (`whip()`): the default change of board. The next board pushes the last one out with directional blur, 11–15 frames, eased both ends. Sideways inside an act, vertical between paper and dark. Start it on the last syllable so the new board settles on the next word.
- **Hard cut:** at most two, where the story drops. A cut only feels hard because everything else slides.
- **Circle** (`disc_wipe()`, 9–12 frames): the disc shrinks onto the portrait, a red dot bursts to the full red field, and paper opens through a circle at the resolution. Three a reel at most.
- **Dissolve:** 6 frames, between two dark shots only.
- **Words** (`arrive()`): blur 14–22 px to sharp in 4 frames, in place. Leaving, 3 frames. Never a bounce, slide or scale.
- **Push** (`push()`): stills and cutouts grow at most 3% over a shot. The camera is never still until the end.
- **Light** drops in 0.4 s on the heavy word, never on a cut.
- **Last line:** everything stops when the final word lands, the push included. Hold **1.5 s** (the reference holds 0.77 s; Harnoor's checklist asks for more).
- **Pace:** a new setup about every 1.5 s at 224 wpm. At Harnoor's normal speed, let each setup last its phrase (1.5–2.5 s) and don't add boards to keep the count.

## Sound

**From the analysis notes on the full reel, whole mix only.** No stem split and nobody listened, so whether there is a music bed or any effects is not known.

| Thing | Number |
|---|---|
| Mix | −14.1 LUFS, loudness range 4.0 LU, true peak −0.9 dBFS |
| Pauses | Two short pauses read about −30 dB: a quiet bed, room tone or the hall in the recording |
| Tail | −33 dB at 20.5 s, −45 dB at 21.0 s, a natural decay after the last word |

How to mix this style (Harnoor's defaults, not the reference's):

- **Voice:** −14 LUFS, range ≤3 LU, high-pass 80–100 Hz. Level an old recording but leave its room sound; don't denoise it until it sounds like a studio. Trim pauses over 0.3 s, and keep 0.4 s before the turn and before the last line.
- **Music:** one bed, low piano or strings, 70–90 BPM, no lead melody, 18–20 LU under the voice. "Night Desk podcast - calm low - 90bpm D minor" from `~/Music/Ocular_Sounds/_Harnoor beds/` first; for sponsored posts, a calm track from `~/Music/documentary es/` at 22 LU under. Slide it so a bar line lands on the first dark board. Let it ring out under the still last frame (README, **Ending background music**, reverb tail).
- **SFX (5 sounds, from `~/Music/Ocular_Sounds/`):**
  - **Soft air whoosh** on a whip between paper and dark: Foundation "Be Gentle" or a short Shift whoosh.
  - **Blade or paper tear** on the slice: Utility Books and Notes.
  - **Switch click** per lamp going out: Utility, quieter each time.
  - **Pencil stroke** under the strike: Utility Writing/Marker.
  - **Low swell** into the red field: Swell, 0.5 s.
  - One Soft Piano note may replace the swell or sit under the last word, in the bed's key.
- **Cap:** 8 a minute, so about 3 in a 20 s reel. None on words landing, dissolves or sideways whips.
- **Final mix:** −14 LUFS / −1 dBTP.

## Premium polish

Applies [What makes it premium](../../../README.md#what-makes-it-premium):

- **Three grounds, three jobs:** paper for what is fine, dark for what is heavy, red for the turn. Never swap them. This style changes the picture often, so the grounds, the header and the type band are the "one layout, held".
- **One accent:** crimson, on one object per shot, plus the two red words. If a photo has its own red object, that is the accent for that shot.
- **Three type sizes** (208 / 84 / 23), one family, two weights.
- **Words settle in 4 frames, boards in 15 at most.** Boards run past the checklist's 10 frames on purpose; it is the reference's signature. One thing moves at a time once a board has landed.
- **One grade for every photo:** set `mono()` once, check skin on the opening cutout (bright, not chalky), then apply it to everything. Send Harnoor the before and after stills first.
- **Clean cutouts:** check hair and shoulders at 100% on the red disc, where a light fringe shows most.
- **Hold:** key words stay sharp at least 0.8 s; the last line holds 1.5 s.
- **End frame worth a screenshot:** the resolution frame, with the header, face, disc and last line. No comment card after it. Put the CTA in the post caption, or cut a second version with one.

## Build notes

- Kit functions draw on a 1080×1920 PIL frame; `t` is seconds since the element started, `k` is 0–1 progress. It needs Pillow only, and the font is in the repo, so it renders the same on macOS and Linux.
- `kit/sample.py <repo>` renders the ten stills in `styles/samples/documentary-red/`, the gallery screenshot and the storyboard. All inputs are committed: Harnoor's leather-jacket cutouts and balcony photo in `styles/thumbnails/harnoor-faces/`. The script is made up for the sample.
- `kit/sample.py <repo> --animatic out.mp4` also renders the 17 s sample as a silent video with every transition (needs ffmpeg, about a minute). Use its `CUT` table as the template for a build: scene, seconds, transition, length. Don't commit the MP4.
- **Word times** come from the ASR onset minus one frame, and each scene's clock starts at its transition, so subtract the transition length when placing the first word.

**FCPXML lanes (layer everything).** Every overlay is its own connected clip on its own named lane:

1. Spine: the voice's own camera or archive clip, cut to the words. Boards cover it.
2. **Look Grade** (lane 1): the black-and-white LUT adjustment layer.
3. **Boards**: paper, room, red field and photo plates, one clip per setup, named by beat ("B04 lights out").
4. **Person**: the cutout as its own alpha `.mov`, so he can be moved or swapped without the board.
5. **Objects**: disc, card, lamps, pour (back and front as two clips), ball and strike.
6. **Title** and **Captions**: alpha `.mov`s per phrase, between the back and front objects.
7. **Header and footer**: one clip per paper visit.
8. **Transitions**: a whip needs both boards, so render it as a short full-frame clip over the join, with the clean boards still underneath.
9. **Music** and **SFX** on their own audio lanes. Snap everything to the 1/30 s grid, no "/" in names, validate against Final Cut's DTD.

Deliver the usual set: FCPXML, LUT, SRT, preview, and graphics to `~/Movies/FCP/<name>-graphics/`.

**What changed from the reference.** The structure is borrowed; the content never is. In Harnoor's builds:

- **His voice, face and story**, or a properly sourced clip he chose. Not this speech, its lines or its sports examples.
- **His objects.** The kit has crumpled drafts, a waste basket and an empty theatre where the reference has basketballs, a hoop and an arena. Pick new ones per script.
- **Header and footer** carry his name, topic and real source.
- **Clean paper and Inter** instead of the filmed grey-green page and its Helvetica-like face.
- **Longer last hold**, plus the title, SRT and layered project every short of his gets.
- List what changed in each build's `project.md`.

## Not measured or verified

- **It is a video of a monitor.** Colours, sharpness, small type sizes and straight edges went through a camera, a re-encode and a perspective correction. Hex values are good to about 10 units and positions to about 20 px.
- **Nobody listened, and there was no stem split.** Bed, effects and mix balance are unknown, and the edited clip had no separate audio to check.
- **The fonts** are matched by look.
- **How it was made.** The chat on screen says an AI did the edit, which wasn't checked. Several picture plates (the crowd, the gym, the corridor) look generated, also unconfirmed.
- **Ground shares, layer order and setup count** are read from frame strips. The word timings cover eight key words, not all 77.
- **No Harnoor reel has been built in this style yet.** The kit's stills and animatic are rendered and checked; the Final Cut lane plan has not been imported.
- This is one 21 s clip, so some of it may be specific to that speech rather than a repeatable style.
