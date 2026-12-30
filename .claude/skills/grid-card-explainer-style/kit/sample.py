"""Grid Card Explainer sample stills, the gallery screenshot, the Style picker storyboard and an animatic.
Usage: python3 sample.py <repo> [--animatic out.mp4]     (Pillow only; ffmpeg for the animatic)
Everything is drawn: a made-up sample script ("Why does a cache miss cost more?"), a drawn
presenter stand-in, ivory grid cards and dark navy diagrams. No reference frames. The animatic
is silent and is never committed."""
import os
import subprocess
import sys
REPO = os.path.abspath(sys.argv[1])
sys.path.insert(0, REPO + '/.claude/skills/grid-card-explainer-style/kit')
import gridcard as gc
from gridcard import W, H, FPS
from PIL import Image, ImageDraw, ImageFont

OUT = REPO + '/styles/samples/grid-card-explainer'
os.makedirs(OUT, exist_ok=True)

LINES = ['int hit = cache_get(k);', 'if (hit) return hit;', 'return origin(k);']
BINARY = ['01101100 01101111 01101111', '01101011 01110101 01110000', '01101101 01101001 01110011']
CODE = ['int hit = cache_get(k);', 'if (hit) return hit;', 'return origin(k);']


def hook(t):
    f = gc.presenter(t)
    gc.hook_title(f, 'Why cache misses', 'cost', 'more')
    gc.editor_card(f, LINES, typed=min(1, t / 1.6), convert=0, glow=0)
    return f


def binary(t):
    f = gc.presenter(t)
    gc.hook_title(f, 'Why cache misses', 'cost', 'more')
    gc.editor_card(f, LINES, typed=1, convert=min(1, 0.4 + t / 1.2), glow=1, binary=BINARY)
    return f


def comment(t):
    f = gc.presenter(t)
    gc.hook_title(f, 'Why cache misses', 'cost', 'more')
    gc.comment_card(f, 'why is a miss slower than a hit on the same key?', min(1, t / 0.3))
    return f


def card(t):
    f = gc.presenter(t)
    gc.grid_card(f, '01  ·  HIT PATH', 'The cache answers first', 'cache', f'T+{t:05.2f}')
    gc.flow(f, min(1, t / 1.2))
    return f


def stream(t):
    f = gc.dark_board()
    gc.stream(f, t, 1)
    return f


def code(t):
    f = gc.presenter(t)
    gc.grid_card(f, '02  ·  SIZE', 'A miss walks further', 'miss', f'T+{4 + t:05.2f}')
    gc.code_card(f, CODE, highlight='origin', tag='MISS', k=min(1, t / 1.0))
    return f


def compare(t):
    f = gc.dark_board()
    gc.compare(f, t, min(1, t / 1.4))
    return f


def returned(t):
    f = gc.presenter(t)
    gc.grid_card(f, '02  ·  SIZE', 'A miss walks further', 'miss', f'T+{8 + t:05.2f}')
    gc.code_card(f, ['bytes = origin_read(k);', 'cache_put(k, bytes);', 'return bytes;'],
                 highlight='origin_read', tag='FILL', k=1)
    return f


def loop(t):
    f = gc.dark_board()
    gc.loop(f, t, min(1, t / 1.2))
    return f


def close(t):
    f = gc.presenter(t)
    gc.final_prompt(f, 'echo', 'keep the hit', typed=min(1, t / 0.8), blink=True)
    return f


CAPTIONS = {
    hook: ('why do misses', {}),
    binary: ('cost more?', {}),
    comment: ('a viewer asked', {}),
    card: ('the cache hits', {}),
    stream: ('live traffic fills it', {}),
    code: ('a miss walks on', {}),
    compare: ('much larger', {}),
    returned: ('then it fills', {}),
    loop: ('the loop repeats', {}),
    close: ('keep the hit', {}),
}

# (scene, seconds, transition into the NEXT scene, its length, file name, storyboard note)
CUT = [
    (hook, 2.2, 'hard', 0, '1_hook', 'Hook title, editor card, chest caption'),
    (binary, 2.0, 'dissolve', .13, '2_binary', 'Editor converts, blue glow'),
    (comment, 2.2, 'hard', 0, '3_comment', 'Comment card under the title'),
    (card, 2.4, 'dissolve', .23, '4_card', 'Chapter 01 ivory grid card'),
    (stream, 3.2, 'dissolve', .23, '5_stream', 'Dark data-stream diagram'),
    (code, 2.4, 'dissolve', .23, '6_code', 'Chapter 02 code card'),
    (compare, 3.4, 'dissolve', .23, '7_compare', 'Dark size comparison'),
    (returned, 2.4, 'dissolve', .23, '8_return', 'Same card after the diagram'),
    (loop, 3.2, 'dissolve', .23, '9_loop', 'Dark loop diagram'),
    (close, 2.6, None, 0, '10_close', 'Typed monospace conclusion'),
]


def captioned(f, fn):
    text, options = CAPTIONS[fn]
    return gc.caption(f, text, **options)


def frame_at(i, t):
    fn, dur, how, d = CUT[i][:4]
    a = fn(t)
    if not how or t < dur - d or how == 'hard':
        return captioned(a, fn)
    tt, after = t - (dur - d), CUT[i + 1][0]
    k, b = (tt + 1 / FPS) / d, after(tt)
    f = gc.dissolve(a, b, k)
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
    Image.open(f'{OUT}/4_card.jpg').resize((540, 960), Image.LANCZOS).save(
        f'{REPO}/styles/screenshots/grid-card-explainer.jpg', quality=88)


def storyboard():
    f = lambda n, s: ImageFont.truetype(f'{REPO}/fonts/poppins/Poppins-{n}.ttf', s)
    sheet = Image.new('RGB', (1080, 1552), (250, 248, 244))
    d = ImageDraw.Draw(sheet)
    d.text((24, 22), 'Grid Card Explainer', font=f('ExtraBold', 38), fill=(20, 20, 20))
    d.text((24, 70), 'Grid Card Explainer sample stills, 9:16.', font=f('Regular', 19), fill=(70, 70, 70))
    d.rounded_rectangle((24, 102, 360, 132), 15, fill=(60, 110, 200))
    d.text((38, 117), 'DRAWN SAMPLE, NO REFERENCE FRAMES', font=f('SemiBold', 16), fill='white', anchor='lm')
    notes = {
        '1_hook': 'Hook title and editor',
        '3_comment': 'Viewer comment card',
        '4_card': 'Chapter 01 grid card',
        '7_compare': 'Dark size comparison',
        '8_return': 'Same card after diagram',
        '10_close': 'Typed conclusion',
    }
    pick = [c for c in CUT if c[4] in notes]
    for i, c in enumerate(pick):
        x, y = 24 + (i % 3) * 352, 142 + (i // 3) * 681
        sheet.paste(Image.open(f'{OUT}/{c[4]}.jpg').resize((328, 583), Image.LANCZOS), (x, y))
        d.text((x, y + 592), f'panel {i + 1}', font=f('Bold', 19), fill=(20, 20, 20))
        d.text((x, y + 618), notes[c[4]], font=f('Regular', 16), fill=(60, 60, 60))
    d.text((24, 1512), 'Drawn sample stills and a made-up cache-miss script; no reference frames, footage or lines.',
           font=f('Regular', 15), fill=(90, 90, 90))
    sheet.save(f'{REPO}/styles/storyboards/grid-card-explainer.jpg', quality=88)


if __name__ == '__main__':
    stills()
    storyboard()
    if '--animatic' in sys.argv:
        animatic(sys.argv[sys.argv.index('--animatic') + 1])
    print('ok')
