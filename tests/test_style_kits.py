"""Regression tests for the Documentary Red, Night Terminal and Grid Card Explainer drawing kits (Pillow only)."""
import importlib.util
import random
import sys
import unittest
from pathlib import Path
from unittest import mock

from PIL import Image, ImageChops, ImageDraw, ImageStat

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / '.claude/skills'


def load(skill, name, alias):
    path = SKILLS / skill / 'kit' / f'{name}.py'
    spec = importlib.util.spec_from_file_location(alias, path)
    mod = importlib.util.module_from_spec(spec)
    with mock.patch.object(sys, 'argv', ['sample.py', str(ROOT)]), mock.patch.object(sys, 'path', [str(path.parent), *sys.path]):
        sys.modules[alias] = mod
        spec.loader.exec_module(mod)
    return mod


dr = load('documentary-red-style', 'documentaryred', 'documentaryred')
nt = load('night-terminal-style', 'nightterminal', 'nightterminal')
gc = load('grid-card-explainer-style', 'gridcard', 'gridcard')
dr_sample = load('documentary-red-style', 'sample', 'dr_sample')
nt_sample = load('night-terminal-style', 'sample', 'nt_sample')
gc_sample = load('grid-card-explainer-style', 'sample', 'gc_sample')
W, H = dr.W, dr.H


def difference(a, b):
    """Mean difference per channel, 0-255."""
    stat = ImageStat.Stat(ImageChops.difference(a.convert('RGB'), b.convert('RGB')))
    return sum(stat.mean) / 3


def columns(im, test, y0, y1):
    """The x positions where any pixel between y0 and y1 passes test."""
    crop = im.convert('RGB').crop((0, y0, im.width, y1))
    px = crop.load()
    return [x for x in range(crop.width) if any(test(px[x, y]) for y in range(crop.height))]


def blocks(size=(W, H)):
    """A busy picture, so a jump in zoom shows up as a large difference."""
    rnd = random.Random(3)
    im = Image.new('RGB', (27, 48))
    im.putdata([(rnd.randrange(256),) * 3 for _ in range(27 * 48)])
    return im.resize(size, Image.BICUBIC)


class AlphaOnClearFrames(unittest.TestCase):
    """Overlays are exported as alpha .movs, so drawing on a clear frame must keep the true colour."""

    def soft_edges_keep_colour(self, frame, col):
        px = frame.load()
        box = frame.getchannel('A').getbbox()
        self.assertIsNotNone(box)
        soft = [px[x, y] for y in range(box[1], box[3], 3) for x in range(box[0], box[2], 3) if 30 < px[x, y][3] < 225]
        self.assertTrue(soft)
        for p in soft:
            for got, want in zip(p[:3], col):
                self.assertAlmostEqual(got, want, delta=12)

    def test_put_keeps_colour(self):
        for kit in (dr, nt, gc):
            lay = kit.layer()
            ImageDraw.Draw(lay).rectangle((100, 100, 200, 200), fill=(200, 40, 20, 255))
            frame = kit.put(kit.layer(), lay, alpha=.25)
            self.assertEqual(frame.getpixel((150, 150))[3], 63)
            self.soft_edges_keep_colour(frame, (200, 40, 20))

    def test_blurred_overlays_keep_colour(self):
        for kit in (dr, nt, gc):
            lay = kit.layer()
            ImageDraw.Draw(lay).rectangle((120, 120, 240, 240), fill=(200, 40, 20, 255))
            self.soft_edges_keep_colour(kit.put(kit.layer(), lay, blur=8), (200, 40, 20))
        sprite = Image.new('RGBA', (120, 120), (200, 40, 20, 255))
        self.soft_edges_keep_colour(dr.stamp(dr.layer(), sprite, 300, 300, blur=8), (200, 40, 20))

    def test_objects_keep_colour(self):
        ball = Image.new('RGBA', (120, 120), (200, 40, 20, 100))
        person = Image.new('RGBA', (W, H), (200, 40, 20, 100))
        self.soft_edges_keep_colour(dr.stamp(dr.layer(), ball, 300, 300), (200, 40, 20))
        self.soft_edges_keep_colour(dr.cutout(dr.layer(), person), (200, 40, 20))
        self.soft_edges_keep_colour(dr.disc(dr.layer(), 540, 900, 200, soft=20), dr.RED)
        self.soft_edges_keep_colour(dr.strike(dr.layer(), 100, 900, 700, 1), dr.RED)

    def test_objects_may_hang_off_the_frame(self):
        ball = Image.new('RGBA', (120, 120), (200, 40, 20, 255))
        for frame in (dr.layer(), Image.new('RGBA', (W, H), (0, 0, 0, 255)), dr.room()):
            dr.stamp(frame, ball, 0, 0)
            self.assertEqual(frame.getpixel((10, 10))[:3], (200, 40, 20))
            self.assertEqual(frame.size, (W, H))


