---
name: mist-board-style
description: 'Use when Harnoor says Mist Board, Visual Using or "the visual-first explainer", or for a news explainer short that is mostly full-screen motion boards. Also holds the 2.5D look, cards in space.'
---

# Mist Board (from a reference reel)

Learned from one Instagram reel Harnoor linked on Dec 7, 2026: an 84.5 s news explainer about an AI lab opening an office in a new country. It is a creator's reel with a school end card, not Harnoor's. First called "Visual Using" (as dictated); Harnoor picked the name Mist Board on Dec 8, 2026, after its warm frosted default board. The download and transcript stay in `videos/visual-using-reference/` and are never committed. This skill takes the structure only: none of the creator's footage, face, lines, frames or branding.

Explainer is the usual default for presenter-led videos. Use this when Harnoor asks for it, or when it suits the format better (see AGENTS.md, **Picking a style**).

**Core idea:** a talking-head reel where the visuals do the talking. After the hook, the face is the exception. Every phrase gets its own small animated board, and each board carries the words itself: a short label with one accent word, plus the thing being named (a photo tile, the logos, the map, the number). Best for news, "why X is doing Y" and explainers with many named things (companies, places, rules, numbers). Not for demos, tutorials or anything that needs a screen recording.

Screenshot: [styles/screenshots/mist-board.jpg](../../../styles/screenshots/mist-board.jpg). Storyboard: [styles/storyboards/mist-board.jpg](../../../styles/storyboards/mist-board.jpg). Sample stills on Harnoor's footage: [styles/samples/mist-board/](../../../styles/samples/mist-board/).

## What the reference measured

Measured on Dec 7, 2026 with ffprobe, ffmpeg scene detection (score over 0.2), 1 fps and 10 fps contact sheets, PCM level reads and an AssemblyAI transcript. Rows marked *judged* come from reading the sheets.

| Thing | Number |
|---|---|
| Length, format | 84.5 s, 1080×1920, 30 fps |
| Speech | 235 words, **173 wpm**, calm. 17 pauses over 0.3 s (0.31–0.71 s): pauses are left in at sentence ends. |
| Full-frame cuts | 28 detections, about **22 shots** once the triple detections at 23.0, 55.3 and 76.3 s (short dissolves into a split) are merged. **Median shot about 3 s**, shortest 0.5 s, longest 8.3 s (the warning board). |
| Layout share | Full-screen boards about **69%** (58 s), 50/50 split with the face below about **17%** (14 s), full face about **11%** (9 s), end card 3% (*judged* from the 1 fps sheet) |
| Inside a board | Something new lands about every **0.8–1.2 s**: a tile, a spoke, a pin, a tick, a bar. Tile grids stagger **3 frames (0.1 s)** per tile. |
| Entrances | Hard cut to the board, then each element **blurs and scales in over 6–9 frames** and settles. Nothing slides. |
| Captions | **Running captions on every shot** (Harnoor, Dec 8, 2026: "remember to add captions next time"). The reference reel had none, but his builds always do. See **Captions** below. |
| Loudness | −14.2 LUFS integrated, loudness range 3.9 LU (the whole mix) |

## Structure (84.5 s reel)

1. **Hook, 0–4.6 s.** Full face, a two-line serif title in a box above the head ("Why X Is / Coming to Y?" shape: a question). Off at the first cut.
2. **What's happening, 4.6–23 s.** Light board: a small context chip at the top ("X in Y") over the label "new **opportunities**", then two glassy photo tiles (one per job type, each with a small "new roles" tag). A dark board with a model network and a red cross for "they won't be training models here". Back to light: three photo tiles for the partners, joined by blue lines to a centre logo tile, model-name chips under it. A dimmed field photo with a stack of sector pills lighting one by one. A dark board where language names scroll past a logo tile ("across **languages**").
3. **Why there, 23–39 s.** A 50/50 split: a public figure's photo on top with "Why **there**?" and a "company → place" chip, the face under the seam. Rank bars on a dimmed city photo ("2" in the accent block beside a grey "1"). A 3×3 logo grid landing tile by tile ("every company is looking"). A photo collage with "a massive **talent** pool". A stack of white logo cards with an accent "AI on top" bar. A crowd photo with "at **population** scale".
4. **Prediction, 39–47 s.** Light board "My **prediction**", one logo tile, an arrow, a second logo tile ("first A, now B"). A dark country map with company logos pinning in around it.
5. **The worry, 47–61 s.** Dark board with an amber warning chip ("we have to be careful"), a drawn data-centre rack and three usage rows filling (water, energy, a privacy law). It turns into a 50/50 split with the face below. Then a full face for "I'm not sure anyone is checking".
6. **Good news, 61–76 s.** A dimmed office photo with an accent "the good news" chip and a logo. A dark map with "their own **data centres**" and pins landing. A dark hub: one logo in the middle, eight sector icons round it lighting up. A white checklist card on a dimmed aerial photo, ticking item by item.
7. **Verdict, 76–82 s.** 50/50 split: on top "Overall", an accent bar with a tick ("a great move"), a plus, and a dark amber bar ("regulations managed properly") whose progress line fills. The face below.
8. **End card, 82–84.5 s.** The creator's logo on black. No comment call or follow call.

