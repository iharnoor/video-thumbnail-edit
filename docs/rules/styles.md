# Style rules

The shared rules in [AGENTS.md](../../AGENTS.md) still apply. Its **Which skill to load** table maps each name and nickname to a skill.

## Outside looks and add-ons

- **Hand-drawn looks, Huashu, anidoodle and animated shorts** are never a default: load one only when he asks for it or picks it. Show 2–3 hand-drawn categories with their sample frames; if he doesn't pick, choose one and say which. Install a tool only after its category is picked.
- **Claude Animated Shorts:** never use its bundled reference frames.
- **Avatars:** ask before any upload, likeness or voice consent, or credit spend. Never commit his face, his voice or the renders.
- **Premium paper cards** never go on Golden Vlog, whose overlays are its own.

## Suggesting or adding a style

- **"I'm confused" means send the style list.** Give Harnoor [Pick a style from here](../pick-a-style.md) with 2–3 looks that fit the video. New style sites and repos go in that file's matching table, with setup and licence notes in the README.
- **Style picker storyboards.** The README's **Style picker** has a 6-panel storyboard per style in `styles/storyboards/`. When suggesting styles, link the matching sheets. A new style gets a sheet too.
- **Every named style gets a screenshot.** When a new style is added, put a representative frame from its reference build in `styles/screenshots/<style>.jpg` (540×960 for shorts, 960×540 `long-<style>.jpg` for long form) and add it to the README's **Style gallery** (or its **Long-form styles** table) and to the style's own section.
- **The 20 animation styles.** When Harnoor wants something outside the repo styles, suggest 2–3 styles from the README's **20 animation style options** that fit the script's tone (clean, loud, tech, nostalgic or dimensional), and let Harnoor pick. If Harnoor doesn't pick, choose one and say which. Use a single style for the whole piece unless asked to mix them. Follow that style's "Build it with" recipe, then apply this repo's fonts, safe zones and delivery rules on top. The available styles are Swiss style, Kinetic type, Pop art, Flat 2D, Clay 3D, Glassmorphism, Y2K chrome, Synthwave, Risograph, Paper collage, Glitch, Particles, Neobrutalism, Bauhaus, Memphis, Vaporwave, Pixel art, Isometric, Low poly and Line art.
- **Outside styles: Huashu Art Motion and anidoodle.** Whenever you suggest lemo-opuscar below, also name the ones of these two that fit the script: `huashu-art-motion-style` (moving paintings, art history) and `anidoodle-style` (a drawing that draws itself). He picks before you load the skill.
- **Outside styles: lemo-opuscar.** When none of this repo's styles fit, or Harnoor wants a fresh or experimental look, also consider [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) ([gallery](https://lemomo-ai.github.io/lemo-opuscar/)): 59 film styles made in code, each a style prompt plus a demo film. Suggest 1–2 that fit the script next to the repo options and let Harnoor pick. Never use one by default. Install it only when he picks one: `claude plugin marketplace add lemomo-ai/lemo-opuscar`, then `claude plugin install lemo-opuscar@lemolab`. Its code is MIT, its demo films and stills are CC BY 4.0 (credit "Lemo-Opuscar by Lemomo (LemoLab)" if one is used), and its docs and prompts are CC BY-NC 4.0, with extra permission to use them in your own films. Apply this repo's fonts, safe zones, caption rules and delivery rules on top.

## Thinking Orbs

- **Use particle orbs some of the time.** In roughly one out of every three or four graphics projects, or whenever a script beat talks about AI thinking, searching, connecting or building, include at least one [Thinking Orbs](https://github.com/Jakubantalik/thinking-orbs) moment. Good spots: an "AI is working" beat, a transition between cards, a loader before a reveal, or a small orb next to a caption. Don't put orbs in every scene; they should stay a recurring accent, not the main look.
  - Match the state to the line: `searching` for scanning or reverse engineering, `connecting` for agents or networks, `solving` for a reveal, `listening` for voice, `working` as the default.
  - Orbs are monochrome. On the REA board use dark ink; in a full-screen dark scene use light ink. On green-screen overlays put the orb inside a white or dark card so it keys cleanly.
  - In HyperFrames, drive the orb engine (`src/engine/`, deterministic in `t`) from the timeline time. Don't use the React component's own clock, which won't render frame-accurately.
- **Cards in space (2.5D).** `scripts/stage.py` places a style's own cards in 3D with a moving camera and depth of field, for boards that feel small and flat. Harnoor approved it for Mist Board on Dec 30, 2026. The moves, starting values and a worked example are in [the Mist Board skill](../../.claude/skills/mist-board-style/SKILL.md#cards-in-space-25d). In every other style it is opt-in: use it only when he asks for "2.5D" or "cards in space" there, with that style's own cards, colours and type. It draws opaque boards, not alpha layers.
