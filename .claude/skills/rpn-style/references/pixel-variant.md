# RPN: Harnoor's pixel variant

Part of the `rpn-style` skill. **Layout** and other bold section names not found here are in its `SKILL.md`. This file wins over the reference measurements there, because it holds the decisions from Harnoor's reviews. The **Harnoor’s RPN preference** section at the top of `SKILL.md` is newer (Dec 27, 2026) and wins over this file.

## Harnoor's pixel variant (Microsoft 365 outage reel, Nov 15, 2026)

Built in `videos/msft-outage/rpn/` from a 1:34 take, cut to a 60.7 s reel. It keeps RPN's structure and has its own look. These are the final decisions after Harnoor's review:

- **Half screen, sometimes full.** About 71% split, 23% full and 6% face, chosen by meaning, not a fixed rhythm (RPN measured 71 / 22 / 7). Full-screen beats are for the proof posts, the big stat or map, the timeline and the cheat sheet.
- **Pixel type, ALL CAPS.** Captions, title cards and the cheat sheet use **Pixelify Sans** SemiBold in caps (46 px in a 72 px box). Harnoor tried lowercase and went back: "all caps was better design". **VT323** is for the terminal, source tags and sub-lines. Both are OFL, in `fonts/pixelifysans/` and `fonts/vt323/`.
  - Pixelify's "5" reads as an S ("365" looks like "36S"), so draw a plain pixel 5 on the font's digit box.
  - Turn the "fi" ligature off.
  - Render pixel type with nearest-neighbour scaling, never blurred.
  - Press Start 2P was tried first and dropped.
- **Palette:** night-CRT black with a faint pixel dot grid and **one amber accent `#FFB000`** (RPN uses green). The marks are an amber marker multiplied over the real text.
- **Facts as visuals:**
  - product tiles going dark one by one (real product icons)
  - a reports spike counting to the sourced peak
  - a pixel world map with the sourced country count
  - a held-mail queue with a 48 h clock
  - a ticking timeline from the incident start to the last fix
  - a typed terminal with the real incident IDs
  - big pixel numbers
- **Post cards: always whole.** Show the **full header** (avatar, name, verified badge, @handle, date) and the **full post text**, scaled to fit, never cropped to a 2-line fragment. **Centre** the card in its area (top half or full frame) with even margins. Mark the key words. **No big view-count pill.** Keep at most the small native count inside the post ("22M views doesn't matter").
- **No extra labels.** Don't tag drawings with "illustration (his analogy)", "recreation" and the like. Keep only what accuracy needs: the source tag on real posts and pages, and a short source line on numbers from real data (e.g. "Downdetector via Reuters"). If a drawing could pass for a real screenshot, redraw it so it's obviously drawn rather than adding a label.
- **CTA from his own line** ("send this to a friend"), not a comment keyword.
- **Face:** splits use one static shared transform near 1:1 computed from the median Apple Vision face box over all split pieces (IMG_0045, Nov 28), never below cover and never mirrored, with the hair 0–30 px under the seam (IMG_1685; IMG_0045 tucked it right at the seam — see **Layout**). *(Historical Nov 15 build: per-piece uniform scale with hair 40–70 px under the seam — superseded by IMG_1685 and IMG_0045.)*

### One accent per series, and the series so far

Use this table to continue a series. A new RPN reel starts from the one restrained green accent in **Harnoor’s RPN preference**, unless he asks for its own look.

Until Dec 27, 2026, each RPN-pixel series got its **own accent and seam**, so no two read as the same template. Those series keep them:

