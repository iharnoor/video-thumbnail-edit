import time
import unittest

try:
    import numpy as np
    from PIL import Image
    from scripts import stage
except ImportError:
    np = None

W, H = 400, 600


@unittest.skipUnless(np, 'needs numpy: run through vedit.py py')
class Stage(unittest.TestCase):
    def setUp(self):
        self.white = np.full((H, W, 3), 255, np.uint8)
        self.card = Image.new('RGBA', (200, 100), (200, 0, 0, 255))

    def red(self, place, cam=None, **plane):
        """Bounding box (left, top, right, bottom) of the card in the shot."""
        shot = stage.shoot(self.white, [(stage.Plane(self.card, shadow=0, **plane), dict(place))], cam or stage.Camera())
        ys, xs = np.where(shot[..., 1] < 128)
        return shot, (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1) if len(xs) else None

    def test_a_flat_card_keeps_its_size_and_place(self):
        _, box = self.red(dict(x=20, y=-30, z=0))
        for got, want in zip(box, (120, 220, 320, 320)):
            self.assertAlmostEqual(got, want, delta=1)

    def test_further_is_smaller(self):
        near, far = self.red(dict(z=0))[1], self.red(dict(z=1700), stage.Camera(focus=1700))[1]
        self.assertAlmostEqual((far[2] - far[0]) / (near[2] - near[0]), .5, delta=.03)

    def test_out_of_focus_is_soft(self):
        edge = lambda shot: np.abs(np.diff(shot[H // 2, :, 1].astype(int))).max()
        sharp, soft = self.red(dict(z=900), stage.Camera(focus=900))[0], self.red(dict(z=900), stage.Camera(focus=0))[0]
        self.assertGreater(edge(sharp), 2 * edge(soft))

    def test_hidden_and_behind_the_camera_draw_nothing(self):
        for place in (dict(alpha=0), dict(z=-5000)):
            self.assertTrue((self.red(place)[0] == 255).all())

    def test_nearer_cards_cover_further_ones(self):
        blue = Image.new('RGBA', (200, 100), (0, 0, 200, 255))
        shot = stage.shoot(self.white, [(stage.Plane(self.card, shadow=0), dict(z=-10)), (stage.Plane(blue, shadow=0), dict(z=300))], stage.Camera())
        self.assertGreater(shot[H // 2, W // 2, 0], 150)

    def test_vanishing_and_edge_on_cards_draw_nothing_and_stay_quick(self):
        begin = time.time()
        for place in (dict(scale=0, blur=20), dict(scale=1e-4, blur=20), dict(ry=90), dict(rx=90, blur=9)):
            self.assertTrue((self.red(place)[0] == 255).all(), place)
        self.assertLess(time.time() - begin, 2)

    def test_a_big_picture_drawn_small_stays_small_in_memory(self):
        plane = stage.Plane(Image.new('RGBA', (3000, 2000), (200, 0, 0, 255)), width=30)
        self.assertLess(sum(m.nbytes for m in plane.mips), 50e6)

    def test_blur_follows_the_drawn_size(self):
        """The same plane at two scales must look the same as two fresh planes."""
        cam, plane = stage.Camera(), stage.Plane(self.card, shadow=0)
        draw = lambda p, s: stage.shoot(self.white, [(p, dict(blur=8, scale=s))], cam)
        draw(plane, 1.0)
        self.assertTrue((draw(plane, 1.15) == draw(stage.Plane(self.card, shadow=0), 1.15)).all())

    def test_a_far_blurred_card_fades_out_before_its_edge(self):
        shot = stage.shoot(self.white, [(stage.Plane(self.card, shadow=0), dict(z=3000, blur=26))], stage.Camera(focus=3000))
        changes = np.abs(np.diff(shot[H // 2, :, 1].astype(int)))
        self.assertLess(changes.max(), 12)
        self.assertLess(shot[..., 1].min(), 250)

    def test_a_shadow_can_fall_upwards(self):
        shot = stage.shoot(self.white, [(stage.Plane(self.card, spread=5, drop=-60), {})], stage.Camera())
        self.assertLess(shot[H // 2 - 80, W // 2, 1], 250)
        self.assertEqual(shot[H // 2 + 80, W // 2, 1], 255)

    def test_a_card_that_swings_through_the_camera_is_skipped(self):
        wide = stage.Plane(self.card, width=3000, shadow=0)
        self.assertTrue((stage.shoot(self.white, [(wide, dict(z=-1000, ry=80))], stage.Camera()) == 255).all())

    def test_moves_start_and_end_at_rest(self):
        self.assertEqual((stage.ease(0), stage.ease(1)), (0, 1))
        self.assertEqual((stage.glide(0), stage.glide(1)), (0, 1))
