# Final Cut re-exports, timing and replacement media

Moved word for word from [AGENTS.md](../../AGENTS.md). The shared rules there still apply.

- **FCPXML times sit on the frame grid.** Snap every `offset` and `start`, b-roll source starts included, to the 1/30 s grid. Otherwise FCP warns "not on an edit frame boundary" for 23.976, 29.97 or 59.94 sources and for their connected children. Validate against FCP's own `FCPXMLv1_14.dtd`. Inside an `asset-clip`, `chapter-marker`s go after the connected clips, or the DTD check fails.
- **When Harnoor re-exports from Final Cut, update his project directly.** His `~/Movies/FCP Exported/<name>.fcpxmld/Info.fcpxml` is the source of truth. Keep every spine clip, in/out and offset exactly, and swap or re-time only the graphics, captions and audio lanes. Write it next to the deliverables as `<name> - updated.fcpxml`, leave his export untouched, and check that the spine matches before handing it back. Rename the project inside it (e.g. "… - title") and drop the project `uid`, so importing it adds a new project instead of colliding with his; his export already carries the Custom LUT choice, so the grade survives.
- **Adding to his re-export (Dec 11, 2026, 9cr long form).**
  - **Version:** Final Cut now exports FCPXML 1.15. To validate against the 1.14 DTD, swap only the version number in a temp copy.
  - **Swapped graphics:** point the asset at a new file name and drop its `uid`, `sig` and `bookmark`, so Final Cut imports it fresh instead of reusing the cached file.
  - **New connected clips:** attach each one to its spine clip at offset = that clip's `start` + (timeline time − its `offset`).
  - **Founder photos with no free licence:** use the company's own headshot (for example its blog author card), credited to the company, and keep a small one in a circle.
  - **Cheap premium motion:** a 2% scale keyframe on each board in the FCPXML gives a slow push-in with no re-render.
  - **"A roadmap like this" lines:** show the real, sourced path as the visual, not a generic list.
- **Missing camera originals.** If source media has gone offline, keep the FCPXML pointing at the original source times, say so up front, and use a clearly marked stopgap for previews only. When Harnoor restores the files, verify them (duration, frame count, and an audio match against the transcription sample) before repointing the media-rep, then re-render previews and stills from the real camera.
- **New audio on existing reels.** When Harnoor attaches a new voice track to his export (e.g. an Enhance Speech mixdown), treat it as replacing the camera audio. Map each reel piece onto it by source time through his clips, check sync by cross-correlation at 3+ points per reel (MP3s run about 25 ms late from encoder delay; compensate in previews, snap to the frame grid in FCPXML), and re-check every cut end on the new audio.
