---
name: night-terminal-style
description: Harnoor's "Night Terminal" short-form style, learned from a reference reel (Dec 2026). A faceless 9:16 tech documentary. Voiceover over a filmed night-desk laptop, real terminal and console proof, near-black diagram boards with cyan, amber and coral labels, and night B-roll. White sentence-case captions sit in the lower third. Use when Harnoor asks for Night Terminal, "night terminal", "the night terminal style" or "faceless tech documentary" (no style is the default, so also pick it when it fits the video best). Distinct from Night Desk, which is 16:9 long form with a talking head.
---

# Night Terminal (from a reference reel)

Learned from one Instagram reel Harnoor linked on Dec 27, 2026 ([rick.theengineer, reel DhMPNIjtRe_](https://www.instagram.com/reel/DhMPNIjtRe_/)): a 176 s faceless experiment documentary. The reel, the transcript and the notes are never committed. This skill takes the techniques only: none of the footage, frames, lines, product names or the SSH / honeypot story.

No style is the default (Dec 8, 2026): use this when Harnoor asks for it, or pick it yourself when it suits the video best (see AGENTS.md, **Picking a style**).

**Core idea:** nobody is on camera. The voice tells a small experiment, the picture proves it (a laptop on a night desk, a real terminal, a real console), and a near-black board explains the mechanism with semantic colour: cyan for his own assets and positive flows, amber for outside actors and warnings, coral only for a hard stop. Best for a first-person tech experiment, a "what happens if I leave this running" reel, or a narrated walk through logs and a diagram. 60–180 s. Not for talking-head tutorials, vlogs, or a quote with a turn (that is Documentary Red). Not Night Desk: that is 16:9 long form with his face and a yellow corner cam.

Screenshot: [styles/screenshots/night-terminal.jpg](../../../styles/screenshots/night-terminal.jpg). Storyboard: [styles/storyboards/night-terminal.jpg](../../../styles/storyboards/night-terminal.jpg). Sample stills: [styles/samples/night-terminal/](../../../styles/samples/night-terminal/).

## What the reference measured

Measured on Dec 27, 2026 with ffprobe, ffmpeg loudness, frame differencing, 1 fps and 2 fps contact sheets, pixel sampling and a faster-whisper transcript. Rows marked *judged* come from reading the sheets.

| Thing | Number |
|---|---|
| Length, format | 176.03 s, 5,280 frames, 1080×1920, 30 fps |
| Speech | 499 words, **about 170 wpm**, calm. Sentence gaps usually 0.2–0.6 s. Mystery beats of **0.84–1.28 s** after a key question. |
| Shots | **43**, average hold **4.09 s**, median **3.87 s**, shortest 0.83 s (black tail), longest 10.5 s (a terminal replay) |
| Hard cuts | **18** one-frame cuts between desk, console, terminal and B-roll |
| Other changes | Creeping push-ins, a deep zoom into a log line that cross-fades into B-roll, short dissolves onto boards, horizontal slides between related boards |
| Face | **None.** Voiceover only. |
| Captions | Burned-in, sentence case, centred, about `#FAFBFF`, glyph box **40–53 px**, lower third with glyph top around **y 1415**. On a bright page the line can sit high (y ~274) with a soft dark shadow. |
| Loudness | **−14.1 LUFS** integrated, loudness range **3.2 LU**, true peak **−0.5 dBFS**, dual mono. No music bed found; pauses carry low-frequency room tone. |

## Structure (176 s reel)

The reference is one experiment told in order. Keep the shape; never keep the story.

1. **Hook, 0–8 s.** Filmed laptop terminal, then a push into the real console until the page fills the frame. The question is set up in the first two sentences.
2. **Wait, 8–32 s.** Wider desk, keyboard, laptop. A board explains the machine. A filmed desk hold on "and now, we wait" with a 1.26 s pause.
3. **Proof, 32–43 s.** Zoom into the real logs. An amber callout names the failed line. Pull back to the laptop.
4. **Mechanism, 43–72 s.** Boards for the address space, automated traffic, password sign-in and brute force, cut back to the logs between them. Cyan marks the defence that worked.
5. **Lock down, 72–90 s.** Real console firewall page, then the host firewall, then a two-check board (cyan allow, coral blocked). Pull back to the desk.
6. **Second experiment, 90–130 s.** Isolated trap, session replay, a profile board of the decoy machine, back to the terminal.
7. **Why, 130–170 s.** Night B-roll for scale, a rewards-versus-costs board, more logs, apartment windows, desk, city.
8. **Close, 170–176 s.** Pull back from the desk through a window into the night city, then black.

The shape to keep is **desk → proof → board → proof → night scale → close**. Mix filmed desk, real screens, boards and B-roll. Do not hold one layout for the whole reel.

## Layout

- **Full frame 1080×1920.** No split, no talking head, no corner cam.
- **Boards:** left-aligned at **x 90–100**. Title near y 220–260, subtitle under it, diagram in y 400–1200. Captions stay in the lower third, so boards leave y 1360–1600 clear.
- **Filmed desk:** laptop centre, lamp in the upper left, keyboard in the lower third. Slow push-ins and pull-backs. A small desk prop is fine; it is not a face.
- **Terminal:** full frame, logs readable, one callout at a time.
- **Console:** real page, full frame. Caption may move to the top band so it does not cover the UI.
- **B-roll:** server aisle, racks, night windows, city. Also used as a dimmed plate under a board.
- **Title by 2 s:** 4–5 words, the hook in words, on its own Title lane. The reference opens on a caption; Harnoor's shorts still get a title.
- **No face**, so the no-text-over-face rule has nothing to cover. Still keep captions off the log line or UI the viewer is meant to read.

## Palette

Semantic colour. Do not use coral as decoration, and do not paint a user asset amber.

| Role | Hex |
|---|---|
| Board | `#04080E` to `#00060E` |
| Terminal | `#0E0F12` |
| Desk shadow / keyboard wood | `#1B1C21` / `#523C31` |
| Night city sky | `#0A1A2E` |
| Console page / chrome | `#FDFDFD` / `#262528` |
| Board title | `#F4F4F1` / `#F4F4F2` |
| Board subtitle | `#C3CDD9` |
| **Cyan** — his assets, positive flows, IPs, specs, rewards | `#80E1DC` to `#99DDDF` |
| **Amber** — outside actors, warnings, failed attempts, costs, eyebrows | `#F1C99A` to `#F3C794` |
| **Coral** — hard stops only ("Blocked", a deny X) | `#EC9386` |
| Log highlight | `#46569B` at about 60% over the token |
| Captions | `#FAFBFF` |

## Type

Fonts are matched by look, not identified.

| Role | Reference look | Kit font | Size at 1080 |
|---|---|---|---|
| Big board title | Clean sans, white | **Inter** (`fonts/inter/`) weight ~620 | 72–81 px |
| Smaller board title | Same, white | Inter | 53–56 px |
| Subtitle | Blue-gray sans | Inter weight ~430 | 33–42 px |
| Cyan labels and numbers | Same family | Inter | 42–51 px (big numbers larger) |
| Amber eyebrow / callout | Same family | Inter | ~34 px |
| Captions | Semibold geometric sans, sentence case | **Poppins SemiBold** (`fonts/poppins/`) | 40–53 px glyph box; kit uses 46 |
| Terminal logs | Monospace | **VT323** (`fonts/vt323/`) in the kit; a real recording keeps its own face | readable at full frame |
| Opening title | Same as board titles | Inter | ~42 px, 4–5 words |

Three sizes on a board: title, subtitle, label. Captions are the fourth size, required on every short.

## Captions

- **Always on**, on a "Captions" lane, plus an SRT. Sentence case, centred, white, no pill, no karaoke, no coloured word, no bounce.
- **Lower third**, glyph top around y 1415. Soft dark shadow so the line holds on a bright page.
- **Bright pages:** keep the caption white and move it up (around y 274) when the lower third covers the UI.
- **Phrase swaps** are hard cuts on the spoken phrase, one or two short lines.
- Deliver alpha `.mov`s per phrase, plus the SRT.

## Graphics (kit: `kit/nightterminal.py`)

Show the real page, terminal or console whenever the line names it. Draw only the mechanism.

- **Desk** (`desk()`): night laptop, lamp, keyboard. In a build this is filmed footage, not the drawing.
- **Terminal** (`terminal()`, `callout_line()`): real logs. A semi-transparent blue box (`#46569B`) sits on the token being named; a thin white leader runs to an amber label. IPs on the named line go cyan.
- **Console** (`console()`): the real product page, full frame.
- **Boards:** `layers_board()`, `key_board()`, `flow_board()`, `checks_board()`, `miss_board()`, `cost_board()`. Hairline rules, thin outlines, staggered lists, one diagram per beat. Composite over a dimmed log or night plate when the board needs depth.
- **B-roll** (`aisle()`, `racks()`, `windows()`, `city()`): in a build, real night footage. The kit drawings are for samples only.
- **Big numbers** go full length, every digit, about 2 s, on their own lane. Check the figure first.
- Crop other people's emails, keys, tokens and notifications. Harnoor's own work email may stay.
- Credit real photos. Never put a private person's face on screen. This style has no face of its own.

## Motion and cuts

- **Hard cut** between desk, console, terminal and B-roll. About one every 10 s in the reference.
- **Creeping push-in** (`push()`): slow, continuous, on desk footage and screen recordings. Pull back to breathe.
- **Text portal** (`portal()`): deep zoom into a log line or JSON until it fills the frame, then cross-fade into night B-roll.
- **Boards:** hairlines draw A to B, lists stagger, numbers scale up slightly on fade-in, elements land on the spoken syllable. Entrances settle within 10 frames.
- **Whip** (`whip()`): horizontal slide between related boards, so they feel like one canvas.
- **Dissolve:** short, onto a board over logs or from a board back to the laptop.
- **Pace:** hold a shot for its sentence (about 4 s). Do not cut to a beat grid. Leave the 0.8–1.3 s mystery pause after a key question.
- **Last line:** hold 1.5 s. End on a frame worth a screenshot (the city close, or the last board).

## Sound

**From the analysis notes, whole mix only.** No stem split and nobody listened.

| Thing | Number |
|---|---|
| Mix | −14.1 LUFS, loudness range 3.2 LU, true peak −0.5 dBFS, dual mono |
| Bed | None found. Pauses are low-frequency room tone. |
| Cadence | ~170 wpm, sentence gaps 0.2–0.6 s, mystery beats 0.84–1.28 s |

How to mix this style (Harnoor's defaults, not the reference's):

- **Voice:** −14 LUFS, range ≤3 LU, high-pass 80–100 Hz. Keep the room tone. Leave the mystery pauses; trim only dead air over 0.3 s that is not a beat.
- **Music:** the reference has none. Harnoor's shorts default is one quiet bed, 18–20 LU under the voice, nothing under a log read or a console demo if the screen audio matters. "Night Desk podcast - calm low - 90bpm D minor" from `~/Music/Ocular_Sounds/_Harnoor beds/` first. If he asks for the reference mix, run voice and room tone only.
- **SFX (5 sounds, from `~/Music/Ocular_Sounds/`):**
  - **Soft air whoosh** on a portal or a whip: Foundation "Be Gentle" or a short Shift whoosh.
  - **Key click** when a log callout lands: Utility Magic Mouse, very low.
  - **Tick** when a board row or check appears: Utility touchscreen singles.
  - **Low swell** into the night B-roll scale beat: Swell, 0.5 s.
  - **Soft Piano** on the last line, in the bed's key, tail trimmed to 2–4 s.
- **Cap:** 8 a minute. None on plain cuts, push-ins or caption swaps.
- **Final mix:** −14 LUFS / −1 dBTP.

## Premium polish

Applies [What makes it premium](../../../README.md#what-makes-it-premium):

- **Four picture types, held as a system:** desk, proof, board, night B-roll. Variety comes from cutting among them, not from new layouts.
- **Show the real thing:** the console, the terminal, the page. Draw only the mechanism.
- **Semantic colour, not decoration:** cyan / amber / coral each have one job. One accent family per shot.
- **Three type sizes on a board**, plus captions.
- **Grade the filmed desk only:** lamp warm, screen readable, shadows not crushed. Send before-and-after stills first. Boards and screen recordings stay clean.
- **Entrances settle within 10 frames.** One thing moves at a time. Anything to be read holds 1.5 s.
- **End frame:** the city close or the last board, complete, no comment card. CTA in the post caption.

## Build notes

- Kit functions draw on a 1080×1920 PIL frame; `t` is seconds since the element started, `k` is 0–1 progress. Pillow only; fonts are in the repo.
- `kit/sample.py <repo>` renders the ten stills in `styles/samples/night-terminal/`, the gallery screenshot and the storyboard. All of it is drawn. The script is made up ("I traced one cache miss").
- `kit/sample.py <repo> --animatic out.mp4` also renders the sample as a silent video (needs ffmpeg). Use its `CUT` table as the template: scene, seconds, transition, length. Don't commit the MP4.
- Re-running the sample script must reproduce the same stills.

**FCPXML lanes (layer everything).** Every overlay is its own connected clip on its own named lane:

1. Spine: filmed desk, or a black plate under boards and B-roll.
2. **Look Grade** (lane 1): desk footage only.
3. **Screen**: console and terminal recordings, punched in with `adjust-transform`.
4. **B-roll**: night plates, one clip per shot.
5. **Boards**: one clip per board, named by beat.
6. **Callouts**: highlight box, leader and amber label, separate from the terminal clip.
7. **Title** and **Captions**: alpha `.mov`s.
8. **Music** and **SFX** on their own audio lanes. Snap to the 1/30 s grid, no "/" in names, validate against Final Cut's DTD.

Deliver the usual set: FCPXML, LUT, SRT, preview, and graphics to `~/Movies/FCP/<name>-graphics/`.

**What changed from the reference.** The structure is borrowed; the content never is. In Harnoor's builds:

- **His voice and his experiment.** Not this SSH / VPS / honeypot story, its lines or its products.
- **His screens.** Real console and terminal from the build, not the reference's pages.
- **His boards.** Same semantic colour and left-aligned layout; new diagrams per script.
- **Title, SRT and layered project**, which every short of his gets.
- **Drawn samples** in this repo, never a frame from the reference.
- List what changed in each build's `project.md`.

## Not measured or verified

- **Nobody listened, and there was no stem split.** Room tone is inferred from the spectrum of the pauses. Whether any effect sits under the voice is unknown.
- **The fonts** are matched by look.
- **Caption weight and family** were not matched to a file.
- **Board positions** are good to about 10 px; hex values to a few units, sampled from compressed frames.
- **Whip and portal durations** are judged from frame strips, not timed to the frame.
- **No Harnoor reel has been built in this style yet.** The kit's stills are rendered and checked; the Final Cut lane plan has not been imported.
- This is one 176 s reel, so some of it may be specific to that experiment rather than a repeatable style.
