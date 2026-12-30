# The 10x hunt

What was measured, what won and what to do next. Dec 2026, Apple M4, 10 cores, 16 GB, with other renders running at the same time. Wall time moves with that load, so CPU time comes first.

## Results

| Change | Before | After | Gain |
|---|---|---|---|
| Layers and preview together, 46 s RPN reel | 1,281 CPU s, 364 s wall | 280 CPU s, 60 s wall | **4.6x CPU, about 6x wall** |
| Its graphics layers alone | 599 CPU s, 162 s wall | 46 CPU s, 16 s wall | **13x CPU**, about 10x wall |
| Its preview alone | 682 CPU s, 203 s wall | 234 CPU s, 44 s wall | 2.9x CPU, 4.6x wall |
| Preview again, camera unchanged | 682 CPU s, 203 s wall | 107 CPU s, 20 s wall | 6.4x CPU, 10x wall |
| Colour of graphics layers | Rec. 601, untagged; pink reads (255,157,190) | Rec. 709; (255,143,190) as drawn | Bug fixed |
| A weak 13.6 s Mist Board stretch | empty 100% of the time, frozen 29% | 0%, 0% | Approved for Mist Board |
| Picking and levelling a music bed | by hand, not timed | about 1 s to rank 162 beds, 1.2 s to fit one | No honest multiple |

The old and new layer runs had very different loads, so quote the CPU figures.

A whole edit does not get 10x faster. See the next section.

## Where the time goes

Agent logs from 30 days, 1,231 active minutes, sorted by command with a rough text match:

| Work | Minutes | Share |
|---|---|---|
| Agent writing and thinking | 736 | 60% |
| Stills, sheets and checks | 166 | 14% |
| Rendering and encoding | 87 | 7% |
| Waiting for a job | 82 | 7% |
| FCPXML and validation | 71 | 6% |
| Other shell and tools | 64 | 5% |
| Transcription | 23 | 2% |

If rendering and waiting were free, an edit would be about **1.16x** faster. Rendering faster mostly buys more looks at the result and a computer that stays usable. The larger lever is less code written per video.

The old layer build spent about 94% of its CPU in the software ProRes encoder and 6% drawing. That is why the hardware encoder wins, and why GPU drawing was not worth building.

## Ready in this branch

| # | Change | Impact | Evidence |
|---|---|---|---|
| 1 | `scripts/layerkit.py`: hardware ProRes, drawing only changed frames, cached camera pieces | 4.6x less CPU on layers and preview | Timings above. On the `img0166-rpn` layers, visible pixels match at 59 dB or better and alpha differs by 1 step at most. The reviewer got 52.5 dB on a blurred translucent graphic |
| 2 | Rec. 709 graphics layers | Accent colours are right in new renders | 5 of 7 layers sampled in the graphics folders had no colour tag |
| 3 | `vedit.py look`: finds empty and frozen seconds | Catches the weakest stretches before he sees them | Flags 6 empty and 4 frozen ranges on the P-256 reel, none on three stronger videos |
| 4 | `vedit.py music`: ranked beds, lift on the hook, level set, licence checked | The bed he approved for RPN ties for first with two others | Checks below |
| 5 | `scripts/stage.py`: cards in space with a moving camera and depth of field | Largest visual change found | Side-by-side of 13.6 s. Harnoor approved it for Mist Board on Dec 30, 2026, as [Cards in space (2.5D)](../.claude/skills/mist-board-style/SKILL.md#cards-in-space-25d). Opt-in for other styles |

## Next bets, not built

| # | Change | Why | Effort |
|---|---|---|---|
| 1 | One build script driven by a plan file, with the FCPXML generated from it, in place of a copied `build.py` per video | Attacks the 60% and the 6%. Gain not measured | Large |
| 2 | One `vedit.py qa` command: checks, `look`, contact sheet and FCPXML validation | Attacks the 14% spent on checks | Medium |
| 3 | Alpha output from `stage.py` | Cards could sit over his camera as their own Final Cut lane | Medium |
| 4 | Epidemic Sound's MCP server | Wider choice than the local library, and it can cut a track so a section lands on a set time. Official docs only, not tried | Small, needs his key |

Tried and dropped: a half-size preview. It was slower than the full-size one, because resizing cost more than it saved.

## How it was measured

- **Layers and preview.** A copy of the finished `img0166-rpn` reel (46.1 s, 1,383 frames), old script against new. The two previews ran back to back. The layer runs did not: load was 12 rising to 105 for the old one and about 13 for the new one, so trust the CPU figure more than the wall figure. Old and new previews match at 38 to 41 dB.
- **Colour.** Known colours drawn, encoded, then decoded as Rec. 709. macOS video playback showed the same shift on delivered layers. It has not been checked inside Final Cut itself.
- **Emptiness and motion.** Small colour frames, five a second. Empty means over 60% of the frame is flat. Frozen means under 1% of it changes. The limits came from 14 videos sorted into strong and weak by eye, so they point at frames and don't judge taste. Percentages are the share of the video inside flagged ranges.
- **Visual prototype.** The new side also has running captions and drawn placeholder pages, so the comparison is not of the camera alone. An outside reviewer (Gemini Neon) did not find the first version clearly better at phone size. This version has bigger cards, a clean caption band and calmer framing, and has not been reviewed again.
- **Music.** BPM was exact on 10 of 10 documented beds and 60 of 65 labelled loops. 13 of 15 documented arrangement points were found. The labelled material is mostly 90 and 120 BPM, and commercial songs had no labels to check against. Building the index took 5.5 minutes once (693 CPU s); most of each later command is Python starting up. D minor beds often read as D major, so treat the key as a hint.

## Limits

- Per-video `build.py` copies in `videos/` keep the old encoder. New edits should import `layerkit`.
- Imported layers stay as they are. A colour fix on an old project needs a new file name.
- `stage.py` draws full opaque boards. It makes no alpha layers. Cards that cross through each other sort by their centres, so keep them apart.
- `look` can read textured but blank paper as full.
- The website cards in the visual prototype are drawn placeholders. A real edit should use captures of real pages.
- A track whose licence can't be proven from its name or folder is marked `unknown` and never offered for a sponsored video.
- The music index holds file names from his library, so it stays in `~/.cache/vedit/music` and out of the repo.
