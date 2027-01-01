# Video edit fonts & styles

This repo holds Harnoor's favorite fonts, pairings, motion styles and the graphics projects built from them. See [README.md](README.md) for the full catalog.

## Start every video edit here

Read the shared rules below and the selected style's `.claude/skills/<style>/SKILL.md` before cutting. A fast turnaround still includes a layered Final Cut project, an opening title and running captions for shorts. For a revision, preserve the approved cut points and pacing unless Harnoor asks to recut.

## Load the rules for this job

Antigravity cuts a rule file at 24,000 bytes and Codex stops at 32 KB, so job-specific rules live in `docs/rules/`. Read every row that matches **before the first cut**.

| When | Read |
|---|---|
| Harnoor names a style, or you are picking one | **Which skill to load** below, then that skill's `SKILL.md` |
| He's confused, stuck or unsure which style to use | [docs/pick-a-style.md](docs/pick-a-style.md). Send him the link with 2–3 picks |
| He wants an outside, hand-drawn or avatar look, asks for style ideas, or you are adding a style | [docs/rules/styles.md](docs/rules/styles.md) |
| A script line has AI thinking, searching, connecting or building, or your last two or three graphics projects had no Thinking Orbs | **Thinking Orbs** in [docs/rules/styles.md](docs/rules/styles.md), and include an orb moment |
| 16:9, a walkthrough, a podcast, a corner cam or a screen recording with its own audio | [docs/rules/long-form.md](docs/rules/long-form.md) |
| Writing or editing FCPXML, updating a project he re-exported, replacing audio, or missing source media | [docs/rules/final-cut.md](docs/rules/final-cut.md) |
| All reels, boards, X or YouTube posts and the Edits app | [docs/rules/reels.md](docs/rules/reels.md) |
| Any thumbnail | [docs/rules/thumbnails.md](docs/rules/thumbnails.md) |
| Harnoor types "/detailed" or asks for a detailed or professional-quality pass | [.claude/skills/detailed/SKILL.md](.claude/skills/detailed/SKILL.md), on top of the rows above |

## Never skip these