| Series | Accent | Seam | Twist |
|---|---|---|---|
| Microsoft 365 outage (`videos/msft-outage/rpn/`) | amber `#FFB000` | plain line | product tiles, mail queue, terminal |
| Starship ship catch (`videos/starship-catch/`) | ice cyan `#5CE1FF` | **telemetry rail**: 2 px line with ruler ticks (tall every 5th), caption box sits on it | posts play their clip **live inside the card**; big VT323 stats with a cyan glow |
| Jensen reels v2 (`videos/jensen-for-devs/reels/`) | lilac `#B49CFF` (Nvidia green is too close to RPN) | **circuit trace**: 2 px line with square solder pads every 108 px | night violet canvas, hard pixel shadows, same bed on all three |
| Outages pile-up (`videos/img1684-rpn/`) | alert red `#FF4D5E` | **cross-stitch**: a row of pixel X stitches every 36 px | DOWN chips, an outage board that pops one name at a time |
| Anthropic IPO (`videos/img1685-rpn/`) | Anthropic clay `#D97757` | **stock tape**: 2 px line with a pixel up-tick every 48 px | scrolling ticker motif, market-cap bars that climb on each number he says |
| Jellyfish paper reels (`videos/img1709-reels/`) | diff magenta `#FF5CD6` | **diff gutter**: pixel "+" and "−" alternating every 54 px | magnified callout under every paper crop (paper text is too small at phone width) |
| Riemann hypothesis (`videos/img1769-rpn/`) | chalk lime `#D4FF4F` | **critical line**: dots spaced like the first zeta zeros | the seam carries the subject; prime grid, 1859 → 2026 counter |
| Nvidia CEO return (`videos/img1805-rpn/`, `img1827-rpn/`) | boot blue `#6F8CFF` | **boot bar**: progress blocks with a pixel power glyph | the `/fast` series; IMG_1827 reused it untouched when asked for "the previous Nvidia style" |
| Software Factories pt 3, **high contrast** (`videos/img0045-rpn/`) | ultraviolet `#9B4DFF` | the series conveyor belt redrawn in white, with one ultraviolet crate and a pixel crab (Rust) | see **High-contrast variant** below; Harnoor published it |

### High-contrast variant (IMG_0045, Nov 28 2026)

Harnoor: "high contrast style edit fast". The repo had no style by that name, so it was built in the pixel family and published (`videos/img0045-rpn/`: `scripts/kit.py`, `scripts/lut.py`, `hf/index.html`). Say "high contrast".
- **Canvas:** pure-black floor `#050505` with no dot grid and a faint glow in the accent. Type is pure white `#FFFFFF`, with hard 8 px black shadows and white 4 px borders on cards and chart rows.
- **One saturated accent** (IMG_0045: ultraviolet `#9B4DFF`), used for numbers, marks, the live row's glow and stamps.
- **Captions:** Pixelify SemiBold caps on a solid black box with a 3 px white outline. **Never use Bold at caption size:** it closes the C, so "CPU" read as "OPU" and "ANTHROPIC" as "ANTHROPIO". Set words like "CPU" in VT323 in the accent, as with numbers. In HyperFrames, keep Pixelify labels at weight 600.
- **Grade** (`lut.py`): crush the blacks (toe at 0.045), add an S-curve around 0.42 and a soft shoulder above 0.80 so the skin never clips, and desaturate the shadows by 35%. It's baked into the MP4 only. His published FCP timeline had no LUT or colour effect on the camera, so the live cut was most likely ungraded. Ask whether he wants the grade on the FCP clips or prefers the camera as shot.

- **Tie the seam to the topic** (stitches for outages, ticker for an IPO, diff marks for code review, zeta zeros for Riemann). That is what keeps each series from looking like a template.
- **"Like the previous X video"** means keep that series' accent, seam, LUT, bed approach and SFX untouched and change only the cut, beats and assets.
- **Fast version:** for routine talking-head reels, use the repo's `fast-rpn` skill (typed as `/fast`): sister-reel pipeline, burst at ~2 s, 2–4 visuals, about 12 minutes.

### Opening title in the first 2 s (every RPN reel, Nov 24)

Harnoor: "put a title always when reel starts within 2 seconds … title max 4 or 5 words … in a new layer on fcp so i can edit out".
- **4–5 words max**, on screen by **2 s** (from frame 0 or the first word). It is the hook in words, taken from what he says in the first seconds.
- **Layout:** two lines sitting on the seam at the bottom of the top half. Line 1 is small (an optional logo plus a word or two); line 2 is one huge, heavy word. He can be full screen or half screen under it. Reference structure: a "SPACEX CAUGHT / STARSHIP" split frame, drawn in the series' pixel type (ALL CAPS, accent on the key word), never copied.
- **Its own lane in the FCPXML**, a connected clip named "Title", separate from the captions and graphics runs, so he can disable or delete it alone. Also export it as a ProRes 4444 alpha `.mov`.
- Captions stay clear of it while it's up; if the match-cut burst would overlap the title, move the burst a little later.

### Layers and own-built visuals (Nov 24–25)

