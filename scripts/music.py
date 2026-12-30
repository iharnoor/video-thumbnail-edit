"""Pick a music bed that fits a video, line its drop up with the hook and set its level.

  vedit.py music index                                   analyse ~/Music once (a second run only reads new files)
  vedit.py music pick --style rpn --length 46 --hook 3.2 [--sponsored] [--vocals]     ranked beds with the reason for each
  vedit.py music fit TRACK VIDEO --style rpn --hook 3.2 --out bed.wav [--mix review.mp4]   bed as its own file, levelled
  vedit.py music sfx "soft click" [--max 1.5] [--pack Utility]                         search the Ocular packs

--hook is the second the music should lift: the first graphic or the end of the hook line.
The index holds file names from Harnoor's library, so it stays in ~/.cache/vedit and never goes in the repo.
"""
import argparse, csv, functools, json, os, re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import numpy as np
from scipy.signal import lfilter, resample_poly

MUSIC = Path(os.environ.get('MUSIC_DIR', Path.home() / 'Music'))
CACHE = Path(os.environ.get('MUSIC_CACHE', Path.home() / '.cache/vedit/music'))
INDEX = CACHE / 'index.json'
VERSION = 2
AUDIO = {'.mp3', '.wav', '.m4a', '.aac', '.aif', '.aiff', '.flac'}
SKIP = re.compile(r'Media\.localized|Ocular_Sounds/(?!_Harnoor beds)|WHOOSH|SFX|sound effects|Soft Piano|/preview', re.I)
SHORTEST = 20                                                            # seconds; anything under this is an effect, not a bed

# style: BPM range, LU under the voice, energy wanted (0 calm - 1 driving). From each style's Sound section, or around the
# tempo of the bed it names. Styles whose rules give no music or no tempo (Sky Blue Split, Grid Card, Telepathy) are left out.
STYLES = {
    'rpn': ((112, 128), 15, .8), 'split-stage': ((100, 120), 19, .65), 'warm-witty': ((100, 120), 19, .6),
    'explainer': ((100, 118), 19, .55), 'proof-stack': ((88, 120), 19, .55), 'dark-stage': ((90, 105), 19, .6),
    'dark-cinematic': ((80, 100), 19, .45), 'editorial': ((70, 90), 20, .3), 'golden-vlog': ((85, 100), 19, .55),
    'minimal-proof': ((85, 100), 19, .4), 'riley': ((110, 125), 24, .5), 'night-desk': ((80, 95), 21, .4),
    'fast-rpn': ((112, 128), 15, .8), 'toybox': ((110, 126), 15, .65), 'mist-board': ((84, 100), 18, .45), 'graph-paper': ((84, 100), 15, .45),
    'mariah-paper': ((84, 100), 15, .45), 'documentary-red': ((70, 90), 19, .25), 'night-terminal': ((80, 95), 19, .3),
    'witteveen': ((90, 105), 22, .4), 'studio': ((85, 100), 24, .35), 'podcast': ((70, 90), 24, .25),
}
KEYS = 'C C# D D# E F F# G G# A A# B'.split()
MAJOR = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MINOR = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])


def decode(path, rate=48000):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', str(path), '-map', '0:a:0', '-ac', '2', '-ar', str(rate), '-f', 'f32le', '-'], capture_output=True)
    if r.returncode or not r.stdout:
        raise ValueError(r.stderr.decode(errors='ignore')[-200:] or 'no audio')
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2)


def lufs(x):
    """Integrated loudness, ITU-R BS.1770-4, 48 kHz."""
    y = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x, axis=0)
    y = lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], y, axis=0)
    c = np.concatenate([[0], np.cumsum((y ** 2).sum(1))])
    starts = np.arange(0, max(1, len(x) - 19200 + 1), 4800)
    p = (c[np.minimum(starts + 19200, len(x))] - c[starts]) / 19200 + 1e-12
    db = -.691 + 10 * np.log10(p)
    if not (db > -70).any():
        return -70.0
    gate = -.691 + 10 * np.log10(p[db > -70].mean()) - 10
    return float(-.691 + 10 * np.log10(p[(db > -70) & (db > gate)].mean()))


