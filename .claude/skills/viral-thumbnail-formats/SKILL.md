---
name: viral-thumbnail-formats
description: 'Use when Harnoor asks for a YouTube or viral thumbnail, a thumbnail style sheet, or a format by name: Minimal, Whiteboard, Powerpoint, Levels, Overwhelm, Mystery Object, Split Screen, Dark Statement, Split Serif, Podcast Trio, Rising Curve, Floating UI Cards, Highlight Pill, Icon Pile, Pointing Boxes, Code Wall, Crash Chart, Tech Collage, Salary Bridge, GitHub Repo Peek, Peeling Icon, Ripped Newspaper, Dual Portrait, Whiteboard Wall, Copy Him, Start Using This, or any other catalog template.'
---

# Viral thumbnail formats

Ten thumbnail layouts, plus the reel's closing "Combine Them" example, from Sam Gaudet ([@sam.gaudet](https://www.instagram.com/sam.gaudet/)), Instagram reel ["10/10 Viral Thumbnail Formats"](https://www.instagram.com/reel/DgklN2Cy71l/), posted 5 Dec 2026.

Load this skill when Harnoor asks for a viral thumbnail, a YouTube thumbnail, a thumbnail style sheet, or any format below by name. It specifies the still that sits on the video. It does not replace [warm & witty](../warm-witty-style/SKILL.md) or any other edit style for the reel itself.

**All templates on one page:** [styles/thumbnails/README.md](../../../styles/thumbnails/README.md).

**Pick from the catalog first.** Scan [styles/thumbnails/catalog.json](../../../styles/thumbnails/catalog.json). Match the video's point, or the slug Harnoor named, to a template `id`. Then open that template's `readme` and `reference`. The catalog covers the 11 viral formats, Rising Curve, Dark Statement, Split Serif, Podcast Trio Banner, and the labeled feed templates: `whiteboard-doodle-split`, `whiteboard-framework-brand`, `floating-ui-cards-serif`, `minimal-studio-statement`, `highlight-pill-hockey-stick`, `overwhelmed-floating-icons`, `dark-icon-pile-stamp`, `code-wall-puzzled-logos`, `crash-chart-slashed-logos`, `dark-tech-collage-underline`, `split-salary-bridge`, `podcast-dual-logo-row`, `github-repo-peeking-subject`, `peeling-app-icon-reveal`, `pointing-stacked-boxes`, `ripped-newspaper-banner`, `dual-portrait-center-statement`, `whiteboard-wall-yellow-punch`, `start-using-this-logo-chain`, `corkboard-pinned-sign`, `glow-node-graph-caption`, `desk-laptop-arrow-banner`, `copy-him-guest-box`, `confession-underline-laptop`, `edit-for-zero-stat-card`, `giant-word-behind-tired`, `held-icon-purple-pill`, `feels-illegal-dual-icons`, `giant-play-button-confetti`, `holy-sht-sparkle-icon`, `evidence-board-taped-mouth`, `shout-over-logo-reaction`, `timeline-pixelated-reveal`, `mirrored-engraving-serif-line`, `using-it-wrong-app-tiles`, `radar-chart-two-words`, and `glowing-eye-closeup-confession`.

The format stills and the Excalidraw board live in [styles/thumbnails/viral-formats/](../../../styles/thumbnails/viral-formats/). They are third-party layout examples. They are not Harnoor's thumbnails, and the faces in them are not his.

## Rising Curve · approved A/C pair

For the white background, right-facing leather jacket portrait, red headline block and three icons on a curve, follow the [Rising Curve renderer and examples](../../../styles/thumbnails/rising-curve/README.md). A tests urgency and C tests a beginner outcome. Keep the artwork fixed for headline tests.

## Dark Statement · for consideration

For news or opinion videos, consider the [Dark Statement layout](../../../styles/thumbnails/dark-statement/README.md): a dark room, his serious face on the right, one company logo and a short two-line sentence on the left. Harnoor hasn’t approved a thumbnail in it yet.

