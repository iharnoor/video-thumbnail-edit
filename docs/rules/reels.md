# Premium reels, boards, posts and the Edits app

Moved word for word from [AGENTS.md](../../AGENTS.md). The shared rules there still apply.

For standalone reels from a technical walkthrough, use the [Clipper workflow](../../.claude/skills/clipper-style/SKILL.md#turn-a-technical-walkthrough-into-standalone-reels) even if another look is requested. Open with a spoken benefit, skip chapter numbers and show a real action through its outcome. Each reel covers its whole topic in 30 seconds to 2:59.

## Show the action throughout the reel

- Start with Harnoor on camera and, on a split, a meaningful first screen above him. Bring in a short title in free space by 2 s. Let the control, artwork or decision stay visible when the title arrives.
- Watch with captions hidden. Can you see what changed and why? If a card repeats the sentence, replace it with footage or a worked visual example. Keep captions and labels for clarity. Use the chosen style for the whole story, including the ending.
- Follow one example across the question, decision and result. Use recorded interaction for a real product. For an imagined scenario, make a concrete animation and label invented chat, figures and outcomes as examples. Hold results long enough to read.
- For [interactive Windows XP reels](../../.claude/skills/windows-xp-style/SKILL.md#interactive-reels), pair with [Screen Edit](../../.claude/skills/screen-edit/SKILL.md). Keep the desktop active after the hook. A test can fail and pass on retry, a skipped check can trigger rollback, or editing one of three similar clips can change its thumbnail. Animate the share menu and full-video preview when requested.
- Check the exported first frame, title, every action and outcome, and closing prompt at phone width. A wandering cursor, text fades and decorative zooms alone do not demonstrate an idea.

## Harnoor’s talking-head explainers

- Open on Harnoor and keep the spoken lead-in. Put the strongest defensible comparison in the title by 2 seconds. Label estimates and units so a value comparison cannot be mistaken for cash or a guaranteed benefit.
- Show the credited source near the hook. Ease from the post into the relevant chart rows, then hold long enough to read the labels and numbers. Check the rendered MP4 at phone width with captions visible. If the original type is still small, add large exact values alongside the crop.
- Give each slide one visual job. Use bars, a clock, or a diagram to explain the point. Remove sentences that repeat the narration. Keep synced captions, attribution and qualifiers that change the meaning.
- Keep the graphic above a full-width camera crop. Never fill the sides with blur. Leave a small gap above the hair and check the highest head position through the entire move. For a dark premium look, try midnight blue, ivory and restrained champagne accents with bright natural midtones.
- Review alternate takes by ear. When a thought repeats, keep the stronger complete delivery, often the later one. Check the join for clipped breaths, duplicate captions and visible jumps.
- Prefer a restrained instrumental from the authorized Epidemic Sound library. Check the opening, loudest passage and final third separately against speech. Lower the music as the arrangement builds and keep the voice stable. For quiet explainers, try 28 LU below speech at the start and 33 LU below later, then review by ear.
- Before cutting, get a second visual review of the hook, framing and transitions. Check the final render at phone size across the cuts and verify that the MP4 shows the same zooms as the Final Cut timeline.

## Other reel formats

- **Boards need colour, not grey (every style; Harnoor, Dec 11, 2026: "add some color dude don't be so boring").** Grey bars on a white or cream board read as a placeholder.
  - **Bars, chips and pills:** fill them with each company's brand colour (Jane Street, HRT, Google, Scale AI and so on), or a vivid accent gradient for generic items.
  - **The top value:** make it pop with a glow or bolder colour, and mute the rest a little.
  - **The board itself:** a tinted gradient background instead of flat cream, a coloured dot next to each name, the key title word in colour, and a soft coloured card shadow.
  - **Workflow:** restyle the board template once and re-render the stills (cheap); keep the layout, numbers and sources.
- **Premium reels and a profile open (9cr reels, Dec 11, 2026; he approved them).** Start from these when Harnoor asks for premium or high contrast:
  - **Dark boards:** light boards made the reels look cheap. Use a near-black board, white type, one sky accent, brand colour only on data bars, and real pages left as white cards. Restyle the template and re-render the stills; there's no need to recut.
  - **The push-in doesn't show in the preview:** the 2% push-in is FCPXML keyframes only, so the preview MP4 doesn't show it. Say so when you send a preview.
  - **Bed:** Ocular "RPN – tense dark driving" (120 BPM, D minor) at −12.5 dB sits about 18 LU under the voice. Slide it so its full-arrangement entry (48.0 s into the file) lands on the reveal. Stop it on the beat nearest the cut to the last full-face line, with Foundation "Gut Feeling" under it.
  - **Profile open:** when the story is about a person, he likes opening on their profile. Rebuild it as a crisp card (photo, name, headline and the key experience row; no connections, mutuals or buttons). Push in 12%, eased over 1.6 s and centred horizontally, then hard-cut to the hook at 1.8 s. Show the card once; later beats use chips. Showing a private person's face and name is his call every time: ask first. On 9cr he chose to show them.
  - **Bridge line:** when the open doesn't lead into the hook, add a text-only bridge over the card on its own "Bridge" lane (never words he didn't say), and start the title as the bridge ends, still by 2 s.
- **Edits app.** Edits can't import FCPXML. To use its licensed music, export a no-music master and drive Edits through the `metapilot-native` MCP server (`http://127.0.0.1:19501/mcp`, user scope). It only connects while Edits is open. Set the track 15–18 LU under the voice and line its drop up with the first full-screen beat. Save the project; don't export or post. Edits won't expose licensed audio for a loudness reading, so estimate the level from playback peaks and say it's an estimate. Slip the music, not the video, so the song's popular point lands on a strong beat, then check sync on frames at the start, middle and end.
- **Third-party clips from posts.** When Harnoor gives X/YouTube links, download with `yt-dlp` into the project's `assets/` and capture the post card from the platform embed (dark theme) with headless Chrome. Use short excerpts only (≤5 s a shot) for commentary, credit on screen ("VIA @HANDLE ON X" on full-bleed shots; the post header is the credit on cards), and don't use the clips' own audio under his voice. **If YouTube's bot check blocks `yt-dlp`, ask which browser he's signed in with before using its cookies.** In the meantime, build from the channel's own public thumbnails and page captures, credited (the CMU free-courses reel used @CMULearn thumbnails, Dec 2026).
- **Pick music with `vedit.py music`.** `pick --style rpn --length 46 --hook 3.2` ranks the library, `fit` writes the bed as its own file with the lift on the hook and the style's level, and `sfx "soft click"` searches the Ocular packs. Add `--sponsored` on paid videos: it offers Epidemic Sound tracks only. Listen before delivery; the ranking measures tempo, energy and level, and it can't hear taste.
- **Run `vedit.py look PREVIEW.mp4` before sending a preview.** It lists the seconds where little is on screen or nothing moves. Fix each one with a bigger real object or a change, or note in `project.md` why the hold is on purpose.