def find_lifts(e):
    """[(beat, dB)] for up to four places where the energy per beat `e` steps up and stays up, strongest first."""
    w, lifts = 16, []
    if len(e) <= 2 * w:
        return lifts
    jump = np.array([e[i:i + w].mean() - e[max(0, i - w):i].mean() if 4 <= i <= len(e) - w else 0 for i in range(len(e))])
    step = np.array([e[i:i + 4].mean() - e[i - 4:i].mean() if 4 <= i <= len(e) - 4 else 0 for i in range(len(e))])
    change = np.abs(step) * (np.abs(step) >= np.maximum(np.abs(np.roll(step, 1)), np.abs(np.roll(step, -1))))
    bar = int(np.argmax([change[k::4].sum() for k in range(4)]))          # sections change on bar lines, so the changes vote for beat one
    jump[[i for i in range(len(e)) if i % 4 != bar]] = 0
    top = np.percentile(e, 75)                                            # step >= 1: a rise of its own, not a break leaving the window
    for i in np.argsort(-(jump + step * .5 * (jump > 0))):                # not in order of jump alone, so a weak one is skipped, not the end
        if len(lifts) < 4 and jump[i] >= 1.5 and step[i] >= 1 and e[i:i + w].mean() > top - 3 and all(abs(i - j) > w for j, _ in lifts):
            lifts.append((int(i), float(jump[i])))
    return lifts