## Split Serif · for consideration

For a calm explainer or a "why" question, consider the [Split Serif layout](../../../styles/thumbnails/split-serif/README.md). Harnoor hasn’t approved a thumbnail in it yet.

**Required reading before using it:** its README has the backdrop, face, type and line specs. The headline is a white serif (Playfair Display), not Poppins, 6 words at most, split across the head. Never paste the reference's face or reuse its line.

## Podcast Trio Banner · for consideration

For a podcast or interview episode discussing a third person or company, consider the [Podcast Trio Banner layout](../../../styles/thumbnails/podcast-trio-banner/README.md). Its README has the full spec. Harnoor hasn't approved a thumbnail in it yet. Use Harnoor's face, the real guest, the real subject, and a new 3–5 word line.

## Labeled feed templates · for consideration

**Required reading before using one:** [references/labeled-feed-templates.md](references/labeled-feed-templates.md) has the build notes for each one.

**Adding a template?** Put its notes in that file, not here, and add only its slug to the catalog paragraph above. Antigravity cuts this file off at 24,000 bytes.

## His face, every thumbnail

Every thumbnail uses **Harnoor's face**. Pick the expression and the setting from [styles/thumbnails/harnoor-faces/](../../../styles/thumbnails/harnoor-faces/). Study how he already composites himself in [Finished Thumbnails](../../../styles/thumbnails/harnoor-faces/Finished%20Thumbnails/): his face large on one side, the object or the screen on the other, one short line.

The Sam Gaudet stills, the Dark Statement still, the Split Serif still, the Podcast Trio Banner still, and the labeled feed stills are style references only. Every generated thumbnail MUST use Harnoor's face from `styles/thumbnails/harnoor-faces/`. Never treat those sample faces as Harnoor, and never paste one of them in as his photo. Some references, such as the icon pile and the peeling icon, show no person. Composite his face in anyway unless he explicitly asks for a faceless variant. Each template's notes say where his face goes.

Keep each source photo at its native aspect. Do not stretch a 4:5, 3:4, 4:3, or the nearly-square shop-listing example to fill 16:9. Place him inside the 1280×720 frame, or cut him out, at the photo's own ratio.

Browse the [photo index](../../../styles/thumbnails/harnoor-faces/README.md) for filenames and pixel dimensions. Search by expression first, then by outfit or setting. Use the transparent leather jacket cutouts for quick composites. The three crops from the shop listing, Claude Code and Overhyped thumbnails include their original backgrounds.

The three finished files show the composite. Write a new line for the video in front of you. Do not reuse those old titles on a different video.

## Borrow the layout, write his line

The reel shows other creators' thumbnails so the layout is obvious. Those titles are quoted below only to describe the layout. Do not put them on his thumbnail. Do not draw a fake YouTube player, progress bar, or view count around his image.

A style learned from a creator gives the structure. His thumbnail uses his palette, his type, and a line from his own video. When a project gets one, note the format name in `project.md` and one line on what changed from the reference.

## Shared build

