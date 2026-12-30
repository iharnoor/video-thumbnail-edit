import contextlib, io, json, tempfile, unittest
from pathlib import Path
from unittest import mock

try:
    import numpy as np
    from scripts import music
except ImportError:
    np = None

RATE = 48000


def clicks(bpm=120, length=64, lift=32):
    """Quiet clicks, with bass and bright noise from `lift` seconds on."""
    rng, t = np.random.default_rng(1), np.arange(length * RATE) / RATE
    x, n = np.zeros(len(t)), RATE // 50
    hit = rng.normal(size=n) * np.exp(-np.arange(n) / (n / 5))
    for k, b in enumerate(np.arange(0, length - .1, 60 / bpm)):
        i = round(b * RATE)
        x[i:i + n] += hit * (.12 if k % 4 else .2) * (3 if b >= lift else 1)
    on = t >= lift
    x += on * (.25 * np.sin(2 * np.pi * 55 * t) + .02 * rng.normal(size=len(t)))
    return np.stack([x, x], 1).astype('f4')


def track(**k):
    return {'bpm': 120, 'seconds': 120, 'lifts': [[32.0, 8.0]], 'licence': 'epidemic', 'busy': .077, 'steady': .1, 'vocal': 0, 'key': 'C major', **k}


@unittest.skipUnless(np, 'needs numpy: run through vedit.py py')
class Music(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.dir = Path(d.name)

    def quiet(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            music.main([str(a) for a in args])
        return out.getvalue()

    def test_tempo_and_lift(self):
        p = self.dir / 'a.wav'
        music.write(p, clicks())
        got = music.analyse(p)
        self.assertEqual(got['bpm'], 120)
        self.assertAlmostEqual(got['lifts'][0][0], 32, delta=.1)

    def test_a_short_spike_does_not_hide_the_real_lift(self):
        e = np.full(160, 40.)
        e[40:44], e[80:] = 48, 50                                     # one loud bar, then the drop
        self.assertIn(80, [i for i, _ in music.find_lifts(e)])
        e = np.full(160, 40.)
        e[36:40], e[64:] = 10, 43                                     # a break, then a small lift
        self.assertIn(64, [i for i, _ in music.find_lifts(e)])

    def test_loudness_matches_the_standard(self):
        # BS.1770: a 0 dBFS 997 Hz sine in one channel reads -3.01
        t = np.arange(5 * RATE) / RATE
        self.assertAlmostEqual(music.lufs(np.stack([np.sin(2 * np.pi * 997 * t), 0 * t], 1)), -3.01, delta=.05)

    def test_licence_comes_from_the_name_or_folder(self):
        for path, want in (('/m/ES_Song - A.mp3', 'epidemic'), ('/m/Ocular_Sounds/_Harnoor beds/x.wav', 'ocular'), ('/m/Best Song.mp3', 'unknown'), ('/m/YES_Song.mp3', 'unknown'),
                           ('/m/ES Song.mp3', 'unknown')):
            self.assertEqual(music.licence(Path(path)), want)

    def test_sponsored_never_offers_anything_but_epidemic(self):
        rows = music.rank({'a': track(licence='unknown'), 'b': track(licence='ocular'), 'c': track(bpm=70)}, 'rpn', 40, 3, sponsored=True)
        self.assertEqual([r[1] for r in rows], ['c'])

    def test_rank_prefers_tempo_and_a_lift_that_fits_and_drops_vocals(self):
        rows = music.rank({'slow': track(bpm=85), 'fits': track(), 'flat': track(lifts=[]), 'sung': track(vocal=.6)}, 'rpn', 40, 3)
        self.assertEqual(rows[0][1], 'fits')
        self.assertNotIn('sung', [r[1] for r in rows])

    def test_start_puts_the_lift_on_the_hook(self):
        self.assertEqual(music.start_for(track(), 40, 3)[0], 29)
        self.assertIsNone(music.start_for(track(), 100, 3))          # the song would run out
        self.assertIsNone(music.start_for(track(), 40, 50))          # the lift comes before the hook could

    def fitted(self, name, licence, *flags):
        song, voice, out = self.dir / name, self.dir / 'voice.wav', self.dir / 'bed.wav'
        voice.unlink(missing_ok=True)
        music.write(song, clicks())
        t = np.arange(20 * RATE) / RATE
        music.write(voice, np.stack([.2 * np.sin(2 * np.pi * 300 * t)] * 2, 1))
        with mock.patch.object(music, 'load', return_value={}):
            return self.quiet('fit', song, voice, '--style', 'rpn', '--hook', 3, '--out', out, *flags), voice, out

    def test_fit_sets_length_level_and_lift(self):
        mix = self.dir / 'mix.m4a'
        _, voice, out = self.fitted('song.wav', 'unknown', '--mix', mix)
        bed = music.decode(out)
        self.assertEqual(len(bed), 20 * RATE)
        self.assertAlmostEqual(music.lufs(music.decode(voice)) - music.lufs(bed), 15, delta=.2)
        rms = lambda a, b: float(np.sqrt((bed[int(a * RATE):int(b * RATE)] ** 2).mean()))
        self.assertGreater(rms(3.05, 3.5), 3 * rms(2.45, 2.9))       # quiet before the hook, full from it
        self.assertAlmostEqual(len(music.decode(mix)) / RATE, 20, delta=.1)

    def test_sponsored_fit_refuses_other_licences_and_sits_lower(self):
        with self.assertRaises(SystemExit):
            self.fitted('song.wav', 'unknown', '--sponsored')
        self.assertFalse((self.dir / 'bed.wav').exists())
        _, voice, out = self.fitted('ES_song.wav', 'epidemic', '--sponsored')
        self.assertAlmostEqual(music.lufs(music.decode(voice)) - music.lufs(music.decode(out)), 22, delta=.2)

    def test_sponsored_level_has_a_floor(self):
        _, voice, out = self.fitted('ES_song.wav', 'epidemic', '--sponsored', '--under', 15)
        self.assertAlmostEqual(music.lufs(music.decode(voice)) - music.lufs(music.decode(out)), 22, delta=.2)

    def test_a_short_voice_still_fades_to_silence(self):
        bed = music.fades(np.ones((RATE, 2), 'f4'))
        self.assertEqual((bed[0, 0], bed[-1, 0]), (0, 0))
        self.assertGreater(bed[RATE // 10, 0], .8)

    def test_sfx_measures_unknown_lengths_before_the_limit(self):
        pack = self.dir / 'Ocular_Sounds' / 'Pack'
        pack.mkdir(parents=True)
        for name, n in (('long hit.wav', 5), ('short hit.wav', 1)):
            music.write(pack / name, np.zeros((n * RATE, 2)))
        (pack / 'Metadata Import.csv').write_text('Filename,Duration,Library\nlong hit.wav,,Pack\nshort hit.wav,0,Pack\n')
        with mock.patch.object(music, 'MUSIC', self.dir):
            out = self.quiet('sfx', 'hit', '--max', 2)
        self.assertIn('short hit', out)
        self.assertNotIn('long hit', out)

    def test_fit_never_overwrites(self):
        (self.dir / 'bed.wav').write_bytes(b'imported')
        with self.assertRaises(SystemExit):
            self.fitted('song.wav', 'unknown')
        self.assertEqual((self.dir / 'bed.wav').read_bytes(), b'imported')

    def test_index_reads_only_new_files_and_survives_a_broken_one(self):
        lib, cache = self.dir / 'lib', self.dir / 'cache'
        lib.mkdir()
        music.write(lib / 'ES_a.wav', clicks(length=30, lift=16))
        (lib / 'broken.mp3').write_bytes(b'no')
        with mock.patch.multiple(music, MUSIC=lib, CACHE=cache, INDEX=cache / 'i.json', tag_all=lambda p: {}):
            self.assertIn('2 analysed now, 1 unreadable', self.quiet('index'))
            self.assertIn('0 analysed now', self.quiet('index'))
            self.assertEqual(len(json.loads((cache / 'i.json').read_text())['tracks']), 2)