## Layout

- **Full face:** 1080×1920, selfie distance, head in the upper middle (*judged*: eyes about y 560–700).
- **Hook card:** the reference box sits at **x 186–894, y 294–586** (measured), over the hair. On Harnoor's footage keep it **above the hair** (`hook(cy=300)`, bottom edge above the head).
- **Board label line:** on a light board the label centres near **y 750** with the chip about **y 170–520** above it (*judged* from 10 fps strips); on dark boards and photos it sits at the top of the visual. The main visual fills **y 500–1500**.
- **50/50 split:** seam at **y 960**. The visual takes the top half; the face fills the lower half. Harnoor's rule applies: no crop-in, so `split()` fits the camera at scale 0.925 (hair to collar about 70% of the half) and fills the side strips with blur.
- **Words never go over the face.** On splits the label lives in the top half; on the full face only the hook card appears, above the head.

## Palette

The reference (sampled from JPEG frames, so good to a few units, *judged* where noted): a cool grey frosted board about `#E6E6E6` with a darker blurred blob low right; a near-black navy board about `#101218`; a royal blue accent about `#3A6FE8`; an amber warning chip and bar; white tiles. **Don't copy that.** Harnoor's version:

| Role | Hex |
|---|---|
| Light "mist" board | warm `#F3EFE8`, soft blue-grey blob `#D6DEE6` low right |
| Dark board | `#11131A` with a soft navy glow `#222E46` behind the centre |
| **Accent (one)** | his sky `#7CC6FF` for fills (bars, lit spokes, ticks); `#2484D6` for the accent word on light boards so it reads |
| Ink | `#221E1C` on light boards, `#ECECF0` on dark |
| Warning only | amber `#FFC850` for the "careful" chip and its progress line. Never decoration. |
| Cards and tiles | warm white `#FCFAF6`, radius 36–44, soft shadow, 3 px white hairline on photo tiles |

## Type

Fonts are matched by look, not identified.

| Role | Reference look | Kit font | Size at 1080 |
|---|---|---|---|
| Hook title | Condensed transitional serif, white on a black box, Title Case | **Instrument Serif** (`fonts/instrumentserif/`), ink on a warm white card with a short sky underline | 84 px |
| Board labels | Light neo-grotesque, lowercase, one blue word | SF Pro at weight 380 (Poppins Light off macOS) | 68–72 px |
| Chips, tile names | Same grotesque, medium | SF Pro 500 | 28–34 px |
| Document titles | Thin sans | **Instrument Serif** | 92 px |

Three sizes per reel: 84 (hook), 72 (labels), 32 (chips). Proper nouns keep capitals; labels are otherwise lowercase with no punctuation.

## Captions

**Always add running captions** (Harnoor, Dec 8, 2026, after the first two Mist Board reels, IMG_0089 and LinkedIn data, shipped without them: "remember to add captions next time"). The reference reel's caption-free look isn't used.
- **Type:** 1–3 words per caption, lowercase, SF Pro Semibold (Poppins SemiBold off macOS) at 56 px, with the key word in sky. That's a 4th size, an allowed exception to the three-size rule, and it sits below the 72 px labels so the board label still leads.
- **Colour:** white with a soft shadow on the face, dark boards and photos, and ink on the light mist board.
- **Where:**
  - full face: above the head (y ≈ 230)
  - splits: on the seam (y ≈ 960)
  - boards: in the lower band (y ≈ 1500–1600), clear of the label and the visual
- **Never** put a caption over the face.
- **No double words:** while a board label is on screen saying the same words, drop the caption for that phrase.
- **Lane:** captions get their own FCPXML lane named "Captions" (an alpha `.mov`), plus the SRT.