| Thing | Rule |
| --- | --- |
| Canvas | **16:9, 1280×720**, sRGB. YouTube thumbnail references are this size, and so is the file he ships. Design there first. |
| File | JPG under 2 MB. A 1920×1080 PNG only if he asks for a larger master. Same layout, scaled. |
| Read test | The idea has to land at **160 px** wide (the sidebar). If it doesn't, remove a word or a device. |
| Words | **6 words** on the image at most, besides numbers, years, a one-word source credit, the one-word rank labels on Levels, and small labels a template's table lists. The Levels bottom title still counts toward the six. Ideas: [Thumbnail words](../../../styles/thumbnails/thumbnail-words.md). |
| Type sizes | Three bands unless a template's table says otherwise. **Display** 96–150 px (the shout). **Secondary** 48–80 px (titles, years, captions, rank numbers). **Labels** 14–36 px (roles, diagram words, a quiet corner title, a source line). |
| Type | Poppins ExtraBold (`fonts/poppins/Poppins-ExtraBold.ttf`). Poppins Black when a single word has to shout. One italic word, if asked for, is Playfair Display Italic (`fonts/playfairdisplay/PlayfairDisplay-Italic[wght].ttf`). Serif headlines have no outline: Split Serif, Floating UI Cards + Top Serif and Mirrored Engravings in white, Whiteboard Framework + Brand Header in navy. Use Playfair Display, or Instrument Serif. |
| Accent | One. Sticky yellow `#FFE066` (ink on it `#221E1C`), sky `#7CC6FF` on a dark field, or tomato `#FF5D4A` for a single CTA block. A labeled template's Typography and colour table overrides every type, size, accent and field rule in this file. |
| Field | Dark formats use `#0E0E0E`. Light formats use `#FFFFFF`. White type is `#FFFFFF`. |
| Margin | 40 px. Nothing important in the bottom-right **200×80**, where a duration chip sits on some YouTube surfaces. |
| Face | Harnoor's face, from `styles/thumbnails/harnoor-faces/`. Type sits beside the face or in a band that clears the eyes and mouth. It never crosses them, except the mouth tape in `evidence-board-taped-mouth`. |
| Chrome | No logo lockup, no fake player, no "NEW" badge, no duration chip, unless that format's recipe lists it. |

Pick one format for the thumbnail. Combine Them is the only mix, and it takes three devices at most.

| The video's point | Format |
| --- | --- |
| A number, a time, a short promise | Minimal |
| A place, a person, a scene | Landscape Minimal |
| A system of ideas | Whiteboard |
| A trend told with one chart | Powerpoint |
| A ranking | Levels |
| A complaint about clutter or tools | Overwhelm |
| A product, a pill, a secret in the hand | Mystery Object |
| Two eras, or a before and after | Split Screen |
| Three pictures and a command | Triple Split Screen |
| A process or a chain | Visual Graph |
| A summary that needs more than one device | Combine Them |
| A calm why or explainer, studio portrait | Split Serif |
| News or opinion, one serious sentence | Dark Statement |
| Podcast or interview discussing a third person or company | Podcast Trio Banner |
| Categories drawn as doodles, split uppercase headline | Whiteboard Doodle Split |
| Numbered whiteboard method, prestige header | Whiteboard Framework + Brand Header |
| Checklist and tracker cards, serif headline | Floating UI Cards + Top Serif |
| One blunt two-line studio statement | Minimal Studio Statement |
| Compounding skill, red highlight and hockey-stick curve | Highlight Pill + Hockey-Stick Graph |
| Tool fatigue, exhausted creator, floating app icons | Overwhelmed Creator + Floating Icons |
| App-store clutter or AI slop, dark icon pile and stamp | Dark Icon Pile + Tilted Stamp |
| Puzzled take, code wall, floating tool logos | Code Wall + Puzzled Creator + Floating Tech Logos |
| Crash chart, slashed logos, red highlight word | Crash Chart + Slashed Big-Tech Logos + Red Highlight Word |
| Tech stack collage, underlined top headline | Dark Tech Collage + Top Underlined Headline |
| Before/after salary jump on a split screen | Split Before/After Salary Bridge |
| Two-host podcast, logo row, red CTA | Two-Host Podcast + Logo Row + Red CTA Box |
| GitHub repo proof, subject peeking up | GitHub Repo Proof + Peeking Subject |
| Behind-the-scenes, peeling app icon, giant word behind | Peeling App Icon Reveal + Giant Word Behind |
| Future list or ranking, pointing subject and stacked white/red boxes | Pointing Subject + Stacked White/Red Text Boxes |
| Ignore the noise around a new model, ripped newspaper and purple highlight | Ripped Newspaper + Highlighted Top Banner |
| Interview episode, two portraits and a centre statement | Dual-Portrait Center Statement + Brand Credibility |
| Framework wall, pointing creator, yellow punch word | Whiteboard Wall + Pointing Creator + Yellow Punch Word |
| Start-using-this hook, logo chain, rising chart | Start Using This + Logo Chain + Rising Chart |
| Copy-this-person hook on a corkboard sign | Corkboard Pinned Sign + COPY HIM |
| Graph method, glow nodes, bottom caption | Glow Node Graph + Bottom Caption |
| Desk laptop, arrow, orange highlight banner | Desk Laptop + Arrow + Highlight Banner |
| Copy-this-builder, guest left, orange HIM box | Copy Him Guest + Orange Box |
| Confession line, orange underline, laptop arrow | Confession Underline + Laptop Arrow |
| Case against one tool, taped mouth, evidence board | Evidence Board + Taped Mouth Word |
| Strong opinion on one company, shout above its logo | Two-Line Shout + Logo + Side Reaction |
| Next step in a known history, pixelated reveal | Timeline + Pixelated Reveal + Shocked Face |
| Calm mind or habit explainer, mirrored engravings | Mirrored Engravings + Lowercase Serif Line |
| You're using these tools wrong, labelled app tiles | You're Using It Wrong + App Tiles + Laptop |
| Trade-off or skill profile, radar chart | Radar Chart + Two-Word Hook |
| Blunt confession, extreme eye closeup, glowing iris | Glowing Eye Closeup Confession |
| Approved white tutorial pair, right-facing portrait | Rising Curve |