class DocumentaryRed(unittest.TestCase):
    def test_poured_balls_fall_straight_and_clear_the_words(self):
        clear, lanes = (690, 1150), {}
        for step in range(75):
            calls = []
            with mock.patch.object(dr, 'stamp', lambda f, s, x, y, **k: calls.append((x, y, s.width / 2))), \
                    mock.patch.object(dr, 'crumple', lambda r, *a: Image.new('RGBA', (2 * r, 2 * r))):
                dr.pour(None, step / 30, front=True, clear=clear)
            self.assertTrue(calls)
            for i, (x, y, r) in enumerate(calls):
                self.assertAlmostEqual(lanes.setdefault(i, x), x, msg=f'ball {i} jumps sideways at frame {step}')
                if clear[0] - r < y < clear[1] + r:
                    self.assertTrue(x + r <= dr.MARGIN or x - r >= W - dr.MARGIN, f'ball {i} covers the words')

    def test_cutout_is_the_same_size_at_every_scale(self):
        small = Image.new('RGBA', (540, 960), (90, 90, 90, 255))
        a = dr.cutout(dr.room(), small, scale=1)
        b = dr.cutout(dr.room(), small, scale=1.001)
        self.assertLess(difference(a, b), 1)

    def test_portrait_takes_a_photo_without_alpha(self):
        dr.portrait(dr.room(), Image.new('RGB', (W, H), (90, 90, 90)), 540, 980, 340)

    def test_hero_survives_a_word_that_cannot_fit(self):
        dr.hero(dr.room(), [('unfittable' * 40, dr.WHITE, 0)], 900, max_w=20)

    def test_the_source_line_stays_in_front_of_the_person(self):
        def cover(frame, *a, **k):
            frame.paste((120, 120, 120), (0, 1000, W, H))
            return frame
        for scene in (dr_sample.hook, dr_sample.still_fails, dr_sample.dont_need, dr_sample.close):
            with mock.patch.object(dr, 'cutout', cover), mock.patch.object(dr_sample, 'person', lambda n: None):
                footer = scene(1.5).convert('L').crop((300, 1850, 780, 1886))
            lo, hi = footer.getextrema()
            self.assertGreater(hi - lo, 15, f'{scene.__name__}: the person covers the source line')


class NightTerminal(unittest.TestCase):
    def test_portal_never_shows_an_empty_edge(self):
        white = Image.new('RGB', (W, H), (255, 255, 255))
        for focus in ((540, 900), (60, 80), (1040, 1880)):
            for k in (0, .1, .3, .54, .8):
                self.assertGreater(nt.portal(white, white, k, focus).convert('L').getextrema()[0], 250, (focus, k))

    def test_portal_starts_on_the_shot_and_never_snaps_back(self):
        src, dest = blocks(), Image.new('RGB', (W, H), (40, 40, 40))
        self.assertLess(difference(nt.portal(src, dest, 0), src), 1)
        self.assertLess(difference(nt.portal(src, dest, .549), nt.portal(src, dest, .551)), 4)
        self.assertLess(difference(nt.portal(src, dest, 1), dest), 1)

    def test_portal_scales_other_source_sizes(self):
        focus = (700, 1200)
        for scale in (2.0, 0.5):
            sw, sh = round(W * scale), round(H * scale)
            src = Image.new('RGB', (sw, sh), (20, 20, 20))
            fx, fy, r = round(focus[0] * scale), round(focus[1] * scale), max(8, round(12 * scale))
            ImageDraw.Draw(src).ellipse((fx - r, fy - r, fx + r, fy + r), fill=(240, 30, 30))
            dest = Image.new('RGB', (sw, sh), (40, 40, 40))
            mid = nt.portal(src, dest, 0.5, focus)
            self.assertEqual(mid.size, (W, H))
            px = mid.getpixel(focus)
            self.assertGreater(px[0] - px[1], 150, f'scale={scale}: focus drifted ({px})')
            fade = nt.portal(src, dest, 0.8, focus)
            self.assertEqual(fade.size, (W, H))

    def test_captions_are_drawn_over_the_transition(self):
        moved = Image.new('RGB', (W, H), (60, 60, 60))
        for i, (fn, dur, how, d, name, _) in enumerate(nt_sample.CUT):
            if how in (None, 'hard'):
                continue
            after = nt_sample.CUT[i + 1][0]
            with mock.patch.object(nt, 'whip', lambda *a, **k: moved.copy()), \
                    mock.patch.object(nt, 'portal', lambda *a, **k: moved.copy()), \
                    mock.patch.object(nt, 'dissolve', lambda *a, **k: moved.copy()):
                before_mid = nt_sample.frame_at(i, dur - d + d * .2)
                after_mid = nt_sample.frame_at(i, dur - d + d * .8)
                self.assertEqual(difference(before_mid, nt_sample.captioned(moved.copy(), fn)), 0,
                                 f'{name}: outgoing caption wrong during {how}')
                self.assertEqual(difference(after_mid, nt_sample.captioned(moved.copy(), after)), 0,
                                 f'{name}: incoming caption wrong during {how}')
                self.assertGreater(difference(before_mid, moved), 0, f'{name}: caption missing before midpoint')
                self.assertGreater(difference(before_mid, after_mid), 0, f'{name}: caption did not swap at midpoint')

    def test_blocked_cross_sits_clear_of_the_word(self):
        coral = lambda p: p[0] > 150 and p[0] - p[2] > 60
        xs = [x for x in columns(nt.checks_board(1), coral, 700, 830) if W - nt.MARGIN - 320 < x < W - nt.MARGIN - 20]
        self.assertGreaterEqual(max(b - a for a, b in zip(xs, xs[1:])), 14)

    def test_callout_leader_does_not_cross_its_label(self):
        amber = lambda p: p[0] > 110 and p[0] - p[2] > 60
        for x0 in (300, 1000):                      # label to the right, then to the left
            xs = columns(nt.callout_line(Image.new('RGB', (W, H)), (x0, 900), 'No such key'), amber, 860, 990)
            self.assertGreater(min(abs(x - x0) for x in xs), 4)
            self.assertLess(max(xs), W - 20)

    def test_cyan_numbers_grow_as_they_fade_in(self):
        def width(k):
            seen = []
            with mock.patch.object(nt, 'put', lambda frame, lay, *a, **kw: seen.append(lay.getchannel('A').getbbox())):
                nt.cyan(None, '12 million', 100, 800, 64, k)
            return seen[0][2] - seen[0][0]
        self.assertLess(width(.1), width(1))


