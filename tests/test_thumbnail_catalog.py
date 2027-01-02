import json
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / 'styles/thumbnails/catalog.json'
BOARD = ROOT / 'styles/thumbnails/viral-formats/viral-thumbnail-formats.excalidraw'
FACE_RULE = "Every generated thumbnail MUST use Harnoor's face from styles/thumbnails/harnoor-faces/"

NEW_SLUGS = (
    'whiteboard-doodle-split',
    'whiteboard-framework-brand',
    'floating-ui-cards-serif',
    'minimal-studio-statement',
    'highlight-pill-hockey-stick',
    'podcast-trio-banner',
    'overwhelmed-floating-icons',
    'dark-icon-pile-stamp',
    'code-wall-puzzled-logos',
    'crash-chart-slashed-logos',
    'dark-tech-collage-underline',
    'split-salary-bridge',
    'podcast-dual-logo-row',
    'github-repo-peeking-subject',
    'peeling-app-icon-reveal',
    'pointing-stacked-boxes',
    'ripped-newspaper-banner',
    'dual-portrait-center-statement',
    'whiteboard-wall-yellow-punch',
    'start-using-this-logo-chain',
    'corkboard-pinned-sign',
    'glow-node-graph-caption',
    'desk-laptop-arrow-banner',
    'copy-him-guest-box',
    'confession-underline-laptop',
    'edit-for-zero-stat-card',
    'giant-word-behind-tired',
    'held-icon-purple-pill',
    'feels-illegal-dual-icons',
    'giant-play-button-confetti',
    'holy-sht-sparkle-icon',
    'evidence-board-taped-mouth',
    'shout-over-logo-reaction',
    'timeline-pixelated-reveal',
    'mirrored-engraving-serif-line',
    'using-it-wrong-app-tiles',
    'radar-chart-two-words',
    'glowing-eye-closeup-confession',
    'held-phone-face-screen-price',
    'split-face-screen-time',
)