## 1 — Minimal

Black field, a tight face, a few words on each side. The reel's example is white "I got" on the left and yellow "58 sec" on the right.

- Field `#0E0E0E`, edge to edge.
- Face centred, about 40–48% of the width. Crop from the top of the hair to the upper chest. Eyes on the vertical middle.
- Left phrase: 48 px from the left edge, vertically centred on the eyes, ~100 px, white, 1–3 words.
- Right phrase: 48 px from the right edge, same size and baseline, in the accent, 1–3 words.
- Nothing else. No border, no arrow, no source line.

## 2 — Landscape Minimal

A full-bleed landscape photograph in the 16:9 frame. The picture does the work. The reel's example is a person on a truck in open country, with the words living in the YouTube title rather than on the photo.

- The photograph fills 1280×720. No letterbox, no second picture.
- The subject is large enough to recognise at 160 px wide.
- Default is no type on the image.
- If a title is required, one line, ~36 px, in a corner that is not the subject and not the bottom-right keep-out.

## 3 — Whiteboard

Messy handwritten diagrams behind a face, and two huge words. The reel's example splits "IDIOT" and "PROOF" on either side of the head, with one-word doodles (gym, restaurant, construction) filling the white field.

- Field `#FFFFFF`.
- Face centred, chest-up, in front of the drawings.
- Two words, ~120–150 px, `#111111`, in the top third, one on each side of the head. One word per side.
- Diagrams are black line drawings with 1-word labels at 20–24 px. They can be uneven. They stay quieter than the two big words.
- One accent mark at most (a single circled icon, or one red pen). Not a second headline.

## 4 — Powerpoint

A slide, with one chart and a short title, and usually a presenter photo inset. The reel's example puts the presenter on the left, in front of an audience, and a white slide on the right: a title with one word in red, and one dark chart of two crossing curves with platform icons on the lines.

- Left ~34% is the presenter photo. Right ~66% is the slide. A thin gap or a hard edge, not a collage of windows.
- Slide ground white. The chart panel can be dark.
- Title on the slide, ~48–64 px, 3–5 words, one word in the accent.
- One chart. Axis labels are 1–2 words. No paragraph, no legend essay.
- The presenter photo is his, or a photo he has the right to use.

## 5 — Levels

Numbered rank columns and a title along the bottom. The reel's example is six columns (1–6), each with a number, a one-word role, and a portrait, a face over the middle columns, and "Start of a New Era" along the bottom with a green stroke under the first words.

