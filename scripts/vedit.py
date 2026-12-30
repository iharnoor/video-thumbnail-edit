#!/usr/bin/env python3
"""One entry point for the chores every edit repeats. Standard library only, so any python3 can start it.

  vedit.py doctor [--fix]              check python packages, ffmpeg filters, speech key, disk; --fix builds the venv
  vedit.py py SCRIPT|-|-c ... [args]   run python with numpy, pillow, scipy, cv2, soundfile and requests
  vedit.py sheet VIDEO OUT.jpg [--every S | --at 1.5,3,9] [--cols N] [--width PX]   labelled contact sheet
  vedit.py check VIDEO...              size, fps, duration, loudness and black sections, several files at once
  vedit.py music index|pick|fit|sfx    find a bed for a style, land its lift on the hook, search the SFX packs (music.py -h)
  vedit.py look VIDEO...               seconds where little is on screen or nothing moves (look.py -h)
"""
import argparse, functools, json, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

VENV = Path(os.environ.get('VEDIT_VENV', Path.home() / '.cache/vedit/venv'))
PACKAGES = {'numpy': 'numpy', 'PIL': 'pillow', 'scipy': 'scipy', 'cv2': 'opencv-python-headless',
            'soundfile': 'soundfile', 'requests': 'requests'}
FILTERS = ('drawtext', 'subtitles', 'zscale')
FULL = Path('/opt/homebrew/opt/ffmpeg-full/bin')
KEYS = ('ASSEMBLY_AI_KEY', 'ASSEMBLYAI_API_KEY')
JOBS = max(2, min(4, (os.cpu_count() or 4) // 2))   # leave room for a render or Final Cut


@functools.lru_cache(None)
def full_works():
    """ffmpeg-full can be installed yet fail to start after Homebrew upgrades one of its libraries."""
    try:
        return subprocess.run([FULL / 'ffmpeg', '-version'], capture_output=True).returncode == 0
    except OSError:
        return False


def env():
    e = dict(os.environ)
    if full_works():
        e['PATH'] = f"{FULL}{os.pathsep}{e.get('PATH', '')}"
    return e


def tool(name):
    found = shutil.which(name, path=env()['PATH'])
    if not found:
        sys.exit(f'{name} not found. Run: brew install ffmpeg')
    return found


def run(*cmd, check=True):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, stdin=subprocess.DEVNULL, env=env())
    if check and r.returncode:
        sys.exit(f"{Path(str(cmd[0])).name} failed: {r.stderr.decode(errors='ignore')[-600:]}")
    return r


def python():
    p = VENV / 'bin/python'
    if not p.exists():
        sys.exit(f'No venv at {VENV}. Run: vedit.py doctor --fix')
    return p


def missing_packages():
    p = VENV / 'bin/python'
    if not p.exists():
        return list(PACKAGES)
    code = 'import importlib.util as u,sys;print(*[m for m in sys.argv[1:] if u.find_spec(m) is None])'
    return run(p, '-c', code, *PACKAGES).stdout.decode().split()


def has_speech_key():
    """True or False only. The key itself is never returned or printed."""
    if any(os.environ.get(k) for k in KEYS):
        return True
    rc = Path.home() / '.zshrc'
    return rc.exists() and bool(re.search(rf"^\s*(?:export\s+)?(?:{'|'.join(KEYS)})=[\"']?[^\s\"'#]", rc.read_text(errors='ignore'), re.M))


def doctor(a):
    if a.fix and missing_packages():
        if not (VENV / 'bin/python').exists():
            run('uv', 'venv', '-q', '--python', '3.13', VENV)
        run('uv', 'pip', 'install', '-q', '-p', VENV / 'bin/python', *PACKAGES.values())
    gone = missing_packages()
    listed = run(tool('ffmpeg'), '-hide_banner', '-filters').stdout.decode()
    nofilter = [f for f in FILTERS if not re.search(rf' {f} ', listed)]
    free = shutil.disk_usage(Path.home()).free / 1e9
    rows = [('python packages', not gone, ', '.join(gone) or str(VENV)),
            ('ffmpeg', True, tool('ffmpeg')),
            ('ffmpeg text filters', None if nofilter else True, f"no {', '.join(nofilter)}; draw text with Pillow, or run: "
             f"brew {'reinstall' if FULL.is_dir() else 'install'} ffmpeg-full" if nofilter else 'all present'),
            ('speech key', has_speech_key(), 'ASSEMBLY_AI_KEY in the environment or ~/.zshrc'),
            ('disk', free > 40, f'{free:.0f} GB free (want 40)')]
    for name, ok, note in rows:
        print(f"{'warn' if ok is None else 'ok  ' if ok else 'FAIL'} {name}: {note}")
    return 1 if any(r[1] is False for r in rows) else 0


def probe(video):
    if not Path(video).is_file():
        sys.exit(f'No such video: {video}')
    r = run(tool('ffprobe'), '-v', 'error', '-show_entries',
            'stream=codec_type,codec_name,width,height,r_frame_rate,duration:format=duration', '-of', 'json', video)
    return json.loads(r.stdout)


def video_seconds(p):
    """Length of the picture. Audio can run a little longer, and there is no frame to grab there."""
    v = next((s for s in p['streams'] if s['codec_type'] == 'video'), {})
    return float(v.get('duration') or p['format']['duration'])


def times(duration, every=None, at=None):
    """Requested times inside the clip. A time past the end is an error, never a silently missing cell."""
    if at:
        ts = [float(x) for x in at.split(',')]
        late = [t for t in ts if t < 0 or t >= duration]
        if late:
            sys.exit(f'Times outside the {duration:.2f}s clip: {late}')
        return ts
    if every is None:
        every = max(duration / 24, 0.04)
    if every <= 0:
        sys.exit('--every must be above 0')
    return [i * every for i in range(int(duration / every) + 1) if i * every < duration - 0.05] or [0.0]


def sheet(a):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        if Path(sys.prefix) == VENV:
            raise
        p = python()
        os.execve(p, [str(p), *sys.argv], env())
    ts = times(video_seconds(probe(a.video)), a.every, a.at)
    ff = tool('ffmpeg')
    with tempfile.TemporaryDirectory() as tmp:
        def grab(job):
            i, t = job
            out = Path(tmp) / f'{i:05d}.jpg'
            r = run(ff, '-v', 'error', '-y', '-threads', '2', '-ss', f'{t:.4f}', '-i', a.video, '-frames:v', '1',
                    '-vf', f'scale={a.width}:-2', '-q:v', '2', out, check=False)
            if r.returncode or not out.exists():
                raise RuntimeError(f"No frame at {t:.2f}s. {r.stderr.decode(errors='ignore')[-300:]}")
            with Image.open(out) as im:
                return im.convert('RGB')
        try:
            with ThreadPoolExecutor(JOBS) as pool:
                ims = list(pool.map(grab, enumerate(ts)))
        except RuntimeError as e:
            sys.exit(str(e))
    cols = min(a.cols, len(ims))
    w, h = ims[0].size
    page = Image.new('RGB', (cols * (w + 4), -(-len(ims) // cols) * (h + 4)))
    d = ImageDraw.Draw(page)
    font = ImageFont.load_default(max(14, w // 11))
    for i, (t, im) in enumerate(zip(ts, ims)):
        x, y = i % cols * (w + 4), i // cols * (h + 4)
        page.paste(im, (x, y))
        label = f'{t:.2f}s'
        d.rectangle(d.textbbox((x + 6, y + 6), label, font=font), fill='black')
        d.text((x + 6, y + 6), label, font=font, fill='white')
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    page.save(a.out, quality=90)
    print(f'{Path(a.out).resolve()}  {len(ims)} frames')


def check_one(video):
    p = probe(video)
    v = next((s for s in p['streams'] if s['codec_type'] == 'video'), {})
    au = next((s for s in p['streams'] if s['codec_type'] == 'audio'), None)
    args = ['-vf', 'scale=320:-2,blackdetect=d=0.1'] if v else []
    args += ['-af', 'ebur128=peak=true'] if au else []
    log = run(tool('ffmpeg'), '-hide_banner', '-loglevel', 'level+info', '-nostats', '-threads', '3', '-i', video, *args, '-f', 'null', '-').stderr.decode(errors='ignore')
    damage = re.findall(r'\[(?:error|fatal)\] (.+)', log)
    tail = log.rsplit('Summary:', 1)[-1] if au else ''
    get = lambda k: (re.search(rf'{k}:\s+(-?[\d.]+|-inf)', tail) or [None, 'n/a'])[1]
    black = re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', log)
    line = (f"{Path(video).name}: {v.get('width')}x{v.get('height')} {v.get('r_frame_rate')} {v.get('codec_name')} "
            f"{float(p['format']['duration']):.2f}s | audio {au['codec_name'] if au else 'NONE'} {get('I')} LUFS, "
            f"LRA {get('LRA')}, peak {get('Peak')} dBFS | black {', '.join(f'{s}-{e}' for s, e in black) or 'none'}")
    return (f'{line} | DAMAGED: {len(damage)} decode errors, first: {damage[0][:120]}' if damage else line), not damage


def check(a):
    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(check_one, a.videos))
    for line, _ in results:
        print(line)
    return 0 if all(ok for _, ok in results) else 1


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] in (['music'], ['look']):
        argv = ['py', str(Path(__file__).resolve().with_name(argv[0] + '.py')), *argv[1:]]
    if argv[:1] == ['py']:
        p = python()
        os.execve(p, [str(p), *argv[1:]], env())
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    d = sub.add_parser('doctor'); d.add_argument('--fix', action='store_true'); d.set_defaults(fn=doctor)
    s = sub.add_parser('sheet'); s.add_argument('video'); s.add_argument('out')
    g = s.add_mutually_exclusive_group(); g.add_argument('--every', type=float); g.add_argument('--at')
    s.add_argument('--cols', type=int, default=6); s.add_argument('--width', type=int, default=216); s.set_defaults(fn=sheet)
    c = sub.add_parser('check'); c.add_argument('videos', nargs='+'); c.set_defaults(fn=check)
    a = ap.parse_args(argv)
    return a.fn(a) or 0


if __name__ == '__main__':
    sys.exit(main())