- Show the action and result throughout. Use a real screen or animate the example. Avoid static narration cards.
- **No text over the face (every style).** Captions, titles, word art and emphasis words sit above the head, on a split seam or on the chest, never over the eyes or mouth. Mariah Paper's proof cards may cover the face for a moment; words never do.
- **Every short has running captions (shorts only; long form has none).** Use the chosen style's caption, on its own "Captions" lane, plus an SRT, even when the reference reel had none. Mist Board's caption spec is in its skill.
- **Every short opens with a title by 2 s (shorts only; long form gets none).** 4–5 words max, the hook in words, on its own FCPXML lane named "Title" (plus an alpha `.mov`) so Harnoor can turn it off. Look and layout per style; for RPN see "Opening title" in its [pixel variant](.claude/skills/rpn-style/references/pixel-variant.md). **If he asks for a hook line he never says on camera** ("It's over" on the Claude Mac apps reels, Dec 2026), check the transcript first, then ask: a text title only, a pickup or an avatar line. He chose the text title, so that's the default.
- **Don't crop in on his face.** On split shots his head (hair to chin) is about 70% of the lower half, with collar and shoulders in frame (his own FCP fix: scale 0.925, not 1.065). Fill side strips with blur, never zoom in to hide them. Full face pieces stay as they are. **On RPN splits (`/fast` too)** use one transform for every split piece, about scale 1.0 at (0, −30.5), with no side strips or blur (IMG_0045). **On Sky Blue Split this has been replaced by his own crop** (CMU reel, Dec 8, 2026): the camera fills the full width at scale 1.00756, position (0.159, −28.248), on every split shot. The seam trims the top of his hair and his eyes sit about 45% down the lower half. See the skill.
- **Layer everything (shorts and long form).** Every overlay is its own connected clip on its own named FCPXML lane, so Harnoor can disable, move, re-time or edit any one in Final Cut without touching the rest. That covers the title, captions, each graphics run, every chip, note and lower third, each match-cut burst, post and screenshot cards, and on long form **the corner cam too** (its own alpha `.mov` or a masked camera clip, never baked into the screen clip), with the screen recording on its own lane, punched in with `adjust-transform` on the real source where possible. Music and SFX sit on their own lanes. Never bake text or the cam into the camera or screen clip, and never merge two overlays into one clip. The preview MP4 is the only full composite.
- **Never overwrite media Final Cut has imported (every edit).** Once Harnoor has opened an FCPXML, its graphics `.mov`s (title, captions, overlays) are frozen. Final Cut keeps the copy it imported and shows a red "Missing Clip" in playback and export when a file is re-rendered under the same name. Put every change into new file names (e.g. `Title v2.mov`) and a new versioned project ("… - fixed"), then open that.
- **Fact-check before building.** Check every claim against its source first. Keep loose lines with an on-screen note, cut unsupported ones, and drop a reel whose point rests on an unsupported claim. **On long form he prefers a pickup or a cut over a note** (free-claude-code, Nov 27, 2026: he turned off 7 of 12 correction notes, re-recorded the model-name and "reuses layers" lines as a camera pickup and a voice memo, and cut the section whose demos came from a different model). So write the exact replacement lines for each wrong claim in `project.md` for him to record, and keep notes only for a name (lower third), a money figure or a price the viewer needs: 4 or fewer per long form, 2–6 s each. Where b-roll is from a different product than the line says, cut the claim; if the b-roll stays, one plain line on it (his: "this is 600B Inkling Small not mini"). Credit real photos of public figures from official or news sources, and never put private people's faces on screen. **With several takes of a line, keep the take whose claim is most accurate, not the cleanest delivery** (Software Factories: he kept "the Riemann hypothesis was solved by Claude, but with a great mathematician" over the cleaner "solved by a math genius with Claude Code").
- **Show the grade before building (every edit).** Before graphics, send a still sheet of 3–5 frames: before and after, with his face visibly brighter (skin lifted, not flat). Wait for his OK on the colour. Mix side-by-side splits with some full-screen beats instead of one layout throughout. He asked for both on the Stanislav long form (Dec 2026).
- **Catch in-sentence restarts (every edit).** ASR keeps both halves of a restart inside one sentence ("Now, when you run Claude Code, okay, when you run open source model…"). Cut to the last restart. Also drop throat-clearing tails that only point elsewhere ("That is the big crux of it. If you want to go technical, you can read this whole blog.").
- **Cut pointer lines and lines the next line proves (every edit).** Lines that only point at the screen ("this is the green, this highlighted green", "I'm gonna show you, here it is") mean nothing to the viewer: cut them. Also cut a line the very next line already proves ("his software factory is open source" right before "it has 45,000 stars on GitHub").
- **Cuts never clip a word (every edit).** End each piece at least 120 ms after the ASR word end, then run on to the next quiet point (100 ms at the noise floor). Start at the last quiet point before the onset. Pacing comes from removing gaps between phrases, never from shaving words. Check t/s/d/k/ch endings, numbers and "percent" on a waveform sheet. Reference: `.claude/skills/podcast-clips/kit/pieces.py`.
- **No "/" in Final Cut names.** Never put a "/" in an FCPXML project, event or clip name (e.g. "/sandbox"). Final Cut silently skips the import. Check with `grep 'name="[^"]*/'` before opening the file.

### Teach one useful thing in every tutorial reel

- Before cutting, finish the sentence “After watching this, I can ___.” Give each reel in a series its own answer. A tool name or a list of features leaves the lesson unfinished.
- Open with the agent, a result or a question the demo answers. Use Harnoor’s own recorded words and cut smoothly into the action. Vary the hook across the series. Ask for a short pickup only if the footage cannot carry the idea.
- Show one worked example. Let the viewer see the input, the decision or prompt, and what changes. Prefer the real screen recording. Label illustrative prompts and hypothetical outcomes clearly and keep them on separate removable layers. Keep captions faithful to the audio.
- Carry the same example through a framework. For a sponsor email, show the model, the creator’s rate card, the draft reply, the human approval rule and the mail tools as the five principles appear. For an interview skill, show the question, an answer and a follow-up that tests it.
- Give viewers a way to check their own work. If a carousel headline overflows, show the exact revision prompt. For a draft-only agent, try a message asking it to send immediately and check that the draft stays unsent.
- Watch once at phone size and normal speed. Can someone repeat the action and recognize success without pausing or reading the post description? If the answer is unclear, cut a secondary claim to make room for the example. Keep approved versions intact.

### Split screens across video styles