- Columns run edge to edge. Six is the reference count. Use fewer only when he has fewer ranks.
- Each column: a number at ~72 px, a 1-word role under it at ~18 px, a portrait filling the rest.
- Columns step from near-black to one saturated colour, or stay one colour with the active rank in the accent.
- A chest-up face may sit in front of the middle columns. The numbers on the outer columns stay visible.
- Bottom title, ~64 px, 3–5 words. Underline one phrase with a single accent stroke. The stroke is not a full highlight block.

## 6 — Overwhelm

The clutter is the point. Dense, overlapping UI, a face in the middle, one accusation across the top. The reel's example is "You're Wasting Time" with an orange stroke under "Wasting", over a pile of app windows.

- Face centred, in front of the windows.
- One title across the top, ~96–120 px (display), white, 2–5 words. Underline one word in the accent.
- Windows overlap, slightly tilted, and cropped by the frame. Three to six is enough. More than that turns to noise even at full size.
- Show the real app when he names it. When he doesn't, use a generic window and leave the logos off.
- No second headline and no caption along the bottom.

## 7 — Mystery Object

A face, a thing held up, and a two-word claim. The reel's on-screen label is spelled **"Mistery Object"**. Use **Mystery Object** everywhere else, and keep the original spelling only when quoting the label.

The reel's example stacks white "Heals" over yellow "Everything", with a curved arrow pointing at a small object in the hand and the face on the right.

- Face on the right, about half the frame, eyes clear of type.
- Exactly two words, stacked, ~100 px, on the left. First line white. Second line in the accent.
- The object is between the words and the face, large enough to see at 160 px. One curved arrow points at it.
- The room can stay behind them, a little soft. No extra line of type.

## 8 — Split Screen

Two eras, or two sides, and one caption. The reel's example splits one face down the middle: "2027" over a stack of cash on the left, "2035" in a yellow block on the right, and "Software will die." along the bottom with the last words in yellow.

- One hard vertical split at the middle, or one face divided on the midline. Not a gradient fade.
- Each side gets a year or a 1–2 word label, ~64–80 px. The later side's label sits in an accent pill (`#FFE066` fill, `#221E1C` ink).
- Props carry the contrast. Use objects from his claim.
- Bottom caption, ~64–80 px, 3–5 words, the last words in the accent. Keep it above the bottom-right keep-out.
- A source credit, if the picture needs one, is a single small line at the top left, ~14 px. It is not a second title.

## 9 — Triple Split Screen

Three panels and a short command. The reel's example is three pictures side by side and "GET ADDICTED" across the bottom, with "ADDICTED" in a red block.

- Three equal vertical panels, edge to edge, with a hairline gap or a hard cut.
- Each panel is one picture that can be named in a word. No titles inside the panels.
- One CTA across the lower third, ~80 px, 2–3 words, white.
- One of those words sits in a solid accent block (tomato `#FF5D4A` or yellow `#FFE066`). The block is tight to the word, with about 12 px of padding.

## 10 — Visual Graph

A person, a short title, and a simple flow. The reel's example puts the person on the left and "A Reset is Coming" on the right, with "Reset" in a yellow pill, then a line through a few app icons to an end node.

- Person on the left, about 40% of the width.
- Title on the right, 2–4 words, ~64 px. One word sits in an accent pill.
- Under the title: 2–4 nodes, one thick line, one arrow, one end circle. That is the whole graph.
- A thin colour ramp on the far right is optional. No axis numbers unless the number is the point of the thumbnail.
- Nodes are simple marks (a logo he named, or a plain circle). Not a second diagram.

## Combine Them

The reel's closer, not an eleventh format. The example mixes a numbered line of stops, a whiteboard diagram along the bottom, and a short line with one word in a red block ("Keep it simple", the middle word highlighted).

