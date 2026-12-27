import io, os, subprocess, sys, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

from scripts import vedit


class Times(unittest.TestCase):
    def test_even_spacing_stays_inside_clip(self):
        self.assertEqual(vedit.times(4.0, every=1), [0, 1, 2, 3])

    def test_time_past_the_end_is_an_error(self):
        with self.assertRaises(SystemExit):
            vedit.times(4.0, at='1,4.5')

    def test_zero_interval_is_an_error(self):
        with self.assertRaises(SystemExit):
            vedit.times(4.0, every=0)


class Key(unittest.TestCase):
    def test_key_is_found_in_zshrc_and_never_printed(self):
        with tempfile.TemporaryDirectory() as home:
            Path(home, '.zshrc').write_text('export ASSEMBLY_AI_KEY="sekret"\n')
            out = io.StringIO()
            with mock.patch.dict(os.environ, {}, clear=True), mock.patch.object(Path, 'home', return_value=Path(home)), redirect_stdout(out):
                self.assertIs(vedit.has_speech_key(), True)
            self.assertNotIn('sekret', out.getvalue())

    def test_empty_key_does_not_count(self):
        with tempfile.TemporaryDirectory() as home:
            Path(home, '.zshrc').write_text('export ASSEMBLY_AI_KEY=""\n')
            with mock.patch.dict(os.environ, {}, clear=True), mock.patch.object(Path, 'home', return_value=Path(home)):
                self.assertIs(vedit.has_speech_key(), False)


class Media(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.clip = str(Path(cls.tmp.name, "it's a clip.mp4"))
        subprocess.run([vedit.tool('ffmpeg'), '-v', 'error', '-f', 'lavfi', '-i', 'testsrc2=s=270x480:r=30:d=3', '-f', 'lavfi', '-i',
                        'sine=d=3', '-c:v', 'libx264', '-preset', 'ultrafast', '-c:a', 'aac', cls.clip], check=True)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def cli(self, *a):
        return subprocess.run([sys.executable, vedit.__file__, *a], capture_output=True, text=True)

    def test_sheet_has_every_requested_frame(self):
        out = Path(self.tmp.name, 'new dir', 'sheet.jpg')
        r = self.cli('sheet', self.clip, str(out), '--at', '0,1,2.5', '--cols', '3', '--width', '100')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('3 frames', r.stdout)
        self.assertGreater(vedit.probe(out)['streams'][0]['width'], 300)

    def test_check_reports_format_and_loudness(self):
        r = self.cli('check', self.clip)
        self.assertRegex(r.stdout, r'270x480 30/1 h264 3\.0\d*s \| audio aac -\d+\.\d LUFS')

    def test_damaged_export_fails(self):
        whole = Path(self.tmp.name, 'whole.mp4'); half = Path(self.tmp.name, 'half.mp4')
        subprocess.run([vedit.tool('ffmpeg'), '-v', 'error', '-i', self.clip, '-c', 'copy', '-movflags', '+faststart', str(whole)], check=True)
        half.write_bytes(whole.read_bytes()[:whole.stat().st_size // 2])
        r = self.cli('check', str(half), str(whole))
        self.assertEqual(r.returncode, 1)
        self.assertEqual(r.stdout.count('DAMAGED'), 1)
        self.assertEqual(self.cli('check', str(whole)).returncode, 0)

    def test_sheet_when_audio_outlasts_video(self):
        clip = Path(self.tmp.name, 'long audio.mp4')
        subprocess.run([vedit.tool('ffmpeg'), '-v', 'error', '-f', 'lavfi', '-i', 'testsrc2=s=270x480:r=30:d=4', '-f', 'lavfi', '-i',
                        'sine=d=4.3', '-c:v', 'libx264', '-preset', 'ultrafast', '-c:a', 'aac', str(clip)], check=True)
        r = self.cli('sheet', str(clip), str(Path(self.tmp.name, 's.jpg')), '--every', '0.5')
        self.assertIn('8 frames', r.stdout, r.stderr)

    def test_missing_video_fails_cleanly(self):
        r = self.cli('check', 'nope.mp4')
        self.assertNotEqual(r.returncode, 0)
        self.assertNotIn('Traceback', r.stderr)


if __name__ == '__main__':
    unittest.main()