## Graphics (kit: `kit/mistboard.py`)

Drawn boards that hold **real things**: the real logos, real photos of the named places or people (credited), the real document. The drawn parts are the frame around them: tiles, lines, bars, ticks.

- **Hook card** (`hook()`): 4–5 words, a question, from frame 0, on its own "Title" lane.
- **Boards** (`mist()`, `night()`, `photo_board()`): light for "what" and good news, dark for systems, risks and the verdict, a dimmed real photo for place and scale. The board changes with the idea, not the sentence.
- **Context chip** (`chip()`): small white pill with a sky dot, the topic in 2–4 words. Amber dot and border for a warning.
- **Label** (`label()`): 2–4 lowercase words with one sky word, on the line as it's said.
- **Photo tile** (`photo_tile()`): rounded real photo with a white label bottom-left and an optional small tag. Up to three in a row; joined to a centre tile with sky lines for "works with".
- **Logo grid** (`tile_grid()`): 3×3 or 3×2 real app logos, landing 0.1 s apart. Samples use letter marks.
- **Hub** (`hub()`): one centre logo, 6–8 sector icons round it; spokes and icons light sky as each is named.
- **Rank bars** (`stat_bars()`): two or three bars, the subject's bar in sky with its rank number, a flag or name chip on each.
- **Map** (not in the kit; build it as an SVG in HyperFrames): the country in ink on light boards or white on dark, logos pinning in one by one.
- **Checklist card** (`checklist()`): a white document card with a serif title and 3–4 checkboxes ticking as each item is said.
- **Verdict** (`verdict()`): a sky "yes" bar with a tick, a plus, a dark "but" bar with an amber line that fills. This is the close.
- Harnoor's standing rules apply: about 6 words per board besides numbers and names, real sources only, credit real photos of public figures (official or news sources), never private people's faces, logos stay blurred until he names them, and fact-check every claim before building.

## Motion and cuts

