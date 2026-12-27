import importlib.util, os, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest import mock

KIT = Path(__file__).resolve().parent.parent / '.claude/skills/fast-rpn/kit'
spec = importlib.util.spec_from_file_location('transcribe', KIT / 'transcribe.py')
transcribe = importlib.util.module_from_spec(spec); spec.loader.exec_module(transcribe)


class Key(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); self.home = Path(t.name)
        p = mock.patch.dict(os.environ, {}, clear=True); p.start(); self.addCleanup(p.stop)

    def test_zshrc(self):
        (self.home / '.zshrc').write_text('x=1\nexport ASSEMBLY_AI_KEY="abc"  # note\n')
        self.assertEqual(transcribe.load_key(self.home), 'abc')

    def test_config_file_still_works(self):
        (self.home / '.config/assemblyai').mkdir(parents=True)
        (self.home / '.config/assemblyai/config.json').write_text('{"api_key": "old"}')
        self.assertEqual(transcribe.load_key(self.home), 'old')

    def test_no_key_is_a_clear_message(self):
        with self.assertRaisesRegex(SystemExit, 'ASSEMBLY_AI_KEY'):
            transcribe.load_key(self.home)


class Setup(unittest.TestCase):
    def test_no_sister_is_a_clear_message(self):
        with tempfile.TemporaryDirectory() as repo:
            Path(repo, 'videos').mkdir()
            r = subprocess.run([sys.executable, KIT / 'new_reel.py', '/x/IMG_9999.MOV'], capture_output=True, text=True,
                               env={**os.environ, 'FAST_RPN_REPO': repo, 'HOME': repo})
            self.assertIn('Pass --sister', r.stderr)
            self.assertEqual(os.listdir(f'{repo}/videos'), [])

    def test_missing_grade_stops_before_any_work(self):
        with tempfile.TemporaryDirectory() as repo:
            d = Path(repo, 'videos/img0001-rpn/scripts'); d.mkdir(parents=True)
            for f in 'cut layout faces kit build finish audio assets stills'.split():
                (d / f'{f}.py').write_text('')
            r = subprocess.run([sys.executable, KIT / 'new_reel.py', '/x/IMG_9999.MOV'], capture_output=True, text=True,
                               env={**os.environ, 'FAST_RPN_REPO': repo, 'HOME': repo})
            self.assertIn('No .cube grade', r.stderr)
            self.assertEqual(os.listdir(f'{repo}/videos'), ['img0001-rpn'])

    def test_no_machine_specific_repo_path(self):
        for f in ('new_reel.py', 'run.sh'):
            self.assertNotIn('personal edit', (KIT / f).read_text())


if __name__ == '__main__':
    unittest.main()
