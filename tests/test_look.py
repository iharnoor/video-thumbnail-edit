import contextlib, io, subprocess, tempfile, unittest
from pathlib import Path
from unittest import mock

try:
    import numpy as np
    from scripts import look
except ImportError:
    np = None


@unittest.skipUnless(np, 'needs numpy: run through vedit.py py')
class Look(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(1)
        self.busy = rng.integers(0, 255, (25, look.H, look.W)).astype('f4')          # 5 s, all of it moving
        self.blank = np.full((25, look.H, look.W), 240, 'f4')

    def test_spans_need_the_least_length(self):
        mask = [0] * 5 + [1] * 10 + [0] * 5 + [1] * 2
        self.assertEqual(look.spans(mask, 1), [(1, 3)])

    def test_blank_and_still_seconds_are_found_in_place(self):
        m = look.measure(np.concatenate([self.busy, self.blank, self.busy]))
        self.assertEqual(m['empty_spans'], [(5, 10)])
        (a, b), = m['frozen_spans']
        self.assertTrue(5 <= a <= 5.2 and 9.8 <= b <= 10)

    def test_full_moving_video_is_clean(self):
        m = look.measure(self.busy)
        self.assertEqual((m['empty_spans'], m['frozen_spans']), ([], []))

    def test_a_full_but_still_picture_is_frozen_not_empty(self):
        m = look.measure(np.repeat(self.busy[:1], 25, 0))
        self.assertEqual(m['empty_spans'], [])
        self.assertEqual(len(m['frozen_spans']), 1)

    def test_colour_of_equal_brightness_is_not_empty(self):
        x = np.zeros((10, look.H, look.W, 3), 'u1')
        x[:, :, ::2], x[:, :, 1::2] = (200, 0, 0), (0, 102, 0)                     # the same grey
        self.assertEqual(look.measure(x)['empty_spans'], [])

    def test_frozen_needs_two_and_a_half_seconds_and_counts_only_those(self):
        still = np.repeat(self.busy[:1], 13, 0)                                    # 2.6 s
        m = look.measure(np.concatenate([self.busy, still, self.busy]))
        self.assertEqual(len(m['frozen_spans']), 1)
        m = look.measure(np.concatenate([self.busy, still[:8], self.busy]))        # 1.6 s
        self.assertEqual((m['frozen_spans'], m['frozen_time']), ([], 0))

    def test_landscape_keeps_its_shape(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, 'wide.mp4')
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=s=640x360:d=1', str(p)], check=True)
            self.assertEqual(look.frames(p).shape, (5, 144, 256, 3))

    def test_exit_code_from_real_files(self):
        with tempfile.TemporaryDirectory() as d:
            for name, source, want in (('flat', 'color=c=white:s=108x192', 1), ('noise', 'nullsrc=s=108x192,geq=random(1)*255', 0)):
                p = Path(d, name + '.mp4')
                subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', source, '-t', '3', '-r', '10', '-crf', '10', str(p)], check=True)
                with mock.patch('sys.argv', ['look', str(p)]), contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(look.main(), want, name)