- **Put the supporting visual on top and Harnoor’s live camera below.** Use this order for every split screen unless Harnoor explicitly requests a different layout. It applies to opening hooks, demos, screen recordings and cutaways.
- Keep Harnoor’s original gestures and lip sync. When the upper visual changes, let the camera take continue uninterrupted. Prefer relevant moving footage above him when available.
- Keep the hook clear of both faces. Leave out “Original” and comparison labels unless requested. Position captions clear of the speaker’s mouth and the key action above.
- Check motion and sync at the start, across each visual change and at the return to full screen. For an intro-only revision, preserve the approved audio and the rest of the cut.

### Final Cut handoff checks

- Use the original camera on the spine. Connect the screen recording with its own editable crop and transform. Measure the audio offset, apply it to each source range, then check a visible command and its result near the beginning, middle and end. Keep the relevant toolbar and result in frame.
- Keep each heading line, caption phrase, background plate and graphic independently selectable. Prefer native Final Cut titles for wording changes. Keep alpha renders available for styled overlays and include an SRT for shorts. For a 1080 × 1920 Skydive-style split, start captions around 65 px, shrink long lines to fit, and check the seam and face at playback size.
- For Skydive’s vertical Basic Titles, 65 px is the design target. Start with FCPXML fontSize 36.56 (65 × 1080 / 1920) and shift the baseline down about 23 project pixels from the plate center. Scale both values for shorter type. Verify the imported titles in Final Cut’s viewer for even padding, especially the longest line and highlighted names.
- **FCPXML times sit on the frame grid.** Snap every `offset` and `start`, b-roll source starts included, to the 1/30 s grid. Otherwise FCP warns "not on an edit frame boundary" for 23.976, 29.97 or 59.94 sources and for their connected children. Validate against FCP's own `FCPXMLv1_14.dtd`. Inside an `asset-clip`, `chapter-marker`s go after the connected clips, or the DTD check fails.
- Give dialogue, music and each sound cue independent controls. Mute duplicate camera and screen audio when using cleaned dialogue.
- Open a new version and verify the actual timeline contains separate source clips, titles and audio. Check the first frame, a split shot and the reveal. A rendered preview only verifies the export.

## Which skill to load

Each skill is at `.claude/skills/<name>/SKILL.md`. Match his words here first, then load that skill before building. If your tool doesn't list these skills, open the file directly. Read any file it marks as required reading too.

| Harnoor says | Load |
|---|---|
| Explainer and most presenter-led videos | `explainer-style` |
| "My fav style", "my favorite" (for long form, Studio below), Split Stage, Nick Saraev, **Kallaway crop** (the default on split shots) | `split-stage-style` |
| RPN, "like the rpn reel", "X free things" or a tool list | `rpn-style` |
| `/fast <video>`, "do it fast", a quick RPN, fast RPN or fast reel | `fast-rpn` |
| "The cartoon style", cartoonish, the blue paper style, Toybox | `toybox-style` |
| Vlog, playful reel, trip or party footage, Golden Vlog, the Neighborsgiving style | `golden-vlog-style` |
| Sky Blue Split, "the sky blue style", the avatar-reel look, the ESP32 look | `sky-blue-split-style` |
| Dark Stage, "the mix", "split stage x proof stack", "like the Kimi reel" | `dark-stage-style` |
| Proof Stack, the "fav style.mp4" example look | `proof-stack-style` |
| Minimal Proof, "minimal captions", the Looki style, the Anthropic residency reel or style | `minimal-proof-style` |
| Warm & witty | `warm-witty-style` |
| Editorial, magazine, "the premium look" | `editorial-style` |
| Dark, cinematic, moody, "premium dark" | `dark-cinematic-style` |
| Graph Paper, "the grid explainer reel" | `graph-paper-style` |
| Mariah Paper, "the Mariah style", "the crumpled paper reel" | `mariah-paper-style` |
| Mist Board, Visual Using, "the visual-first explainer" | `mist-board-style` |
| Documentary Red, "the documentary style", "paper, black and red", "the On failure reel" | `documentary-red-style` |
| Night Terminal, "faceless tech documentary" (9:16) | `night-terminal-style` |
| Grid Card Explainer, "the numbered diagram explainer" | `grid-card-explainer-style` |
| Telepathy, Telepath UI, a gesture-driven explainer | `telepathy-style` |
| Studio, "my favorite long-form style", or a walkthrough with no style named | [docs/studio-walkthrough.md](docs/studio-walkthrough.md) |
| Screen Edit, screen-led demos and walkthroughs | `screen-edit` |
| Windows XP, XP reels, Predictions 2027 A+B | `windows-xp-style` + `screen-edit` |
| Night Desk, Typecraft, herdr, "the dark dev review look", a darker, punchier long form | `night-desk-style` |
| Clipper, Antigravity split reels, reels from technical long-form videos or walkthroughs | `clipper-style` |
| Riley, Riley Brown, "like Riley's videos", Desk Notes, a bright, friendly AI-tool video | `riley-style` |
| White Ink, Gemini switching reference, white sketches on black | `white-ink-style` |
| Sam Witteveen, Midnight Board, "the dark board", a faceless narrated 16:9 explainer | `witteveen-style` |
| Screen Share, Light Stage, Paper Podcast, Paper Explainer | the README's **Long-form styles** gallery |
| Hand drawn, doodle explainer, whiteboard, chalkboard, Vox, 3Blue1Brown, manim, animated explainer | `hand-drawn-style` |
| Huashu, "the moving paintings style", "a painting that moves", "the art history style" | `huashu-art-motion-style` |
| anidoodle, "the doodle style", "hand-drawn that draws itself", a drawing timelapse | `anidoodle-style` |
| "Animated shorts", "cartoon short", claude-animated-shorts | `animated-shorts-style` |
| Visuals look "basic", "premium visuals" or screenshots, torn paper, paper cards, "look cool" (on top of the current style) | `premium-paper-cards` |
| Avatar, AI talking-head clip, digital twin, "make me say X" | `avatar-video` |
| Match cut, match intro, image burst, a more intense opener | `match-cut-intro` |
| A podcast, interview or two-person conversation, "reels from this podcast" | `podcast-clips` |
| Any thumbnail | `viral-thumbnail-formats` |

