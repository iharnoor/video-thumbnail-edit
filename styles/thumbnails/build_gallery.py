"""Build README.md and contact-sheet.jpg from catalog.json.

Run it after adding or changing a template: python3 styles/thumbnails/build_gallery.py
"""
import json
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FONT = ROOT / 'fonts/poppins/Poppins-Bold.ttf'
COLS, CELL_W, CELL_H, LABEL_H, GAP = 4, 480, 270, 56, 24

GROUPS = (
    ('approved', 'Approved', "Harnoor's own finished layouts. Start here when the topic fits."),
    ('for-consideration', 'For consideration',
     "Layouts he saved to try. Suggest one when it fits, or use it when he names it. "
     "They are other creators' thumbnails, so copy the layout only."),
    ('reference', 'Viral formats',
     "Ten formats and a closing example from Sam Gaudet's reel. Layout only."),
)

INTRO = """# Thumbnail templates

Every thumbnail template in this repo, on one page. Built from [catalog.json](catalog.json) by [build_gallery.py](build_gallery.py), so edit the catalog and run the script instead of editing this page.

![All {count} thumbnail templates](contact-sheet.jpg)

Pick a template by its name or by what the video needs, then open its notes. Build rules are in the [thumbnail skill](../../.claude/skills/viral-thumbnail-formats/SKILL.md). Every thumbnail uses [Harnoor's face](harnoor-faces/README.md), never the face in a reference. For the line on the image, see [Thumbnail words](thumbnail-words.md).
"""

OUTRO = """## Faces and finished thumbnails

- [Harnoor's faces](harnoor-faces/README.md): his photos and cutouts, with a [leather jacket contact sheet](leather-jacket-contact-sheet.jpg).
- [Finished thumbnails](harnoor-faces/Finished%20Thumbnails/): three he has made, to match how his face is placed.
- [Excalidraw board](viral-formats/viral-thumbnail-formats.excalidraw): the saved layouts and viral formats with short recipes.

## Add a template

1. Save the picture as `<slug>/reference.jpg`, exactly 1280×720, with notes in `<slug>/README.md`.
2. Add it to `catalog.json`. Put its short build notes in the skill's [labeled feed templates](../../.claude/skills/viral-thumbnail-formats/references/labeled-feed-templates.md), not in `SKILL.md`, which is close to its 24,000-byte limit.
3. Unless its status is `approved`, also add its heading and 640×360 still to `viral-formats/viral-thumbnail-formats.excalidraw`.
4. Run `python3 styles/thumbnails/build_gallery.py`, then `python3 -m unittest discover -s tests`.
"""


def templates():
    items = json.loads((HERE / 'catalog.json').read_text())['templates']
    unknown = {t['status'] for t in items} - {g[0] for g in GROUPS}
    if unknown:
        raise ValueError(f'no gallery group for status {sorted(unknown)}')
    return [t for status, _, _ in GROUPS for t in items if t['status'] == status]


def local(path):
    return Path(os.path.relpath(ROOT / path, HERE)).as_posix()


def gallery():
    items = templates()
    parts = [INTRO.format(count=len(items))]
    for status, title, note in GROUPS:
        rows = [f'## {title}', '', note, '', '| Thumbnail | Template | Use it for |', '| --- | --- | --- |']
        for t in items:
            if t['status'] == status:
                image, notes = local(t['reference']), local(t['readme'])
                rows.append(
                    f'| <a href="{image}"><img src="{image}" alt="{t["label"]}" width="240"></a> '
                    f'| **[{t["label"]}]({notes})**<br>`{t["id"]}` | {t["use_when"][0]} |')
        parts.append('\n'.join(rows) + '\n')
    return '\n'.join([*parts, OUTRO])


def sheet_size(count):
    rows = -(-count // COLS)
    return COLS * (CELL_W + GAP) + GAP, rows * (CELL_H + LABEL_H + GAP) + GAP


def label_font(size):
    # Basic layout on every machine: Raqm kerns, but only some Pillow builds have it.
    return ImageFont.truetype(str(FONT), size, layout_engine=ImageFont.Layout.BASIC)


def contact_sheet():
    items = templates()
    sheet = Image.new('RGB', sheet_size(len(items)), '#f6f5f1')
    draw = ImageDraw.Draw(sheet)
    for i, t in enumerate(items):
        x = GAP + i % COLS * (CELL_W + GAP)
        y = GAP + i // COLS * (CELL_H + LABEL_H + GAP)
        with Image.open(ROOT / t['reference']) as image:
            sheet.paste(image.convert('RGB').resize((CELL_W, CELL_H), Image.LANCZOS), (x, y))
        size = 24
        while size > 10 and draw.textlength(t['label'], font=label_font(size)) > CELL_W:
            size -= 1
        draw.text((x, y + CELL_H + 10), t['label'], font=label_font(size), fill='#1e1e1e')
    return sheet


if __name__ == '__main__':
    (HERE / 'README.md').write_text(gallery())
    contact_sheet().save(HERE / 'contact-sheet.jpg', quality=88)
