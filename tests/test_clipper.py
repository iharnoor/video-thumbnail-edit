"""The Clipper series varies by reel while preserving the demo geometry."""
import importlib.util
from pathlib import Path
import unittest

try:
    import numpy  # noqa: F401  the kit needs it
    from PIL import Image
except ModuleNotFoundError as missing:
    raise unittest.SkipTest(f'Clipper kit tests need {missing.name}')

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / '.claude/skills/clipper-style/kit/clipper.py'
spec = importlib.util.spec_from_file_location('clipper', KIT)
clipper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clipper)


class Clipper(unittest.TestCase):
    def test_batch_is_balanced_and_repeatable(self):
        reels = ['review', 'edit', 'setup', 'mobile', 'price']
        themes = clipper.choose_themes(reels, 'demo')
        self.assertEqual(themes, clipper.choose_themes(reels, 'demo'))
        for i in (0, 2):
            self.assertEqual({themes[r] for r in reels[i:i+2]}, {'xp', 'vista'})
        with self.assertRaises(ValueError):
            clipper.choose_themes(['review', 'review'], 4)

    def test_desktop_changes_without_moving_the_demo(self):
        demo = Image.new('RGB', (1000, 520), 'red')
        camera = Image.new('RGB', (1080, 748), 'blue')
        tops = []
        for theme in ('xp', 'vista'):
            frame = clipper.compose(clipper.stage('Review', theme=theme), demo,
                                    clipper.title('Check the fix'), clipper.caption('Done.'), camera)
            tops.append(frame.getpixel((500, 60)))
            self.assertEqual(frame.crop((40, 219, 1040, 739)).tobytes(), demo.tobytes())
            self.assertEqual(frame.crop((0, 1172, 1080, 1920)).tobytes(), camera.tobytes())
        self.assertNotEqual(*tops)
        with self.assertRaises(ValueError):
            clipper.stage('Review', theme='mac')

    def test_two_line_headline_clears_the_badge(self):
        badge_bottom = 846
        for phrase in ('Trim a pause', 'Can AI trim|my pauses?'):
            card_top = clipper.ORIGINS['title'][1] + clipper.title(phrase).getbbox()[1]
            self.assertGreaterEqual(card_top - badge_bottom, 14, phrase)
