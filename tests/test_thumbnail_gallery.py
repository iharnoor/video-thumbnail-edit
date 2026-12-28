import importlib.util
import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

from PIL import Image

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
        with Image.open(THUMBS / 'contact-sheet.jpg') as sheet:
            self.assertEqual(sheet.size, load_builder().sheet_size(len(self.templates)))

    def test_entry_points_lead_to_the_gallery(self):
        for name in ('README.md', 'docs/rules/thumbnails.md',
                     '.claude/skills/viral-thumbnail-formats/SKILL.md'):
            self.assertIn('styles/thumbnails/README.md', (ROOT / name).read_text(), name)

    def test_every_template_outside_the_approved_pair_is_on_the_board(self):
        texts = '\n'.join(e.get('text', '') for e in json.loads(BOARD.read_text())['elements']).lower()
        for t in self.templates:
            if t['status'] != 'approved':
                self.assertTrue(t['id'] in texts or t['label'].lower() in texts, t['id'])


if __name__ == '__main__':
    unittest.main()
