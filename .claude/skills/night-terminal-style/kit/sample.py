"""Night Terminal sample stills, the gallery screenshot, the Style picker storyboard and an animatic.
Usage: python3 sample.py <repo> [--animatic out.mp4]     (Pillow only; ffmpeg for the animatic)
Everything is drawn: a made-up sample script ("I traced one cache miss"), synthetic desk,
console, terminal, boards and night B-roll. No reference frames. The animatic is silent
and is never committed."""
import os
import subprocess
import sys
REPO = os.path.abspath(sys.argv[1])
sys.path.insert(0, REPO + '/.claude/skills/night-terminal-style/kit')
import nightterminal as nt
from nightterminal import W, H, FPS
from PIL import Image, ImageDraw, ImageFont

OUT = REPO + '/styles/samples/night-terminal'
os.makedirs(OUT, exist_ok=True)


def hook(t):
    f = nt.push(nt.desk('term', t, figurine=False, prompt='lookup cache'), t, 0.05, 2.2)
    nt.opening_title(f, 'I traced one cache miss')
    return f


def console(t):
    f = nt.push(nt.console(), t, 0.04, 2.4)
    return f


def logs(t):
    f = nt.push(nt.terminal(highlight=2, callout='No such key', t=t), t, 0.05, 3.0)
    return f


def layers(t):
    f = nt.layers_board(min(1.0, t / 1.2), plate=nt.racks(t))
    return f


def keys(t):
    f = nt.key_board(min(1.0, t / 1.4))
    return f


def flow(t):
    f = nt.flow_board(min(1.0, t / 1.3), plate=nt.aisle(t))
    return f


def checks(t):
    f = nt.checks_board(min(1.0, t / 1.2), plate=nt.terminal(t=1.0))
    return f


def miss(t):
    f = nt.miss_board(min(1.0, t / 1.0))
    return f


def costs(t):
    f = nt.cost_board(min(1.0, t / 1.1), plate=nt.windows(t))
    return f


def close(t):
    f = nt.city(t)
    nt.opening_title(f, 'The miss was the story', y=168)
    return f


# Captions sit on their own layer over the transitions, so they hard-cut and never whip, zoom or fade.
CAPTIONS = {
    hook: ('I traced one cache miss', {}),
    console: ('the key was not on the edge', {'y': 250, 'size': 44, 'bright': True}),
    logs: ('even keys that do not exist', {}),
    layers: ('one machine, four layers', {}),
    keys: ('twelve million lookups', {}),
    flow: ('most of it is automated', {}),
    checks: ('deny the unknown key', {}),
    miss: ('then the origin answered', {}),
    costs: ('the miss pays for the origin', {}),
    close: ('the miss was the whole story', {}),
}


# (scene, seconds, transition into the NEXT scene, its length, file name, storyboard note)
CUT = [
    (hook, 2.2, 'hard', 0, '1_hook', 'Night desk, opening title, lower-third caption'),
    (console, 2.2, 'portal', .55, '2_console', 'Bright console, caption moves up'),
    (logs, 2.6, 'dissolve', .25, '3_logs', 'Blue highlight, amber callout, cyan IP'),
    (layers, 2.4, 'left', .4, '4_layers', 'Board over dimmed racks, layers stagger'),
    (keys, 2.4, 'left', .4, '5_keys', 'Key parts, then the big number'),
    (flow, 2.3, 'hard', 0, '6_flow', 'Automated traffic over the server aisle'),
    (checks, 2.4, 'dissolve', .25, '7_checks', 'Cyan allow, coral Blocked'),
    (miss, 2.0, 'left', .4, '8_miss', 'Cache miss board, cyan key'),
    (costs, 2.3, 'portal', .55, '9_costs', 'Hit versus miss over night windows'),
    (close, 2.6, None, 0, '10_close', 'Night city close, last line holds'),
]


def captioned(f, fn):
    text, options = CAPTIONS[fn]
    return nt.caption(f, text, **options)


def frame_at(i, t):
    fn, dur, how, d = CUT[i][:4]
    a = fn(t)
    if not how or t < dur - d or how == 'hard':
        return captioned(a, fn)
    tt, after = t - (dur - d), CUT[i + 1][0]
    k, b = (tt + 1 / FPS) / d, after(tt)
    if how in ('left', 'up'):
        f = nt.whip(a, b, k, how)
    elif how == 'portal':
        f = nt.portal(a, b, k)
    else:
        f = nt.dissolve(a, b, k)
    return captioned(f, fn if k < .5 else after)


def animatic(path):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
           '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path]
    p, n = subprocess.Popen(cmd, stdin=subprocess.PIPE), 0
    skip = 0.0
    for i, (_, dur, _, d, *_) in enumerate(CUT):
        for j in range(round(skip * FPS), round(dur * FPS)):
            p.stdin.write(frame_at(i, j / FPS).tobytes())
            n += 1
        skip = d
    p.stdin.close()
    if p.wait():
        raise SystemExit('ffmpeg failed')
    print(f'{path}: {n} frames, {n / FPS:.1f} s')


def stills():
    for fn, dur, how, d, name, _ in CUT:
        t = dur - d - 1 / FPS
        captioned(fn(t), fn).save(f'{OUT}/{name}.jpg', quality=88)
    Image.open(f'{OUT}/3_logs.jpg').resize((540, 960), Image.LANCZOS).save(
        f'{REPO}/styles/screenshots/night-terminal.jpg', quality=88)


def storyboard():
    f = lambda n, s: ImageFont.truetype(f'{REPO}/fonts/poppins/Poppins-{n}.ttf', s)
    sheet = Image.new('RGB', (1080, 1552), (250, 248, 244))
    d = ImageDraw.Draw(sheet)
    d.text((24, 22), 'Night Terminal', font=f('ExtraBold', 38), fill=(20, 20, 20))
    d.text((24, 70), 'Night Terminal sample stills, 9:16.', font=f('Regular', 19), fill=(70, 70, 70))
    d.rounded_rectangle((24, 102, 360, 132), 15, fill=(60, 110, 200))
    d.text((38, 117), 'DRAWN SAMPLE, NO REFERENCE FRAMES', font=f('SemiBold', 16), fill='white', anchor='lm')
    notes = {
        '1_hook': 'Night desk, title, caption',
        '3_logs': 'Blue box, amber callout',
        '4_layers': 'Layers over dimmed racks',
        '5_keys': 'Key parts and big number',
        '7_checks': 'Cyan allow, coral Blocked',
        '10_close': 'Night city close',
    }
    pick = [c for c in CUT if c[4] in notes]
    for i, c in enumerate(pick):
        x, y = 24 + (i % 3) * 352, 142 + (i // 3) * 681
        sheet.paste(Image.open(f'{OUT}/{c[4]}.jpg').resize((328, 583), Image.LANCZOS), (x, y))
        d.text((x, y + 592), f'panel {i + 1}', font=f('Bold', 19), fill=(20, 20, 20))
        d.text((x, y + 618), notes[c[4]], font=f('Regular', 16), fill=(60, 60, 60))
    d.text((24, 1512), 'Drawn sample stills and a made-up cache-miss script; no reference frames, footage or lines.',
           font=f('Regular', 15), fill=(90, 90, 90))
    sheet.save(f'{REPO}/styles/storyboards/night-terminal.jpg', quality=88)


if __name__ == '__main__':
    stills()
    storyboard()
    if '--animatic' in sys.argv:
        animatic(sys.argv[sys.argv.index('--animatic') + 1])
    print('ok')