class ThumbnailCatalog(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(CATALOG.read_text())

    def test_catalog_lists_every_template_and_the_face_rule(self):
        ids = [t['id'] for t in self.catalog['templates']]
        self.assertEqual(len(ids), len(set(ids)))
        for needed in (
            'minimal', 'landscape-minimal', 'whiteboard', 'powerpoint', 'levels',
            'overwhelm', 'mystery-object', 'split-screen', 'triple-split-screen',
            'visual-graph', 'combine-them', 'rising-curve', 'dark-statement',
            'split-serif', *NEW_SLUGS,
        ):
            self.assertIn(needed, ids)
        self.assertIn(FACE_RULE, self.catalog['face_rule'])

    def test_no_alias_is_another_templates_id(self):
        ids = {t['id'] for t in self.catalog['templates']}
        for t in self.catalog['templates']:
            self.assertFalse((ids - {t['id']}) & set(t.get('aliases', ())), t['id'])

    def test_every_reference_is_exact_16x9_and_every_readme_exists(self):
        for template in self.catalog['templates']:
            readme = ROOT / template['readme']
            self.assertTrue(readme.is_file(), template['id'])
            refs = template.get('references') or [template['reference']]
            for rel in refs:
                path = ROOT / rel
                self.assertTrue(path.is_file(), rel)
                with Image.open(path) as im:
                    self.assertEqual(im.size, (1280, 720), rel)
                    self.assertAlmostEqual(im.size[0] / im.size[1], 16 / 9, places=5)

    def test_new_style_readmes_carry_the_face_rule_and_slug(self):
        for slug in NEW_SLUGS:
            text = (ROOT / 'styles/thumbnails' / slug / 'README.md').read_text().replace('`', '')
            self.assertIn(slug, text)
            self.assertIn(FACE_RULE, text)
            self.assertIn('never the sample creator', text)

    def test_skill_and_rules_point_at_the_catalog_and_new_slugs(self):
        skill = (ROOT / '.claude/skills/viral-thumbnail-formats/SKILL.md').read_text()
        rules = (ROOT / 'docs/rules/thumbnails.md').read_text()
        self.assertIn('styles/thumbnails/catalog.json', skill)
        self.assertIn('styles/thumbnails/catalog.json', rules)
        for slug in NEW_SLUGS:
            self.assertIn(slug, skill)
            self.assertIn(slug, rules)

    def test_excalidraw_parses_and_embeds_the_new_stills_at_16x9(self):
        board = json.loads(BOARD.read_text())
        images = [e for e in board['elements'] if e['type'] == 'image']
        for slug in NEW_SLUGS:
            file_id = 'file' + slug.replace('-', '')
            self.assertIn(file_id, board['files'])
            match = [e for e in images if e.get('fileId') == file_id]
            self.assertEqual(len(match), 1, slug)
            self.assertEqual((match[0]['width'], match[0]['height']), (640, 360))
            labels = [e.get('text') for e in board['elements'] if e['type'] == 'text']
            self.assertIn(slug, labels)

    def test_skill_sections_are_headings_in_the_skill_file(self):
        catalog = json.loads((ROOT / 'styles/thumbnails/catalog.json').read_text())
        for t in catalog['templates']:
            text = (ROOT / t.get('skill', catalog['skill'])).read_text()
            headings = [line.lstrip('# ') for line in text.splitlines() if line.startswith('#')]
            self.assertIn(t['skill_section'], headings, t['id'])

    def test_raw_feed_screenshot_is_not_in_the_repo(self):
        hits = list((ROOT / 'styles/thumbnails').rglob('*9969*'))
        hits += list((ROOT / 'styles/thumbnails').rglob('*feed*'))
        hits += list((ROOT / 'styles/thumbnails').rglob('*two-thumbnails*'))
        hits += list((ROOT / 'styles/thumbnails').rglob('*2026-12-27*'))
        hits += list((ROOT / 'styles/thumbnails').rglob('*68d00e51*'))
        self.assertEqual(hits, [])

    def test_dual_portrait_puts_harnoor_on_the_left(self):
        text = (ROOT / 'styles/thumbnails/dual-portrait-center-statement/README.md').read_text()
        self.assertIn('reacting host on the left', text)
        self.assertIn('interview guest is on the right', text)
        self.assertIn('never the sample creator', text)

    def test_whiteboard_wall_uses_harnoor_as_pointing_creator(self):
        text = (ROOT / 'styles/thumbnails/whiteboard-wall-yellow-punch/README.md').read_text()
        self.assertIn('pointing creator', text)
        self.assertIn('whiteboard-framework-brand', text)
        self.assertIn('never the sample creator', text)

    def test_copy_him_slots_use_harnoor_unless_guest_requested(self):
        for slug in ('corkboard-pinned-sign', 'copy-him-guest-box'):
            text = (ROOT / 'styles/thumbnails' / slug / 'README.md').read_text()
            self.assertIn('COPY HIM guest slot', text)
            self.assertIn('unless he says to feature the guest', text)
            self.assertIn('never the sample creator', text)

    def test_dark_icon_pile_keeps_harnoor_face_unless_faceless(self):
        text = (ROOT / 'styles/thumbnails/dark-icon-pile-stamp/README.md').read_text()
        self.assertIn('faceless variant', text)
        self.assertIn('peeking over the pile', text)

    def test_podcast_and_github_templates_place_harnoor(self):
        podcast = (ROOT / 'styles/thumbnails/podcast-dual-logo-row/README.md').read_text()
        self.assertIn('Harnoor is the host, or one of the two speakers', podcast)
        github = (ROOT / 'styles/thumbnails/github-repo-peeking-subject/README.md').read_text()
        self.assertIn("Harnoor's own face, peeking up from the bottom edge", github)
        self.assertIn('looking upward at the repo title', github)

    def test_peeling_icon_keeps_harnoor_face_unless_faceless(self):
        text = (ROOT / 'styles/thumbnails/peeling-app-icon-reveal/README.md').read_text()
        self.assertIn('faceless variant', text)
        self.assertIn('peeking in', text)
        self.assertIn('on the side', text)


if __name__ == '__main__':
    unittest.main()
