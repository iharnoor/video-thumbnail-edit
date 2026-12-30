"""Documentary Red sample stills, the gallery screenshot, the Style picker storyboard and an animatic.
Usage: python3 sample.py <repo> [--animatic out.mp4]     (Pillow only; ffmpeg for the animatic)
Everything comes from this repo: Harnoor's own leather-jacket cutouts and balcony photo in
styles/thumbnails/harnoor-faces/, drawn objects and a made-up sample script ("Start with a bad
draft..."). Each still is one settled frame of a scene, so the stills and the motion can't drift apart.
The animatic is silent and is never committed."""
import os
import subprocess
import sys
from functools import lru_cache
REPO = os.path.abspath(sys.argv[1])
sys.path.insert(0, REPO + '/.claude/skills/documentary-red-style/kit')
import documentaryred as dr
from documentaryred import INK, RED, WHITE, W, H, FPS
from PIL import Image, ImageDraw, ImageFont

FACES = REPO + '/styles/thumbnails/harnoor-faces/'
OUT = REPO + '/styles/samples/documentary-red'
os.makedirs(OUT, exist_ok=True)


@lru_cache(maxsize=8)
def person(name):
    return dr.clean_edge(dr.mono(Image.open(f'{FACES}{name} - Cutout.png').convert('RGBA')))


@lru_cache(maxsize=1)
def balcony():
    im = Image.open(FACES + 'Serious - Balcony - Looking at Camera.jpg')
    im.thumbnail((2200, 2200))
    return dr.mono(im, gain=1.4).point(lambda v: int(v * .66))   # dark enough for a white name


def page(f, n, k=1.0):
    return dr.chrome(f, 'Harnoor Singh', 'On first drafts', n, 'Sample script, own photos', k)


def foot(f):
    """The source line in its light colour. Draw it after anyone standing on the bottom edge."""
    return dr.chrome(f, '', '', '', 'Sample script, own photos', dark=True)


# ---------- scenes: each takes t (seconds since its transition began) ----------
def hook(t):
    f = page(dr.paper(), 1, t / 0.4)
    dr.disc(f, 575, 1150, 455)
    dr.run(f, [('Start', 'light', INK, 0), ('with', 'light', INK, .13), ('a', 'light', INK, .26)], 350, t, center=True)
    dr.hero(f, [('bad', INK, .4), ('draft', INK, .62)], 548, t)
    return foot(dr.cutout(f, person('Shocked - Leather Jacket 02'), dy=310, scale=dr.push(t)))


def cut(t):
    f = page(dr.paper(), 2)
    card = dr.photo_card(dr.layer(), balcony(), (120, 600, 880, 1520), focus=(0.44, 0.5))
    if t >= .4:
        dr.hero(card, [('take one', WHITE, 0)], 1312, size=176, max_w=700, x=150)
    dr.sliced(f, card, 1256, (t - .95) / .13)
    dr.run(f, [('then', 'light', INK, .7), ('cut', 'bold', RED, .95, 150)], 370, t)
    return dr.run(f, [('it', 'light', INK, 1.2), ('in', 'light', INK, 1.32), ('half', 'light', INK, 1.45)], 468, t)


def still_fails(t):
    f = dr.room()
    dr.ghost(f, 'still', 640, t)
    dim = 1 - .5 * dr.smooth((t - .95) / .4)
    dr.cutout(f, person('Skeptical - Leather Jacket 02'), dy=170, scale=dr.push(t), light=dim)
    dr.run(f, [('And', 'light', WHITE, .3), ('it', 'light', WHITE, .42)], 330, t)
    dr.run(f, [('still', 'bold', WHITE, .55)], 422, t)
    dr.run(f, [("doesn't", 'light', WHITE, .85)], 1545, t, center=True)
    return foot(dr.hero(f, [('work', WHITE, 1.1)], 1720, t))


def seats(f, level):
    d = ImageDraw.Draw(f)
    for r in range(6):
        y, w = 1330 + r * r * 13 + r * 38, 58 + r * 15
        g = int((16 + r * 5) + 62 * level * (1 - r * .09))
        for i in range(-12, 13):
            x = W / 2 + (i + (r % 2) / 2) * w * 1.16
            if -w < x < W + w:
                d.rounded_rectangle((x - w / 2, y, x + w / 2, y + w * 1.5), w * .24, fill=(g, g, g), outline=(8, 9, 9), width=3)
    return f


def nobody(t):
    lv = [1 - dr.clamp((t - s) / .1) for s in (.62, .86, 1.10, 1.34)]
    f = seats(dr.room(), sum(lv) / 4)
    dr.lights(f, lv)
    dr.run(f, [('Nobody', 'light', WHITE, .1)], 830, t, center=True)
    return foot(dr.hero(f, [('watched', WHITE, .45)], 1010, t))