def analyse(path):
    """BPM, key, energy and the seconds where the arrangement lifts."""
    x = decode(path)
    out = {'seconds': round(len(x) / 48000, 2), 'lufs': round(lufs(x), 1)}
    if out['seconds'] < SHORTEST:
        return out
    y, rate, hop, n = resample_poly(x.mean(1), 1, 2), 24000, 240, 2048    # 100 frames a second
    pad = np.pad(y, (n // 2, n))
    frames = np.lib.stride_tricks.sliding_window_view(pad, n)[::hop][:len(y) // hop]
    freq, win = np.fft.rfftfreq(n, 1 / rate), np.hanning(n).astype('f4')
    bands = np.geomspace(30, 11000, 33)
    which = np.digitize(freq, bands)
    pick, power = np.stack([which == b for b in range(1, 33)]).astype('f4'), []
    for i in range(0, len(frames), 4000):
        s = np.abs(np.fft.rfft(frames[i:i + 4000] * win, axis=1)).astype('f4') ** 2
        power.append(s @ pick.T)
    power = np.concatenate(power)
    logp = np.log10(power + 1e-4)
    flux = np.maximum(0, np.diff(logp, axis=0, prepend=logp[:1])).sum(1)
    env = flux - np.convolve(flux, np.ones(100) / 100, 'same')
    # tempo: how strongly the onsets repeat at each rate and its multiples, over the whole track
    t = np.arange(len(env)) / 100
    grid = np.arange(60, 190, .25)
    spec = lambda f: np.abs(np.exp(-2j * np.pi * np.outer(f, t[:12000])) @ env[:12000])
    fund, twice, four = spec(grid / 60), spec(grid / 30), spec(grid / 15)
    score = (fund + twice + .5 * four) * np.exp(-.5 * (np.log2(grid / 105) / .6) ** 2)
    rough = grid[score.argmax()]
    fine = np.arange(rough - .4, rough + .4, .02)
    whole = np.abs(np.exp(-2j * np.pi * np.outer(fine / 60, t)) @ env) + np.abs(np.exp(-2j * np.pi * np.outer(fine / 30, t)) @ env)
    bpm = float(fine[whole.argmax()])
    if abs(bpm - round(bpm)) < .12:
        bpm = float(round(bpm))
    beat = 60 / bpm
    phase = max(np.arange(0, beat, .01), key=lambda p: env[np.minimum(np.round((p + np.arange(0, t[-1] - beat, beat)) * 100).astype(int), len(env) - 1)].sum())
    beats = np.arange(phase, out['seconds'] - beat, beat)
    # energy of each beat: loudness plus bass, so a drop is where both arrive and stay
    cut = lambda b: slice(int(b * 100), max(int(b * 100) + 1, int((b + beat) * 100)))
    loud = np.array([10 * np.log10(power[cut(b)].sum(1).mean() + 1e-4) for b in beats])
    bass = np.array([10 * np.log10(power[cut(b), :8].sum(1).mean() + 1e-4) for b in beats])
    high = np.array([10 * np.log10(power[cut(b), 22:].sum(1).mean() + 1e-4) for b in beats])
    e = np.clip(loud, loud.max() - 40, None) + .5 * np.clip(bass, bass.max() - 40, None) + .5 * np.clip(high, high.max() - 40, None)
    e = e / 2
    lifts = find_lifts(e)
    # key: long windows, because neighbouring low notes are only a few hertz apart
    slow = resample_poly(y, 1, 3)
    f8 = np.fft.rfftfreq(8192, 1 / 8000)
    note = 12 * np.log2(np.maximum(f8, 1) / 16.3516)
    near = np.exp(-.5 * ((note - np.round(note)) / .2) ** 2) * ((f8 > 100) & (f8 < 2000))
    tone = np.stack([(np.round(note) % 12 == k) * near for k in range(12)]).astype('f4')
    long = np.lib.stride_tricks.sliding_window_view(slow, 8192)[::4096]
    c = np.abs(np.fft.rfft(long * np.hanning(8192).astype('f4'), axis=1)) @ tone.T
    chroma = (c / (c.sum(1, keepdims=True) + 1e-3)).sum(0)
    profiles = [(np.corrcoef(np.roll(m, k), chroma)[0, 1], f'{KEYS[k]} {name}') for k in range(12) for m, name in ((MAJOR, 'major'), (MINOR, 'minor'))]
    onsets = float((env > env.std() * 1.5).mean())
    out.update(bpm=round(bpm, 2), beat0=round(float(phase), 2), key=max(profiles)[1],
               lifts=[[round(float(beats[i]), 2), round(j, 1)] for i, j in lifts],
               range=round(float(np.percentile(e, 90) - np.percentile(e, 25)), 1),
               busy=round(onsets, 3), steady=round(float(np.abs(np.exp(-2j * np.pi * t * bpm / 60) @ env) / (np.abs(env).sum() + 1e-9)), 3))
    return out


def licence(path):
    """What the file name and folder prove. Anything else is 'unknown', which is never offered for a sponsored video."""
    name, where = path.name, str(path)
    if name.startswith('ES_'):
        return 'epidemic'
    if 'Ocular_Sounds' in where:
        return 'ocular'
    if 'AI Gen' in where:
        return 'ai'
    return 'unknown'


def one(path):
    try:
        return str(path), analyse(path)
    except Exception as e:                                                # one broken file must not stop the index
        return str(path), {'error': str(e)[:160]}


def tag_all(paths):
    """Vocals and instruments from the macOS sound classifier. Empty where swiftc is missing."""
    tool, source = CACHE / 'soundtags', Path(__file__).with_name('soundtags.swift')
    try:
        if not tool.exists() or tool.stat().st_mtime < source.stat().st_mtime:
            subprocess.run(['swiftc', '-O', str(source), '-o', str(tool)], check=True, capture_output=True)
    except (OSError, subprocess.CalledProcessError):
        return {}
    procs = [subprocess.Popen([tool, *paths[i::3]], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True) for i in range(3) if paths[i::3]]
    rows = [json.loads(line) for p in procs for line in p.communicate()[0].splitlines()]
    return {r['path']: {'vocal': round(r['vocal'], 2), 'tags': r['tags']} for r in rows}


def load():
    if not INDEX.exists():
        sys.exit('No index yet. Run: vedit.py music index')
    return json.loads(INDEX.read_text())['tracks']


def build(a):
    CACHE.mkdir(parents=True, exist_ok=True)
    old = json.loads(INDEX.read_text()) if INDEX.exists() else {}
    old = old.get('tracks', {}) if old.get('version') == VERSION else {}
    files, seen = {}, set()
    for p in sorted(MUSIC.rglob('*')):
        if p.suffix.lower() not in AUDIO or p.name.startswith('.') or SKIP.search(str(p)) or not p.is_file():
            continue
        s = p.stat()
        if (p.name, s.st_size) in seen:                                   # the same file copied into a second folder
            continue
        seen.add((p.name, s.st_size))
        files[str(p)] = [s.st_size, int(s.st_mtime)]
    todo = [p for p, stamp in files.items() if old.get(p, {}).get('stamp') != stamp]
    with ProcessPoolExecutor(3) as pool:
        fresh = dict(pool.map(one, todo, chunksize=2))
    tags = tag_all([p for p in todo if fresh[p].get('bpm')])
    tracks = {p: old[p] if p not in fresh else {**fresh[p], **tags.get(p, {}), 'stamp': files[p], 'licence': licence(Path(p))} for p in files}
    INDEX.write_text(json.dumps({'version': VERSION, 'tracks': tracks}, indent=1))
    beds = sum('bpm' in t for t in tracks.values())
    print(f'{len(tracks)} files, {beds} usable as beds, {len(todo)} analysed now, {sum("error" in t for t in tracks.values())} unreadable -> {INDEX}')


def tempo_gap(bpm, lo, hi):
    """Semitone-like distance from the range; half and double time count as a fit with a small cost."""
    return min(cost + 12 * abs(np.log2(b / min(max(b, lo), hi))) for b, cost in ((bpm, 0), (bpm * 2, .6), (bpm / 2, .6)))


def start_for(track, length, hook):
    """(start, lift): where to cut into the track so a lift lands on the hook. None when no lift allows it."""
    best = None
    for at, jump in track.get('lifts', []):
        start = at - hook
        if start >= -.02 and start + length <= track['seconds'] + .5 and (best is None or jump > best[2]):
            best = (max(0, start), at, jump)
    return best


def rank(tracks, style, length, hook, sponsored=False, vocals=False):
    (lo, hi), _, energy = STYLES[style]
    rows = []
    for path, t in tracks.items():
        if 'bpm' not in t or (sponsored and t['licence'] != 'epidemic') or (t.get('vocal', 0) > .15 and not vocals):
            continue
        gap, cut = tempo_gap(t['bpm'], lo, hi), start_for(t, length, hook)
        score = 100 - 9 * min(gap, 6)
        score += min(cut[2], 8) * 2.5 - 10 if cut else -22
        score -= 20 * abs(min(1, max(0, (t['busy'] - .045) / .04)) - energy)   # the library runs from .045 to .085
        score -= 12 * (t['steady'] < .04) + 15 * (t['seconds'] < length) + 60 * t.get('vocal', 0)
        score -= 6 * (t['licence'] == 'unknown')
        rows.append((round(float(score), 1), path, t, cut))
    return sorted(rows, key=lambda r: -r[0])


def pick(a):
    rows = rank(load(), a.style, a.length, a.hook, a.sponsored, a.vocals)
    if a.json:
        return print(json.dumps([{'score': s, 'path': p, 'start': c and round(c[0], 2), **t} for s, p, t, c in rows[:a.top]], indent=1))
    for s, path, t, cut in rows[:a.top]:
        lift = f'lift {cut[1]:.1f}s (+{cut[2]:.0f} dB) lands on {a.hook:g}s, cut in at {cut[0]:.2f}s' if cut else 'no lift fits this hook'
        print(f"{s:5.0f}  {Path(path).stem[:60]}\n       {t['bpm']:g} BPM, {t['key']}, {t['licence']}, {', '.join(x for x in t.get('tags', []) if x != 'music')[:60] or 'no tags'}; {lift}\n       {path}")
    if not rows:
        print('Nothing fits.' + (' No Epidemic Sound track in the library matches; sponsored videos use Epidemic only.' if a.sponsored else ''))


def fades(bed):
    """0.1 s in, 1.5 s out, both shorter on a bed that is shorter than that."""
    a, z = min(len(bed), 4800), min(len(bed), 72000)
    bed[:a] *= np.linspace(0, 1, a)[:, None]
    bed[len(bed) - z:] *= np.linspace(1, 0, z)[:, None] ** 1.5
    return bed


def fit(a):
    track = Path(a.track)
    out = Path(a.out)
    if out.exists() or (a.mix and Path(a.mix).exists()):
        sys.exit('The output exists already. Use a new name: Final Cut keeps the copy it imported.')
    t = (load() if INDEX.exists() else {}).get(str(track)) or {**analyse(track), 'licence': licence(track)}
    if a.sponsored and t['licence'] != 'epidemic':
        sys.exit(f"Sponsored videos use Epidemic Sound only, and this track's licence is {t['licence']}.")
    voice = decode(a.video)
    length = len(voice) / 48000
    cut = start_for(t, length, a.hook)
    start = cut[0] if cut else 0
    bed = decode(track)[int(start * 48000):][:len(voice)].copy()
    if len(bed) < len(voice):
        print(f'warning: the music ends at {len(bed) / 48000:.1f}s of {length:.1f}s')
    under = max(a.under or STYLES[a.style][1], 22 if a.sponsored else 0)
    said = lufs(voice)
    bed = fades(bed)
    bed *= 10 ** ((said - under - lufs(bed)) / 20)
    write(out, bed)
    got = lufs(decode(out))
    print(f"{out}: voice {said:.1f} LUFS, bed {got:.1f} LUFS, {said - got:.1f} LU under (wanted {under}); "
          + (f'lift at {cut[1]:.2f}s of the track lands on {a.hook:g}s' if cut else 'no lift fits, starts at 0') + f"; licence: {t['licence']}")
    if a.mix:
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', a.video, '-i', str(out), '-filter_complex', '[0:a][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84:level=0[a]',
                        '-map', '0:v?', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', a.mix], check=True)


def write(path, x):
    """24-bit WAV, moved into place when complete."""
    part = Path(path).with_suffix('.part.wav')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-f', 'f32le', '-ar', '48000', '-ac', '2', '-i', 'pipe:0', '-y', '-c:a', 'pcm_s24le', str(part)],
                   input=x.astype('f4').tobytes(), check=True)
    part.replace(path)


def sfx_rows():
    for sheet in sorted(MUSIC.glob('Ocular_Sounds/**/*Metadata*mport*.csv')):
        with open(sheet, encoding='utf-8-sig', newline='', errors='replace') as f:
            for r in csv.DictReader(f):
                m = re.match(r'(?:(\d+):)?(\d+(?:\.\d+)?)$', (r.get('Duration') or '').strip())
                yield {'file': r.get('Filename', ''), 'pack': r.get('Library', ''), 'folder': sheet.parent, 'seconds': (int(m[1] or 0) * 60 + float(m[2]) if m else 0) or None,   # some sheets say 0
                       'text': ' '.join(r.get(k) or '' for k in ('Filename', 'Keywords', 'Description', 'SubCategory')).lower()}


@functools.lru_cache(None)
def names(folder):
    return {p.name: p for p in folder.rglob('*')}


def seconds(r):
    """The sheet's length, or the file's own when the sheet has none (half of them don't). 0 when neither is known."""
    path = names(r['folder']).get(r['file'])
    if r['seconds'] or not path:
        return r['seconds'] or 0
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(path)], capture_output=True, text=True).stdout
    return float(r or 0) if r.strip() != 'N/A' else 0


def sfx(a):
    words, rows = a.words.lower().split(), []
    for r in sfx_rows():
        hits = sum(3 * (w in r['file'].lower()) + (w in r['text']) for w in words)
        whole = all(w in r['text'] for w in words)
        if hits and a.pack.lower() in f"{r['pack']} {r['folder']}".lower():
            rows.append((whole, hits, r))
    if a.max is not None:                                                 # a length nobody knows can't be shown to fit
        with ThreadPoolExecutor(4) as pool:
            rows = [(*x[:2], {**x[2], 'seconds': s}) for x, s in zip(rows, pool.map(lambda x: seconds(x[2]), rows)) if 0 < s <= a.max]
    rows.sort(key=lambda x: (-x[0], -x[1], x[2]['seconds'] or 1e9))
    for _, _, r in rows[:a.top]:
        found = names(r['folder']).get(r['file'])
        print(f"{seconds(r):5.1f}s  {r['file']}\n        {found or r['folder']}")
    if not rows:
        print('No match. Try one plainer word.')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('index').set_defaults(fn=build)
    p = sub.add_parser('pick')
    p.add_argument('--length', type=float, required=True)
    for flag in ('--sponsored', '--vocals', '--json'):
        p.add_argument(flag, action='store_true')
    p.add_argument('--top', type=int, default=5)
    p.set_defaults(fn=pick)
    q = sub.add_parser('fit')
    q.add_argument('track'), q.add_argument('video'), q.add_argument('--out', required=True), q.add_argument('--mix')
    q.add_argument('--under', type=float, help='LU under the voice (default: from the style)')
    q.add_argument('--sponsored', action='store_true', help='Epidemic tracks only, at least 22 LU under')
    q.set_defaults(fn=fit)
    for x in (p, q):
        x.add_argument('--style', choices=sorted(STYLES), required=True), x.add_argument('--hook', type=float, required=True)
    s = sub.add_parser('sfx')
    s.add_argument('words'), s.add_argument('--max', type=float), s.add_argument('--pack', default=''), s.add_argument('--top', type=int, default=6)
    s.set_defaults(fn=sfx)
    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == '__main__':
    main()