Harnoor: "layering is important or visuals with hyperframes".
- **No "/" in any project, event or clip name.** Final Cut turns names into library folders, so "/sandbox" makes the import fail silently (Software Factories reels, Dec 1 2026). Use "sandbox"; `grep 'name="[^"]*/'` must print nothing before you open the file.
- **Everything he might want to change is its own FCPXML lane.** Camera on the spine; each graphics run (split top / full screen) a connected clip; captions their own lane; the opening "Title" its own lane with `role="Title"`; any other text (sign-off word, chips, labels over the face) the next free lane with a clear clip name; music −1, SFX −2, blur fill −3. Every text layer is a separate alpha `.mov`, never baked into the camera or merged into a graphics run. Only text printed on a real page or post card (its source tag, marks) stays inside that card.
- **Data = your own chart in HyperFrames, not a screenshot.** Budgets, rankings, prices, revenue: rebuild them in the reel's kit (floor, Pixelify/VT323, accent, white Simple Icons logos) as a HyperFrames project and render the split top. Reference: `videos/img1843-rpn/hf/`. Every company is on screen blurred from frame 0 and sharpens on the word he names it; the ones he never names stay blurred. Keep the source credit tag.
- **Pages and posts stay real screenshots**: the real page is the proof. Rebuild a post card only when the screenshot is truncated ("Show more"), with the full text read from the post itself (`videos/img1858-rpn/scripts/postcard.py`).
- **Abstract lists get real photos.** "Infrastructure, data, compute": word-cut licence-checked, credited photos (Commons etc.), one per word, over drawn icons. People he names: their face hard-cuts in on the name.

### Source screenshots: hard cut, tight crop (IMG_1684, Nov 18)

Learned from a reference reel Harnoor sent (structure only, none of its content):
- **Entry:** cut in hard on the word that names the source. No slide, scale or fade; only the marker moves.
- **Crop:** pages and articles are tight, flat, square-cornered crops of outlet + headline + dek + byline/date. **Tweets are never cropped** (whole post, native rounded edge).
- **Pile-ups:** when he lists several things (outages, companies), pop one item per name.
- **Hold:** one card per line, cut on the next named thing; key proof holds ≥1.5 s.
- **Small text:** if the page text is unreadable at phone width (papers, filings), add a magnified callout of the exact line he reads under the crop.

- **Numbers in VT323.** Pixelify's "2" reads as an "8" and its "5" as an "S", so stats and caption numbers use VT323 in the accent colour.
- **Caption height follows the framing.** On the seam for splits, y 1352 on full-screen beats, and lower (y 1500) on full-face holds if the seam height would sit on his mouth.
- **Converting a finished reel to RPN** (Jensen v2): keep the cuts, hooks and claim tables, rebuild only the look, write it as v2 beside an untouched v1.

### Object-in-hand beats: no visuals (Starship, Nov 15)

Harnoor's rule: when he holds up or points at a physical object, the shot is **full face at scale 1, whole frame, no graphics**. Captions stay, and so does the opening title when this is the first shot; keep both clear of his face and the object. The object and his hands are the visual. Move the caption above his head (about y 210) so it clears the object. Confirm each such beat on 3 stills. Splits go only on lines that aren't about the object (the event, a stat, a post). On the Starship reel that came out as about 34% split and 66% face, which is right for an object-led take.

### Harnoor's FCP pass on IMG_0045: cut and ending (Nov 28 2026)

He made these changes in FCP before publishing (his export against the delivered FCPXML: 75.03 s down to 70.67 s):
- **Start on the first word.** He trimmed 0.20 s off the head, so the source in-point went from 16.93 to 17.13 with "Rust" at 17.16. The first frame sits within a frame or two of the first word's onset, with no breath or lead-in. `cut.py`'s `start_of` reaches up to 0.2 s back; skip that on the opening piece.
- **No cheat sheet when the reel ends on a CTA.** He deleted the 2.5 s end card, so the reel ends on "…send you the repo in your DM." and the last swell was trimmed to the cut (0.43 s). On `/fast` reels that close with a comment CTA, end on the CTA. Render the cheat sheet as its own file but leave it off the timeline unless he asks.
- **Cut a number line that doesn't say what it counts.** He cut "but only 24%." (a bare number after a 0.8 s hesitation, no noun) and its tick SFX. The chart under it already showed "INPUTS MATCHED 24%". When a visual already carries the number, drop a vague or hesitant spoken version of it.
- He kept every graphics run, the title lane, the crab burst, the Anthropic post cards, both HyperFrames scenes and the repo card. He re-timed them only for the trims, with no visual changes.
