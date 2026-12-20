# Studio

My favorite long-form style. Start here for a 16:9 software walkthrough. Keep the short-form settings separate.

![The third card turns mint while earlier cards stay checked and the last two remain hidden](../styles/screenshots/long-studio.jpg)

The example shows the artwork alone. In the edit, leave room on the left for the presenter.

## Keep the whole opening

Preserve the premise, the objection and the promised result. Remove false starts and dead pauses. A runtime target can cost the viewer the reason for the demo. The agent walkthrough kept about 47 seconds of setup and ran 20 minutes 39 seconds.

Time each insert to a spoken idea. In the reference, a laptop showed the finished output, three examples showed who could use it, five hidden cards posed the question, app windows showed the tools, and a fan of finished slides delivered the payoff. Use real results from the project. Return to the presenter between beats.

Choose a licensed instrumental with a clear pulse. The reference used Ben Elson’s *Cosmic Countdown*. Dip under the objection, swell on the promise and clear the music before the first instruction. Bring it back for the outro. Listen for masked consonants on a phone speaker.

## Let viewers follow the cursor

- On a 1920 × 1080 canvas, place a 1536 × 864 capture at (356, 108) over a soft navy, teal and blue background. Coordinates start at the top left.
- Place a rounded 368 × 460 portrait at (20, 310) with a fine light rim. The presenter should look into the app. Swap sides if needed and keep controls clear of the overlap.
- Keep the app visible through the action and its result. Use the actual recording for menus, prompts, waiting states and output. Trim repetitive waits while preserving the change of state.
- Start wide. In the reference, 76 of 91 screen shots stayed wide. The other 15 used roughly 1.15× to 1.33× for small controls. Restore the overview before navigating elsewhere.
- Leave running captions off. Use a short heading or question when it helps explain a diagram.

## Carry the opening design through every chapter

Replace rough whiteboard sketches with original diagrams. Omit creator screenshots. In the agent edit the cards return around 3:10, then carry two distinct sequences through their recaps.

1. Fan the hidden cards in over 12 frames each, staggered four frames at 30 fps. Keep the same positions every time the board returns.
2. Start a 14-frame flip about six frames before the spoken name. Lift the active card and use mint (#BAFA9E) for its edge and icon. Give it a concrete label and one short explanation.
3. Keep earlier cards checked and future ones hidden. Reveal the complete set for the recap. Reset the deck when moving from concepts to build steps.
4. Return to the app as soon as the viewer needs to perform an action. Review a late chapter alongside the opening to catch any drop in finish.

### Chart layout

Show the whole sequence horizontally so viewers can see where they are. In the reference, the first chart appears at 3:08 and returns at 3:35 for the first principle. The same layout carries all 13 chart appearances, including both recaps.

- Use a mint numeral with a white heading, such as “5 principles” or “5 build steps”. Keep the presenter live on the left.
- At 1080p, center the five cards at x = 567, 854, 1141, 1428 and 1715. Fan the outer cards slightly. Align a five-dot progress line below them at y = 811 and a short mint question at y = 914.
- Advance the line through the current step. Keep checks on completed cards and question marks on future cards. At the recap, show every answer together.

## Final Cut layer map

For the creator’s local working edit, keep a private copy of each screen shot directly under its protected version. The reference has 91 pairs. Use the same frame range, retiming, crop, scale and position for both clips. Label each pair by action so it is easy to find in the timeline index.

| Connected lane | Walkthrough | Chart |
| --- | --- | --- |
| 1 | Background | Background |
| 2 | PRIVATE • Unblurred, disabled by default | Card 1 |
| 3 | Protected, enabled by default | Card 2 |
| 4 | Screen border | Card 3 |
| 5 | Live presenter portrait | Card 4 |
| 6 | Optional action callout | Card 5 |
| 7 | | Live presenter portrait |
| 8–10 | | Native heading, native question and progress line on separate lanes |

Keep the presenter on the primary storyline. Connect narration, music and sound accents independently below it. Use alpha ProRes 4444 for flips and transparent PNG holds with FCPXML video elements. Each card can be moved or removed as a unit. Text inside a rendered card requires a new asset. The heading and question remain editable in Final Cut.

**To reveal one detail**, blade both screen layers at the start and end of the approved interval. Enable the lower segment and mask only the desired opening in the protected layer above it. Track the opening through any scrolling. For a fully cleared shot, disable the top segment for that interval. Check both cut boundaries and restore the protected state outside the interval.

## What stays visible

- Keep the creator’s display name and app greeting visible, including in Claude. Keep public newspaper content readable. Protect street addresses, email addresses, unrelated people’s details, private account identifiers and secrets.
- Show the relevant control and just enough email text to explain the action. Track the safe sentence and sign-off separately from recipient headers and quoted replies.
- If the recording only shows a sent status, preserve it. Use a separate instructional callout such as “Review first → Send”. Never imply the recording captured a click that did not happen.

## Before delivery

1. Compare each pair’s timing and framing. Check camera visibility and sync after every recut. Validate the XML, media links, frame count and chapter order.
2. Open the imported project and verify its name in the **timeline toolbar**. Selecting an event can leave an earlier cut active. Compare the first reveal and final recap with the export.
3. Review the rendered frames at full resolution, especially scrolling text, transitions and mask boundaries. OCR can flag candidates. A successful decode alone cannot certify privacy.
4. Keep raw clips and the working library local. Disabled media can still be accessed in the library. Share the reviewed MP4 or a separate sanitized project with all private clips and source references removed.