## Picking a style

Use [Explainer](.claude/skills/explainer-style/SKILL.md) by default for most presenter-led videos, especially shorts. Reels cut from technical long-form videos use [Clipper](.claude/skills/clipper-style/SKILL.md). Keep Harnoor in a steady full-width shot with graphics over the chest below his face. This is a single camera composition. The split-screen rules only apply when a split is chosen.

Follow a named style or approved project first. Use Screen Edit for screen-led long form with the chosen look. Record the choice in project.md.
- **Screen recordings or real pages carry the proof** (tools, demos, data): Sky Blue Split, RPN, Split Stage or Dark Stage.
- **A news or explainer reel with few screens of his own:** Mist Board, Graph Paper or Proof Stack.
- **Sponsored, travel or consumer stories that UI cards can act out:** warm & witty.
- **Real posts and proof over a talking head:** Minimal Proof or Mariah Paper.
- **Vlogs and playful reels:** Golden Vlog.
- **Moody, premium or cinematic topics:** editorial or dark cinematic.
- **One quote, speech clip or short story with a turn in it:** Documentary Red.
- **A faceless narrated tech experiment with a night-desk laptop, real logs and diagram boards:** Night Terminal.
- **A presenter answering a question in numbered reasons, ivory diagram cards above the head, short dark 3D diagrams:** Grid Card Explainer.
- **Long form:** **Studio** is the creator’s favorite long-form style. For walkthroughs or “my favorite long-form style”, read [Studio](docs/studio-walkthrough.md) first. Its left portrait, wide framing, selective zooms and illustrated reveals take precedence over the classic Screen Share rules. Keep short-form preferences separate.
- **Studio charts and privacy layers.** Reveal one card per spoken step on a horizontal chart. Keep the presenter live and the app readable. In the creator’s local Final Cut edit, pair every enabled protected screen with a disabled, frame-matched private original underneath. Keep private sources out of exports and shared projects. Follow the [Studio layer map and checks](docs/studio-walkthrough.md#final-cut-layer-map).

The shared rules in this file and the premium checklist apply to every style.

## Premium checklist (applies to every style)

The README's **[What makes it premium](README.md#what-makes-it-premium)** section holds the shared rules measured from the RPN and Riley references (Nov 9, 2026), and every style skill has a **Sound** and a **Premium polish** section that applies them. Read both before an edit. In short:
- Show the real page, app or post being named; drawn visuals are for ideas with no real screen.
- Voice at −14 LUFS, range ≤3 LU on shorts and ≤5 LU on long form, levelled before the music goes in.
- One music bed at one level: 15–20 LU under the voice on shorts (22 LU for sponsors); on long form, hook and outro only and nothing under demos.
- Each style has a 3–5 sound SFX palette and a cap per minute. No sound on plain cuts, zooms or caption changes.
- Entrances settle within 10 frames, one thing moves at a time, and anything to be read holds 1.5 s.
- One accent colour, three type sizes, grade on the face only.
- End on a frame worth a screenshot.

## When making video graphics

- Pull fonts and styles from this repo first: the pairings in the README, the font files in `fonts/`, the motion references under **Favorite motion styles**, and the REA explainer style.
- **SFX come from Ocular Sounds first.** Harnoor's premium library is `~/Music/Ocular_Sounds/` (Foundation, Utility, Velocity, Shift, Mechanica, Swell, Pendulum, Cityscapes, Rainforest). Search each pack's `Metadata Import.csv` by tag instead of guessing filenames. Its loops and stems can also make a music bed when Harnoor wants Ocular-only music. **Tonal stingers:** `~/Music/Soft Piano (Tonal Sound effects)/` has 12 soft piano one-shots, one per key (`Soft Piano (C).wav` … `(B)`). Use them for soft beats: a title landing, a reveal or a stat. Pick the bed's key, or its root or fifth. Their loudness runs from −11 to −20 LUFS, so level each one and trim the tail at 2–4 s. They count toward the style's SFX cap, and the WAVs are never committed.
- **Referenced posts and clips go on screen.** When he says "this is the clip/post from X" and it isn't in the screen recording, capture the post (see the third-party rule) and show it for that line. On free-claude-code he had to add the @AlexFinn post himself (a screenshot, 14.5 s, about 82% scale, left of the corner cam). **This covers anything he names, not only posts:** on Software Factories he added a screenshot for "the reverse engineer anything deal" and his own screen recording of PhotoCraft for "I use it more than Photoshop" (one shot with a 1.47× punch-in). When the screen recording doesn't show the named thing, list each line in `project.md` and ask him for the screenshot or recording instead of leaving the old screen up.
- **Never look copied.** A style learned from a creator gives the *structure*. Every edit uses Harnoor's own surfaces: palette, cards, chapter and title treatments, motion and wording. List what changed from the reference in `project.md`. For Riley, use the **Desk Notes** look (light or dark) in [riley-style/SKILL.md](.claude/skills/riley-style/SKILL.md).
- **Face cards and badges (every style).** Centre the face using Apple Vision tracking per piece, with the whole head inside and eyes about 40% down. If it won't fit, grow the card; never stretch the picture. Put the card on the side the face looks toward, so the gaze points into the content. Don't mirror the camera to fix the gaze. Check stills at 5+ points.
- **Post and tweet cards stay whole (every style).** Show the full header (avatar, name, verified badge, @handle, date) and the full text, scaled to fit, never cropped to a 2-line fragment. Centre the card in its area. Mark the key words. Don't add a big view-count stat; at most keep the small native count. Use only the source tags accuracy needs, and no meta labels like "illustration" or "recreation" on obvious drawings.
- **Data visuals are built, not screenshotted.** Charts and lists are drawn in HyperFrames in the reel's own style, logos blurred until he names them. Screenshots are for real pages and posts (full text, never "Show more"). **Big numbers go full screen at full length** (IMG_0082, Dec 2026). When he says a huge number (a key size, a population, a dollar figure), show every digit, filling the whole frame for about 2 s, on its own lane. Check the figure first: he said "22,048-bit", but RSA-2048 is 2048 bits, which is 617 decimal digits, so the reel showed those 617 digits.
- **Names and faces of people he mentions.** ASR mishears names (Alpöge came out as "Alpogay"). Check every name against an official source (their site, company page, X profile) and use that spelling in captions, cards and the SRT; list each name with its source in `project.md`. Show a real, credited photo of a public figure he talks about when it helps (official, press or news source), never private people.
- **His own email stays visible.** Don't blur or cut Harnoor's own work email in screen recordings; it's part of demos. Still crop other people's emails, tabs, chat-history titles, notifications and every key or secret.
- **Reference reels are never copied word for word.** When a reel is built from a reference (Instagram, X and so on), borrow its structure, pacing and devices (hook type, beat order, card styles), but never its sentences, exact hook line or specific examples. Add at least a couple of original beats from Harnoor: his own take, his own builds or a fresh example. Check the script against the reference transcript and rewrite any line that reads too close.
- Talking-head shorts are 1080×1920 at 30fps, timed to the FCP `.itt` captions. Keep green-screen cards out of the face area (roughly y 460–1060); use the top band (y 80–430) or chest band (y 1110–1580).
- Deliver finished graphics to `~/Movies/FCP/<name>-graphics/` as well as the project's `renders/` folder.