- Use at most **three** devices from the formats above.
- One line of type, 2–4 words, ~72 px. One word in an accent block.
- If the mix fails the 160 px read test, drop a device before dropping the words.
- Still his line, his photo, his palette.

## Sound

Not applicable. A thumbnail has no voice, music, or sound effects, and no loudness target. If the same idea is later animated inside a reel, that reel's style skill owns the sound.

## Premium polish

Still-image rules only. The shared checklist is in the README's [What makes it premium](../../../README.md#what-makes-it-premium).

- **One accent, three sizes.** The bands in Shared build are the whole scale. One accent colour for the whole thumbnail.
- **Readable small.** It has to land at 160 px wide. If it doesn't, remove a word or a device before shrinking the type out of its band.
- **Type clears the face.** Follow the Face row in Shared build.
- **The real thing when he names it.** A chart or a window is the real page or a drawn chart in this layout, not a screenshot of someone else's thumbnail.
- **His line, his photo.** Harnoor's face, from `harnoor-faces/`. The Gaudet titles and faces stay in the viral-formats folder. The Split Serif face and line stay in `styles/thumbnails/split-serif/`. The Podcast Trio Banner faces and line stay in `styles/thumbnails/podcast-trio-banner/`. The labeled feed faces and lines stay in their own folders.
- **The file is the end frame.** 1280×720, nothing important in the bottom-right 200×80. No fake duration chip on his file. On older reference stills a small duration badge may remain, because cropping it off would break 16:9.

## References

| File | What it is |
| --- | --- |
| [styles/thumbnails/harnoor-faces/](../../../styles/thumbnails/harnoor-faces/) | His face. Native aspect. Use one of these on every thumbnail. |
| [Finished Thumbnails](../../../styles/thumbnails/harnoor-faces/Finished%20Thumbnails/) | Three finished thumbnails that already composite his face. |
| [styles/thumbnails/viral-formats/](../../../styles/thumbnails/viral-formats/) | The 10 format stills, Combine Them, an index sheet, and a short credit. Layout only. |
| [styles/thumbnails/catalog.json](../../../styles/thumbnails/catalog.json) | Machine-readable index of every thumbnail template: id, label, triggers, readme, and 1280×720 reference. Scan this first. |
| [styles/thumbnails/split-serif/](../../../styles/thumbnails/split-serif/) | Split Serif reference, 1280×720. `@claude` / Anthropic layout only. |
| [references/labeled-feed-templates.md](references/labeled-feed-templates.md) | Build notes for the labeled feed templates, with a link to each folder and its 1280×720 reference. |
| [styles/thumbnails/podcast-trio-banner/](../../../styles/thumbnails/podcast-trio-banner/) | Podcast Trio Banner, 1280×720. Third-party podcast layout only. |
| [viral-thumbnail-formats.excalidraw](../../../styles/thumbnails/viral-formats/viral-thumbnail-formats.excalidraw) | The same sheet as a board. Open it at [excalidraw.com](https://excalidraw.com) or in the Excalidraw app. Each cell has the number, the name, a short layout recipe, and the reference image at 640×360 (16:9). Dark Statement, Split Serif, Podcast Trio Banner, and the labeled feed templates sit on the same board at 640×360. |

Every reference JPEG is exactly **1280×720**. The crop is the thumbnail artwork: no presenter, no reel format label, no YouTube title, avatar, or view count, and no red progress bar. On older stills a small duration badge in the corner is leftover player chrome. Leave it. Cropping it off would break 16:9 or clip the art. Some labeled feed stills had theirs painted out; their READMEs say so. Do not stretch, pad, letterbox, or re-aspect these files. On the Excalidraw board each still sits in a 640×360 box, the same ratio, so the picture is not stretched.

## Deliver

- `thumbnail.jpg` at 1280×720, next to the video project.
- Also copy it to `~/Movies/FCP/<project>/thumbnail/` when that folder is already how the project hands him stills.
- Leave it out of the FCPXML. It is the YouTube image, not a layer in the reel.
