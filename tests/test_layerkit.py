import importlib.util, os, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest import mock

from scripts import layerkit as lk

W, H = 64, 48
PINK = (255, 143, 190, 255)
ROOT = Path(__file__).resolve().parents[1]


def solid(colour):
    return bytes(colour) * (W * H)


def pixel(path, matrix='bt709'):
    """First pixel of a video, decoded as Rec. 709 (how Final Cut reads HD)."""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-vf', f'scale=in_color_matrix={matrix},format=rgba', '-frames:v', '1',
                        '-f', 'rawvideo', '-'], capture_output=True, check=True)
    return tuple(r.stdout[:4])


class Layers(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.out = Path(self.dir.name, 'layer.mov')

    def near(self, got, want, by=3):
        self.assertTrue(all(abs(a - b) <= by for a, b in zip(got, want)), f'{got} is not {want}')

    def test_colour_and_alpha_survive_both_encoders(self):
        for hardware in (False, None):
            for colour in (PINK, (0, 200, 80, 255)):
                with lk.Layer(self.out, W, H, hardware=hardware, overwrite=True) as layer:
                    for _ in range(3):
                        layer.write(solid(colour))
                self.near(pixel(self.out), colour)
                self.assertEqual(lk.matrix(self.out), 'bt709')

    def test_same_key_draws_once(self):
        calls = []
        with lk.Layer(self.out, W, H, hardware=False) as layer:
            for key in ('a', 'a', 'a', 'b', 'b', 'a'):
                layer.write(lambda: calls.append(1) or solid(PINK), key=key)
        self.assertEqual((len(calls), layer.drawn, layer.frames), (3, 3, 6))

    def test_an_existing_layer_is_not_replaced(self):
        self.out.write_bytes(b'imported by Final Cut')
        with self.assertRaises(FileExistsError):
            lk.Layer(self.out, W, H)
        self.assertEqual(self.out.read_bytes(), b'imported by Final Cut')

    def test_a_stopped_render_leaves_no_file(self):
        with self.assertRaises(KeyError):
            with lk.Layer(self.out, W, H, hardware=False) as layer:
                layer.write(solid(PINK))
                raise KeyError('drawing failed')
        self.assertEqual(os.listdir(self.dir.name), [])

    def test_wrong_frame_size_is_an_error(self):
        with self.assertRaises(ValueError):
            with lk.Layer(self.out, W, H, hardware=False) as layer:
                layer.write(b'\0' * 10)

    def test_an_encoder_that_dies_leaves_no_file(self):
        fake = Path(self.dir.name, 'ffmpeg')
        fake.write_text('#!/bin/sh\nfor last; do :; done\n: > "$last"\nexit 3\n')
        fake.chmod(0o755)
        with mock.patch.dict(os.environ, LAYERKIT_FFMPEG=str(fake)), self.assertRaises((RuntimeError, BrokenPipeError)):
            with lk.Layer(self.out, W, H, hardware=False) as layer:
                for _ in range(200):
                    layer.write(solid(PINK))
        self.assertEqual(os.listdir(self.dir.name), ['ffmpeg'])

    def test_two_writers_of_one_name_keep_the_first(self):
        a, b = lk.Layer(self.out, W, H, hardware=False), lk.Layer(self.out, W, H, hardware=False)
        a.write(solid(PINK)), b.write(solid((0, 200, 80, 255)))
        a.close()
        with self.assertRaises(FileExistsError):
            b.close()
        self.near(pixel(self.out), PINK)
        self.assertEqual(os.listdir(self.dir.name), ['layer.mov'])

    def test_keys_that_only_look_equal_draw_again(self):
        state, calls = [1], []
        with lk.Layer(self.out, W, H, hardware=False) as layer:
            for key in (0, False, state):
                layer.write(lambda: calls.append(1) or solid(PINK), key=key)
            state.append(2)
            layer.write(lambda: calls.append(1) or solid(PINK), key=state)
        self.assertEqual(len(calls), 4)

    def test_composite_places_a_layer_at_its_frame(self):
        base = Path(self.dir.name, 'base.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', f'color=c=black:s={W}x{H}:r=30:d=1', '-pix_fmt', 'yuv420p', str(base)], check=True)
        with lk.Layer(self.out, W, H, hardware=False) as layer:
            for _ in range(5):
                layer.write(solid((255, 255, 255, 255)))
        out = lk.composite(Path(self.dir.name, 'out.mp4'), base, [(self.out, 10)], 30)
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', out, '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True, check=True)
        bright = [f for f in range(len(r.stdout) // (W * H)) if r.stdout[f * W * H] > 128]
        self.assertEqual((len(r.stdout) // (W * H), bright), (30, [10, 11, 12, 13, 14]))

    def test_cached_piece_reruns_only_when_something_changed(self):
        src = Path(self.dir.name, 'in.txt'); src.write_text('one')
        out, cmd = Path(self.dir.name, 'out.txt'), ['cp', str(src)]
        self.assertEqual([lk.run_cached(cmd, out, [src]), lk.run_cached(cmd, out, [src])], [True, False])
        src.write_text('two!')
        self.assertTrue(lk.run_cached(cmd, out, [src]))
        self.assertEqual(out.read_text(), 'two!')
        out.write_text('damaged')
        self.assertTrue(lk.run_cached(cmd, out, [src]))
        with self.assertRaises(subprocess.CalledProcessError):
            lk.run_cached(['cp', '/no/such/file'], out)
        self.assertEqual(out.read_text(), 'two!')                    # a failed run keeps the last good piece


class Memo(unittest.TestCase):
    def test_painting_on_a_result_does_not_change_the_next_one(self):
        calls = []
        draw = lk.memo(lambda n: calls.append(n) or [n])
        draw(1).append('paint')
        self.assertEqual((draw(1), calls), ([1], [1]))


class Kits(unittest.TestCase):
    def test_no_kit_encodes_alpha_with_the_wrong_matrix(self):
        """Every prores_ks 4444 command in a kit or script needs the Rec. 709 matrix; layerkit has it."""
        for p in [*ROOT.glob('.claude/skills/*/kit/*.py'), *(ROOT / 'scripts').iterdir()]:
            if p.is_file() and p.name != 'layerkit.py':
                self.assertNotIn('prores_ks', p.read_text(errors='ignore'), p)

    @unittest.skipUnless(importlib.util.find_spec('numpy') and importlib.util.find_spec('PIL'), 'needs numpy and pillow')
    def test_minimal_proof_layer_keeps_its_colour(self):
        sys.path.insert(0, str(ROOT / '.claude/skills/minimal-proof-style/kit'))
        import minimal_proof as mp
        from PIL import Image
        with tempfile.TemporaryDirectory() as d:
            out = f'{d}/card.mov'
            mp.render(out, [mp.Layer(Image.new('RGBA', (mp.W, mp.H), PINK), mp.W / 2, mp.H / 2, -20)], 3, fade_out=0)
            got = pixel(out)
        self.assertTrue(all(abs(a - b) <= 3 for a, b in zip(got, PINK)), got)


if __name__ == '__main__':
    unittest.main()