def hundreds(t):
    f = dr.room()
    dr.disc(f, 540, 960, 250 + 270 * dr.ease(t / 1.4))
    dr.pour(f, t, front=False)
    dr.run(f, [('So', 'light', WHITE, .1), ('you', 'light', WHITE, .2), ('throw', 'light', WHITE, .3), ('out', 'light', WHITE, .42)],
           800, t, center=True)
    dr.hero(f, [('hundreds', WHITE, .6)], 990, t)
    dr.run(f, [('of', 'light', WHITE, .95), ('takes', 'bold', WHITE, 1.05)], 1108, t, center=True)
    return foot(dr.pour(f, t, front=True, clear=(690, 1150)))


def going(t):
    f = foot(dr.room())
    dr.ghost(f, 'keep', 640, t)
    dr.portrait(f, person('Surprised - Leather Jacket 01'), 540, 980, 340, focus=(.56, .43), zoom=.98 * dr.push(t), k=t / .15)
    dr.run(f, [('But', 'light', WHITE, .2), ('you', 'light', WHITE, .32)], 520, t, x=170)
    return dr.run(f, [('keep', 'light', WHITE, .5), ('going', 'bold', WHITE, .7)], 1470, t, x=470)


BIN = (330, 890, 1120, 1690)                          # top-left x, top-right x, rim y, floor y


def basket(f, front):
    """The waste basket: a glowing white wire outline with a red rim. Back half, then the ball, then this."""
    lay = dr.layer()
    d = ImageDraw.Draw(lay)
    x0, x1, y0, y1 = BIN
    mid, rx, ry = (x0 + x1) / 2, (x1 - x0) / 2, 46
    if not front:
        d.arc((x0, y0 - ry, x1, y0 + ry), 180, 360, fill=RED + (255,), width=12)
    else:
        for i in range(9):
            u = -1 + i / 4
            bow = ry * (1 - u * u) ** .5
            d.line((mid + u * rx, y0 + bow, mid + u * rx * .74, y1 + bow * .7), fill=(236, 236, 230, 255), width=5)
        for v in (.36, .7, 1):
            q, yy = rx * (1 - .26 * v), y0 + (y1 - y0) * v
            d.arc((mid - q, yy - ry * .85, mid + q, yy + ry * .85), 0, 180, fill=(236, 236, 230, 255), width=5)
        d.arc((x0, y0 - ry, x1, y0 + ry), 0, 180, fill=RED + (255,), width=14)
    dr.put(f, lay, 16, .5)
    return dr.put(f, lay)


def arc(t, x0, y0, x1, y1, lift):
    return x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - lift * 4 * t * (1 - t)


def again(t):
    f = foot(dr.room())
    basket(f, False)
    ball = None
    for start, side in ((.55, 1), (1.05, -1)):         # two misses, off the rim and away
        u = (t - start) / .42
        if 0 <= u < 1:
            hit = (BIN[1] - 20, BIN[2] - 60) if side > 0 else (BIN[0] + 20, BIN[2] - 60)
            ball = arc(u / .6, 540 - side * 640, 1000, *hit, 190) if u < .6 else arc((u - .6) / .4, *hit, hit[0] + side * 420, 1300, 170)
    u = (t - 1.6) / .5                                 # the third one goes in
    if u >= 0:
        ball = arc(u / .6, -90, 1000, 610, BIN[2] - 40, 230) if u < .6 else (610, min(1590, BIN[2] - 40 + 510 * ((u - .6) / .4) ** 2))
    if ball:
        dr.stamp(f, dr.crumple(84, 5, round(t * 9) * .4), *ball)
    basket(f, True)
    dr.run(f, [('Try', 'light', WHITE, .1), ('it', 'light', WHITE, .2), ('again', 'bold', WHITE, .32, 132)], 350, t)
    dr.run(f, [('and', 'light', WHITE, .72), ('again', 'bold', WHITE, .84)], 452, t)
    return dr.run(f, [('and', 'light', WHITE, 1.22), ('again', 'bold', WHITE, 1.34)], 544, t)


def dont_need(t):
    f = dr.red_field()
    dr.ghost(f, "don't", 730, t, alpha=.13, col=WHITE)
    dr.cutout(f, person('Shocked - Leather Jacket 04'), dy=290, scale=dr.push(t))
    dr.run(f, [('You', 'light', WHITE, .3)], 330, t)
    return foot(dr.run(f, [("don't", 'bold', WHITE, .45, 150), ('need', 'light', WHITE, .75, 150)], 472, t))


def perfect(t):
    f = foot(dr.room())
    dr.disc(f, 540, 960, 380, dr.ROOM_RED, soft=90)
    dr.stamp(f, dr.crumple(350, 7, round(t * 12) * .05), 540, 960)
    lay = dr.layer()
    dr.hero(lay, [('perfect', (0, 0, 0), .25)], 1020, t)
    dr.put(f, lay, 14, .75)                            # a soft shadow so white holds on the pale paper
    dr.hero(f, [('perfect', WHITE, .25)], 1020, t)
    return dr.strike(f, 70, 1016, 972, (t - .75) / .2, width=16)


