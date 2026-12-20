# Telepathy

A 9:16 motion preset inspired by [DJ Seo’s Telepathy interface demo](https://x.com/djseo/status/2134345773592760558). All graphics and tones are generated locally.

On macOS with Helvetica Neue, Python 3.10+ and FFmpeg installed, run these commands from this folder.

```sh
python3 -m venv .venv
.venv/bin/pip install 'Pillow>=11' numpy
.venv/bin/python render.py --output preview.mp4
.venv/bin/python render.py --plates --output plates.mov
.venv/bin/python render.py --overlay --output controls.mov
```

- The MP4 shows a rotating record where your footage goes and includes a synthesized score.
- **Use plates.mov for automatic switching.** Put it above a continuous camera track at normal blend. Position the camera in the bottom 1080 × 960 during split shots. The graphic covers the camera on full-screen beats.
- **Use controls.mov for custom backgrounds.** Only the UI is visible. Supply a dark backing through the meter sequence and a light backing from the text selection onward.

Both MOV modes export silent ProRes 4444 with alpha. All modes render 1080 × 1920 at 30 fps. Choose fresh output paths when revising imported media.

Copy [style.json](style.json) and pass the copy with `--config my-edit.json`. The duration retimes the entire sequence in seconds. Set half_screen to a list of start/end pairs on the nine-second reference clock. The default splits run from 0 to 1.70 and 4.28 to 6.98. All other times are full screen. For an 18-second render these cut points double. Use [] for a full-screen treatment.

Use five hex colors in left-to-right order. Keep lines short, ideally three lines of 8–14 characters. The longest line sets the type size. select_line counts from zero. The cursor follows the selected line’s measured width. The action label works best as one short verb.
