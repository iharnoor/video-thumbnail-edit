"""Clipper reels cover one whole topic in 30 seconds to 2:59."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / '.claude/skills/clipper-style'


class ClipperLength(unittest.TestCase):
    def test_every_guide_gives_the_same_range(self):
        for path in (SKILL / 'SKILL.md', ROOT / 'docs/rules/reels.md', ROOT / 'README.md'):
            with self.subTest(path=path.name):
                self.assertIn('30 seconds to 2:59', path.read_text())

    def test_storyboard_shows_an_allowed_length(self):
        stamps = re.findall(r"\('(\d+):(\d\d)', '", (SKILL / 'kit/preview.py').read_text())
        seconds = [int(m) * 60 + int(s) for m, s in stamps]
        self.assertEqual(seconds, sorted(seconds))
        self.assertTrue(30 <= seconds[-1] <= 179, seconds)


if __name__ == '__main__':
    unittest.main()
