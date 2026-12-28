import importlib.util
import io
import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

from PIL import Image, ImageChops, ImageStat

ROOT = Path(__file__).resolve().parent.parent
THUMBS = ROOT / 'styles/thumbnails'
GALLERY = THUMBS / 'README.md'
BOARD = THUMBS / 'viral-formats/viral-thumbnail-formats.excalidraw'


def load_builder():
    spec = importlib.util.spec_from_file_location('build_gallery', THUMBS / 'build_gallery.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ThumbnailGallery(unittest.TestCase):
    def setUp(self):
        self.templates = json.loads((THUMBS / 'catalog.json').read_text())['templates']

    def links(self):
        return re.findall(r'(?:src|href)="([^"]+)"|\]\(([^)]+)\)', GALLERY.read_text())

    def test_every_template_is_in_the_gallery_with_its_picture_and_notes(self):
        text = GALLERY.read_text()
        linked = {(THUMBS / unquote(a or b).split('#')[0]).resolve() for a, b in self.links()}
        for t in self.templates:
            self.assertIn(f"`{t['id']}`", text)
            self.assertIn(t['use_when'][0], text)
            self.assertIn((ROOT / t['reference']).resolve(), linked, t['id'])
            self.assertIn((ROOT / t['readme']).resolve(), linked, t['id'])

    def test_every_template_folder_is_in_the_catalog(self):
        known = {Path(t['readme']).parent.name for t in self.templates}
        folders = {p.parent.name for p in THUMBS.glob('*/README.md')}
        self.assertEqual(folders - known, {'harnoor-faces'})

    def test_gallery_links_resolve(self):
        for a, b in self.links():
            link = a or b
            if not link.startswith('http'):
                self.assertTrue((THUMBS / unquote(link).split('#')[0]).exists(), link)

    def test_gallery_matches_the_catalog(self):
        self.assertEqual(GALLERY.read_text(), load_builder().gallery())

    def test_contact_sheet_has_a_cell_for_every_template(self):
        builder = load_builder()
        buf = io.BytesIO()
        builder.contact_sheet().save(buf, format='JPEG', quality=88)
        buf.seek(0)
        with Image.open(buf) as expected, Image.open(THUMBS / 'contact-sheet.jpg') as sheet:
            self.assertEqual(sheet.size, builder.sheet_size(len(self.templates)))
            diff = ImageChops.difference(sheet.convert('RGB'), expected.convert('RGB'))
            for i in range(len(self.templates)):
                x = builder.GAP + i % builder.COLS * (builder.CELL_W + builder.GAP)
                y = builder.GAP + i // builder.COLS * (builder.CELL_H + builder.LABEL_H + builder.GAP)
                cell = diff.crop((x, y, x + builder.CELL_W, y + builder.CELL_H + builder.LABEL_H))
                mean = sum(ImageStat.Stat(cell).mean) / 3
                self.assertLess(mean, 3.0, f'cell {i} in contact-sheet.jpg is stale (mean diff {mean:.2f})')

    def test_entry_points_lead_to_the_gallery(self):
        for name in ('README.md', 'docs/rules/thumbnails.md',
                     '.claude/skills/viral-thumbnail-formats/SKILL.md'):
            self.assertIn('styles/thumbnails/README.md', (ROOT / name).read_text(), name)

    def test_every_template_outside_the_approved_pair_is_on_the_board(self):
        board = json.loads(BOARD.read_text())
        files = board.get('files', {})
        active = [e for e in board['elements'] if not e.get('isDeleted')]
        indices = [e['index'] for e in active if e.get('index') is not None]
        self.assertEqual(len(indices), len(set(indices)), 'duplicate element index on Excalidraw board')
        texts = [e for e in active if e.get('type') == 'text']
        images = [e for e in active if e.get('type') == 'image'
                  and e.get('fileId') in files and files[e['fileId']].get('dataURL')]
        seen_groups = {}
        for t in self.templates:
            if t['status'] == 'approved':
                continue
            names = {t['id'].lower(), t['label'].lower()}
            headings = [
                e for e in texts
                if re.sub(r'^\d+\s+', '', e.get('text', '').strip()).lower() in names
            ]
            self.assertTrue(headings, f"{t['id']}: missing active heading on Excalidraw board")
            paired = [
                im for h in headings for im in images
                if abs(im['x'] - h['x']) < 40 and 0 < im['y'] - h['y'] < 200
            ]
            self.assertTrue(paired, f"{t['id']}: missing active linked image under heading on Excalidraw board")
            for gid in paired[0].get('groupIds', ()):
                self.assertNotIn(gid, seen_groups, f"{t['id']} shares group {gid} with {seen_groups.get(gid)}")
                seen_groups[gid] = t['id']


if __name__ == '__main__':
    unittest.main()