- **Hard cut to each board**, then the elements enter with `land()`: blur 14 → 0 px, scale 0.92 → 1, opacity 0 → 1, ease-out cubic over **9 frames**. One thing moves at a time; grids stagger 3 frames per tile.
- **Into a split**, a 4–6 frame cross-dissolve (the reference's triple detections). Everywhere else hard cuts.
- **Inside a board**, change by adding: a spoke lights, a pin lands, a box ticks, a bar fills (0.4–0.6 s). Hold each finished board at least **1.5 s** after the last element lands.
- The light board drifts 2% over a shot; nothing else drifts (except in [Cards in space](#cards-in-space-25d)). No punch-ins on the face.
- **Pace:** a new board about every 3 s, something new inside it about every second. The face never comes back for more than about 6 s in a row.

## Cards in space (2.5D)

A second way to build a board: the same cards, stood up in 3D space with a camera moving past them. Harnoor approved it for Mist Board on Dec 30, 2026 after a side-by-side ("so solid"). He may ask for it as "2.5D" or "cards in space". Boards already built stay as they are, and the flat boards above are still the default.

**Use it when** a flat board would look small or empty: one page or app that needs presence, a detail inside a page, "every site does this" scale, or two things compared one after the other. Check with `python3 scripts/vedit.py look <preview.mp4>`, which lists empty and frozen seconds. **Stay flat** for checklists, bars, maps, hubs and anything with a lot to read.

| Move | Use it to | Starting values (from the approved clip) |
|---|---|---|
| **Push-in** | Go from a page to the detail he names | 1.0 s `glide`, camera z 120 → 640, x and y onto the detail. Card tilt goes to 0, so the text reads flat |
| **Pull-back** | Show that one card is one of many | 1.15 s `glide`, camera z 640 → −1250, roll −7°, then keep drifting slowly |
| **Rack focus** | Hand over from one card to the next | 0.75 s `glide` of `focus` between cards at z 0 and z 520, aperture 0.03 (0.02 elsewhere) |
| **Parallax** | Keep a hold alive | Cards at different z, camera drifting 10–25 px a second |

- **Resting tilt:** ry 12–16° either way, rx 5–10°, turning about 1–2° a second. A card enters by rising 260–320 px over 11–12 frames with `ease`.
- **Use real pages.** Put a capture of the actual page, app or post on each card. The site cards in the approved clip were drawn placeholders, so don't reuse them. Capture at 2–3× the drawn width so a push-in stays sharp, and crop out private tabs, emails and keys. Post cards stay whole.
- **One camera move at a time**, and let it settle before the next. Hold anything to be read for 1.5 s, near face-on and in focus.
- **Inside these boards only**, camera moves and drift replace "nothing else drifts" and the 9-frame `land()`. Cuts between boards, palette, type, labels, captions and sound stay the same.
- **Captions stay clear.** Fade the scene into the mist colour between y 1330 and 1480, and run the usual captions below that on their own lane.
- **Final Cut:** `scripts/stage.py` draws opaque frames, so each space board is one full-frame clip on the Boards lane. The title, captions, label and chip stay on their own lanes. A change gets a new file name.
- Cards that cross through each other don't intersect; keep them apart in z.

**Worked example.** A 5.5 s board with two real captures: the first card rises, the camera pushes in on a detail, focus racks to the second card, then it pulls back to show both. Save it in the video's folder and run it from the repo root with `python3 scripts/vedit.py py <file> page_a.png page_b.png "B03 space v1.mov"`.

```python
import sys
import numpy as np
from PIL import Image, ImageDraw
sys.path[:0] = ['scripts', '.claude/skills/mist-board-style/kit']
import mistboard as mb
from layerkit import Layer
from stage import Camera, Plane, ease, glide, shoot

def card(path, width):                                  # a real capture with rounded corners
    im = Image.open(path).convert('RGBA')
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), im.width // 26, fill=255)
    im.putalpha(mask)
    return Plane(im, width)

mix = lambda a, b, u: a + (b - a) * u
page_a, page_b, out_path = sys.argv[1:4]
a, b = card(page_a, 860), card(page_b, 760)
bg = np.asarray(mb.mist().convert('RGB'))
fade = np.clip((np.arange(1920) - 1330) / 150, 0, 1)[:, None, None]   # clear band for captions
DETAIL = (-120, -260)                                   # the spot he names on card A, from the frame centre

with Layer(out_path) as out:
    for f in range(165):
        t = f / 30
        rise, push = ease(f / 12), glide((t - .7) / 1.0)
        rack, back = glide((t - 2.1) / .75), glide((t - 2.9) / .9)
        x = mix(mix(0, DETAIL[0], push), 300, rack)     # push in on A, then slide over to B
        y = mix(mix(60, DETAIL[1], push), -200, rack)
        z = mix(mix(120, 640, push), 690, rack)
        cam = Camera(mix(x, -110, back) + 12 * t, mix(y, 170, back), mix(z, -1250, back),
                     focus=mix(520 * rack, 260, back), aperture=mix(.03, .012, back))
        items = [(b, dict(x=mix(900, 330, rack), y=-200, z=520, ry=12 - t, rx=5)),
                 (a, dict(x=mix(0, -330, rack), y=(1 - rise) * 300 + 180 * rack, z=0, ry=(-14 + 2 * t) * (1 - push * (1 - rack)), rx=6 * (1 - push)))]
        frame = shoot(bg, items, cam)
        out.write(Image.fromarray((frame * (1 - fade) + np.array(mb.MIST) * fade).astype(np.uint8)))
```

## Sound

**Measured on Dec 7, 2026 from the full mix only** (no stem split, nobody listened).

| Thing | Number |
|---|---|
| Mix | −14.2 LUFS, loudness range 3.9 LU |
| Voice | 173 wpm, sentence pauses of 0.3–0.7 s left in |
| Between sentences | Pauses read **−24 to −38 dBFS** RMS against about −16 to −18 dBFS for speech, and the first 0.2 s before speech reads −44 dBFS: points to **a quiet bed, roughly 15–20 dB under the voice** (*judged*). |
| Transitions | A −13 dBFS read at 19.0 s, on a board change with no word peak: likely a soft whoosh on some board changes (*judged*). |
| End | The end card is digital silence (−180 dBFS): the bed stops with the last word. |

How to mix this style:

- **Voice:** −14 LUFS, range ≤3 LU, high-pass 80–100 Hz, levelled before the music goes in. Trim pauses over 0.3 s inside sentences; keep up to 0.4 s at the board changes so each board has a beat to land.
- **Music:** one bed, 18 LU under the voice (22 LU for sponsored posts, Epidemic Sound). Picks from `~/Music/Ocular_Sounds/_Harnoor beds/`: a calm mid-tempo bed ("Proof Stack explainer - steady mid - 90bpm D major" first). Line a bar up with the cut to the first board. End it with a reverb tail on the verdict (README, **Ending background music**), never a hard cut.
- **SFX (4 sounds, from `~/Music/Ocular_Sounds/`, search each pack's `Metadata Import.csv`):**
  - **Soft whoosh** on a change of board type (light to dark, board to split): the Shift or Swell "air" whooshes, short.
  - **Glass tick** for a tile, pin or spoke landing: Utility touchscreen singles at −28 dB, at most one per group (on the first tile, not each).
  - **Check** for each checklist tick: a Utility click.
  - **Low swell** under the verdict bar filling: Swell, 1 s.
- **Cap:** 8 sounds a minute. None on face cuts, label changes or the hook.
- **Final mix:** −14 LUFS / −1 dBTP.

## Premium polish

Applies [What makes it premium](../../../README.md#what-makes-it-premium):

- **Show the real thing inside the drawing:** real logos, real photos, the real document's title. Drawn boards are frames for them; ideas with no real screen get a drawn icon.
- **One accent:** sky, on one thing per board (the accent word, the lit spoke, the subject's bar). Amber only for a warning.
- **Three type sizes** (84 / 72 / 32) and one grotesque plus one serif.
- **Entrances settle within 9 frames**, one at a time; anything to be read holds 1.5 s.
- **Three backgrounds, three jobs:** mist for "what", dark for "how" and "careful", dimmed photo for "where" and "how many". Don't add a fourth.
- **Grade:** the face only, on the Look Grade adjustment layer on lane 1 (the warm & witty LUT is fine). Boards and photo boards sit above it and aren't graded.
- **End frame worth a screenshot:** the verdict split, both bars up, the face below. Harnoor's own end card (if any) after it, under 2 s.

## FCPXML lanes (layer everything)

Every overlay is its own connected clip on its own named lane so Harnoor can disable, re-time or edit any one in Final Cut:

1. Lane 1: **Look Grade** (adjustment layer with the Custom LUT).
2. **Title**: the hook card as an alpha `.mov`.
3. **Boards**: each board as its own clip (full frame, covers the camera), named by beat ("B03 partners hub"). Boards that build are one clip each, not split per element.
4. **Split tops**: the top-half visual as an alpha `.mov` over the camera; the camera itself gets `adjust-transform` (scale 0.925, moved down so the head sits in the lower half), changed only at cuts.
5. **Photos and logos** that Harnoor may swap get their own lane under the board's drawn layer where practical.
6. **Music** and **SFX** on their own audio lanes. Snap every offset and start to the 1/30 s grid, no "/" in names, validate against FCP's DTD.

The preview MP4 is the only full composite. Deliver FCPXML, LUT, SRT, preview, and graphics to `~/Movies/FCP/<name>-graphics/`.

## What changed from the reference

A creator's style gives the structure only. In Harnoor's builds:

- **Never copy the creator's lines**, hook, examples, end card, logo or exact boards. Write the labels from Harnoor's own script, and add at least two beats of his own (his take, his builds, a fresh example).
- **Hook card:** warm white card with ink Instrument Serif and a sky underline, above his head, instead of a white serif in a black box over the hair.
- **Palette:** warm mist instead of cool grey, his sky blue instead of royal blue, his ink `#221E1C`.
- **Splits:** his fitted 0.925 split with blurred side strips instead of the reference's full-bleed crop on the face.
- **Sound:** his Ocular palette and a bed that ends on a reverb tail.
- **End:** his own close (verdict frame, then his CTA if the reel has one) instead of a school logo card.
- List what changed in each build's `project.md`.

## Build notes

- Kit functions draw on a 1080×1920 PIL frame; a build loops frames and pipes them to ffmpeg, or the same boards are rebuilt in HyperFrames for maps and anything with many moving pins. `kit/sample.py` renders the six stills in `styles/samples/mist-board/`, the gallery screenshot and the storyboard from Harnoor's IMG_0082 camera original with placeholder tiles and a sample script.
- Run it with a Python that has Pillow (e.g. `~/Developer/video-use/.venv/bin/python sample.py <repo> <frames_dir> <out_dir>`).

## Not measured or verified

- **Nobody listened, and there was no stem split.** The bed and the whoosh come from gap levels only.
- **The fonts** are matched by look.
- **Layout shares, label positions and element timing** are read from 1 fps and 10 fps sheets, not tracked.
- **The accent and board colours** of the reference are approximate (JPEG frames).
- This is one reel, so some of it may be specific to that video rather than the creator's usual style.