class GridCardExplainer(unittest.TestCase):
    def test_dissolve_is_linear_and_holds_the_ends(self):
        a = Image.new('RGB', (W, H), (10, 20, 30))
        b = Image.new('RGB', (W, H), (200, 40, 40))
        self.assertLess(difference(gc.dissolve(a, b, 0), a), 1)
        self.assertLess(difference(gc.dissolve(a, b, 1), b), 1)
        mid = gc.dissolve(a, b, 0.5).getpixel((10, 10))
        self.assertAlmostEqual(mid[0], 105, delta=2)

    def test_captions_sit_on_the_chest_clear_of_the_face(self):
        frame = gc.caption(Image.new('RGB', (W, H), (20, 30, 40)), 'the cache hits')
        box = ImageChops.difference(frame, Image.new('RGB', (W, H), (20, 30, 40))).getbbox()
        self.assertIsNotNone(box)
        self.assertGreater(box[1], 1000)
        self.assertLess(box[3], 1140)
        self.assertGreater(box[0], 140)
        self.assertLess(box[2], 940)

    def test_grid_card_stays_in_the_measured_box(self):
        frame = gc.presenter()
        gc.grid_card(frame, '01  ·  HIT PATH', 'The cache answers first', 'cache')
        # Card paper is lighter than the sky; find its top edge near y 186.
        px = frame.load()
        tops = [y for y in range(160, 220) if px[540, y][0] > 220]
        self.assertTrue(tops)
        self.assertAlmostEqual(tops[0], 186, delta=8)
        self.assertGreater(px[540, 200][0], 220)
        self.assertLess(px[540, 620][0], 80)   # hair, not the card

    def test_bottom_gradient_darkens_the_lap_not_the_face(self):
        raw = Image.new('RGB', (W, H), (180, 180, 180))
        graded = gc.bottom_gradient(raw)
        self.assertEqual(graded.getpixel((540, 700)), (180, 180, 180))
        lap = graded.getpixel((540, 1700))
        self.assertLess(sum(lap), 120)

    def test_captions_are_drawn_over_the_dissolve(self):
        moved = Image.new('RGB', (W, H), (60, 60, 60))
        for i, (fn, dur, how, d, name, _) in enumerate(gc_sample.CUT):
            if how != 'dissolve':
                continue
            after = gc_sample.CUT[i + 1][0]
            with mock.patch.object(gc, 'dissolve', lambda *a, **k: moved.copy()):
                before_mid = gc_sample.frame_at(i, dur - d + d * .2)
                after_mid = gc_sample.frame_at(i, dur - d + d * .8)
                self.assertEqual(difference(before_mid, gc_sample.captioned(moved.copy(), fn)), 0,
                                 f'{name}: outgoing caption wrong during dissolve')
                self.assertEqual(difference(after_mid, gc_sample.captioned(moved.copy(), after)), 0,
                                 f'{name}: incoming caption wrong during dissolve')
                self.assertGreater(difference(before_mid, moved), 0, f'{name}: caption missing before midpoint')
                self.assertGreater(difference(before_mid, after_mid), 0, f'{name}: caption did not swap at midpoint')


if __name__ == '__main__':
    unittest.main()