def close(t):
    f = page(dr.paper(), 3, (t - .2) / .4)
    dr.disc(f, 575, 1150, 455)
    dr.run(f, [('Just', 'light', INK, .45)], 350, t, center=True)
    dr.hero(f, [('post', INK, .65), ('it.', RED, .9)], 548, t)
    return foot(dr.cutout(f, person('Smile - Leather Jacket 04'), dy=330, scale=dr.push(t, dur=1.0)))


# (scene, seconds, transition into the NEXT scene, its length, file name, storyboard note)
CUT = [
    (hook, 1.75, 'left', .43, '1_hook', 'Paper: thin line, huge key word, red disc'),
    (cut, 2.5, 'up', .43, '2_cut', '"Cut" slices the card and the name'),
    (still_fails, 2.0, 'hard', 0, '3_dark_face', 'Dark room, ghost word, light drops'),
    (nobody, 2.0, 'dissolve', .2, '4_lights_out', 'Lamps go out one by one on the word'),
    (hundreds, 2.1, 'shrink', .3, '5_hundreds', 'Paper balls pour in front and behind'),
    (going, 1.6, 'dissolve', .2, '6_portrait', 'Disc shrinks to a ringed portrait'),
    (again, 2.5, 'burst', .4, '7_again', 'Lines stack; two misses, one lands'),
    (dont_need, 1.6, 'left', .4, '8_red_field', 'The one all-red beat, on the turn'),
    (perfect, 1.5, 'open', .4, '9_perfect', 'Key word struck through in red'),
    (close, 2.6, None, 0, '10_close', 'Back to paper, last word red, then still'),
]


def frame_at(i, t):
    """Frame of scene i at t, blended into scene i+1 during its transition."""
    fn, dur, how, d = CUT[i][:4]
    a = fn(t)
    if not how or t < dur - d or how == 'hard':
        return a
    tt = t - (dur - d)
    k, b = (tt + 1 / FPS) / d, CUT[i + 1][0](tt)
    if how in ('left', 'up'):
        return dr.whip(a, b, k, how)
    if how == 'dissolve':
        return dr.dissolve(a, b, k)
    if how == 'shrink':                                # the disc closes onto the portrait
        red = dr.disc_wipe(b, dr.red_field(), 1 - .72 * dr.ease(k), 540, 980)
        return dr.dissolve(dr.dissolve(a, red, k * 3), b, (k - .7) / .3)
    if how == 'burst':                                 # red opens out of the ball, then the face is there
        return dr.dissolve(dr.disc_wipe(a, dr.red_field(), dr.smooth(k * 1.4), 610, 1560), b, (k - .75) / .25)
    return dr.disc_wipe(a, b, dr.smooth(k))            # 'open': paper opens through the circle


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
        t = {'4_lights_out': 1.12, '7_again': 1.84}.get(name, dur - d - 1 / FPS)
        fn(t).save(f'{OUT}/{name}.jpg', quality=88)
    Image.open(f'{OUT}/1_hook.jpg').resize((540, 960), Image.LANCZOS).save(
        f'{REPO}/styles/screenshots/documentary-red.jpg', quality=88)


def storyboard():
    """Same sheet layout as the other styles (1080 wide, 3x2 panels)."""
    f = lambda n, s: ImageFont.truetype(f'{REPO}/fonts/poppins/Poppins-{n}.ttf', s)
    sheet = Image.new('RGB', (1080, 1552), (250, 248, 244))
    d = ImageDraw.Draw(sheet)
    d.text((24, 22), 'Documentary Red', font=f('ExtraBold', 38), fill=(20, 20, 20))
    d.text((24, 70), 'Documentary Red sample stills, 9:16.', font=f('Regular', 19), fill=(70, 70, 70))
    d.rounded_rectangle((24, 102, 330, 132), 15, fill=(60, 110, 200))
    d.text((38, 117), "MOCK ON HARNOOR'S PHOTOS", font=f('SemiBold', 17), fill='white', anchor='lm')
    pick = [c for c in CUT if c[4] in ('1_hook', '2_cut', '4_lights_out', '5_hundreds', '9_perfect', '10_close')]
    for i, c in enumerate(pick):
        x, y = 24 + (i % 3) * 352, 142 + (i // 3) * 681
        sheet.paste(Image.open(f'{OUT}/{c[4]}.jpg').resize((328, 583), Image.LANCZOS), (x, y))
        d.text((x, y + 592), f'panel {i + 1}', font=f('Bold', 19), fill=(20, 20, 20))
        d.text((x, y + 618), c[5], font=f('Regular', 16), fill=(60, 60, 60))
    d.text((24, 1512), "Mock frames from Harnoor's own photos in this repo; drawn objects and a sample script; no reference frames.",
           font=f('Regular', 15), fill=(90, 90, 90))
    sheet.save(f'{REPO}/styles/storyboards/documentary-red.jpg', quality=88)


if __name__ == '__main__':
    stills()
    storyboard()
    if '--animatic' in sys.argv:
        animatic(sys.argv[sys.argv.index('--animatic') + 1])
    print('ok')
