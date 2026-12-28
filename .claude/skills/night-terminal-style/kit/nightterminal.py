"""Night Terminal kit (see ../SKILL.md). Learned from a reference reel, Dec 2026.
A faceless 9:16 tech documentary: filmed night-desk laptop, real terminal and console
proof, near-black diagram boards with cyan / amber / coral labels, night B-roll, and
white sentence-case lower-third captions. Every function draws on or returns a
1080x1920 PIL frame; t is seconds since the element started, k is 0-1 progress.
A build loops frames and pipes them to ffmpeg. Stills and animatic: kit/sample.py.
Fonts in the repo: Inter for boards, Poppins for captions, VT323 for terminal logs."""
import math
import os
import random
from functools import lru_cache
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
INTER = ROOT + 'fonts/inter/Inter[opsz,wght].ttf'
POPPINS = ROOT + 'fonts/poppins/'
VT323 = ROOT + 'fonts/vt323/VT323-Regular.ttf'
W, H, FPS = 1080, 1920, 30
BOARD, BOARD_LO = (4, 8, 14), (0, 6, 14)          # #04080E / #00060E
TERM = (14, 15, 18)                               # #0E0F12
DESK, WOOD = (27, 28, 33), (82, 60, 49)            # #1B1C21 / #523C31
CITY = (10, 26, 46)                               # #0A1A2E
PAGE, CHROME = (253, 253, 253), (38, 37, 40)       # #FDFDFD / #262528
TITLE, SUB = (244, 244, 241), (195, 205, 217)      # #F4F4F1 / #C3CDD9
CYAN, CYAN_HI = (128, 225, 220), (153, 221, 223)   # #80E1DC / #99DDDF
AMBER, AMBER_HI = (241, 201, 154), (243, 199, 148)
CORAL = (236, 147, 134)                           # #EC9386
HILITE = (70, 86, 155)                            # #46569B
CAP = (250, 251, 255)                             # #FAFBFF
GREEN = (92, 214, 140)
MARGIN = 96
CAP_Y, CAP_TOP = 1448, 310                         # glyph top ~1415; bright-page caption
BIG, SMALL, SUB_SZ, CYAN_SZ, AMBER_SZ = 76, 54, 38, 46, 34


def clamp(x): return max(0.0, min(1.0, x))
def ease(x): return 1 - (1 - clamp(x)) ** 3
def smooth(x): return clamp(x) ** 2 * (3 - 2 * clamp(x))


@lru_cache(maxsize=64)
def inter(size, weight=560):
    f = ImageFont.truetype(INTER, size)
    f.set_variation_by_axes([32, weight])
    return f


@lru_cache(maxsize=16)
def poppins(size, name='SemiBold'):
    return ImageFont.truetype(POPPINS + f'Poppins-{name}.ttf', size)


@lru_cache(maxsize=8)
def mono(size):
    return ImageFont.truetype(VT323, size)


def layer():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))


def _over(frame, rgb, xy, mask):
    """Lay colour on the frame through a mask. A clear RGBA frame keeps the true colour under soft
    edges; a plain paste would mix it with the black behind and darken every exported overlay."""
    if frame.mode != 'RGBA':
        frame.paste(rgb, xy, mask)
        return frame
    src = rgb.convert('RGBA')
    src.putalpha(mask)
    tile = frame.crop((*xy, xy[0] + src.width, xy[1] + src.height))
    tile.alpha_composite(src)
    frame.paste(tile, xy)
    return frame


def put(frame, lay, blur=0.0, alpha=1.0, dx=0, dy=0):
    box = lay.getchannel('A').getbbox()
    if not box or alpha <= 0:
        return frame
    p = int(blur * 3) + 2
    im = Image.new('RGBA', (box[2] - box[0] + 2 * p, box[3] - box[1] + 2 * p), (0, 0, 0, 0))
    im.paste(lay.crop(box), (p, p))
    if blur > 0.3:
        a = im.getchannel('A')
        flat = Image.composite(im.convert('RGB'), Image.new('RGB', im.size, (8, 10, 14)),
                               a.point(lambda v: 255 if v > 8 else 0))
        im = flat.filter(ImageFilter.GaussianBlur(blur)).convert('RGBA')
        im.putalpha(a.filter(ImageFilter.GaussianBlur(blur)))
    a = im.getchannel('A')
    return _over(frame, im.convert('RGB'), (box[0] - p + int(dx), box[1] - p + int(dy)),
                 a.point(lambda v: int(v * alpha)) if alpha < 1 else a)


@lru_cache(maxsize=8)
def _noise(seed, cell, blur):
    rnd = random.Random(seed)
    im = Image.frombytes('L', (W // cell, H // cell), rnd.randbytes((W // cell) * (H // cell)))
    return im.filter(ImageFilter.GaussianBlur(blur)).resize((W, H), Image.BICUBIC)


@lru_cache(maxsize=4)
def _falloff(rx, ry, blur):
    m = Image.new('L', (W // 4, H // 4), 0)
    ImageDraw.Draw(m).ellipse((W / 8 - rx / 4, H / 8 - ry / 4, W / 8 + rx / 4, H / 8 + ry / 4), 255)
    return m.filter(ImageFilter.GaussianBlur(blur / 4)).resize((W, H), Image.BICUBIC)


def _grain(im, div):
    g = _noise(7, 2, 0.7).point(lambda v: 128 + round((v - 128) / div)).convert('RGB')
    return ImageChops.add(im, g, 1, -128)


@lru_cache(maxsize=1)
def _board():
    im = Image.composite(Image.new('RGB', (W, H), BOARD), Image.new('RGB', (W, H), BOARD_LO),
                         _falloff(720, 1180, 280))
    return _grain(im, 22)


def board():
    """Near-black diagram ground. Left-aligned type starts at x 96."""
    return _board().copy()


def dim(im, amount=0.38, blur=0):
    """Dim a plate so a board can sit on it. amount is how much light remains."""
    out = im.convert('RGB').point(lambda v: int(v * amount))
    return out.filter(ImageFilter.GaussianBlur(blur)) if blur else out


def over(base, plate, alpha=1.0):
    if alpha >= 1:
        base.paste(plate)
        return base
    return Image.blend(base, plate, alpha)


# ---------- type ----------
def board_title(frame, text, y=220, size=BIG, k=1.0, x=MARGIN):
    lay = layer()
    ImageDraw.Draw(lay).text((x, y), text, font=inter(size, 620), fill=TITLE, anchor='ls')
    return put(frame, lay, 10 * (1 - ease(k)), ease(k), dy=int(18 * (1 - ease(k))))


def subtitle(frame, text, y=278, k=1.0, x=MARGIN):
    lay = layer()
    ImageDraw.Draw(lay).text((x, y), text, font=inter(SUB_SZ, 430), fill=SUB, anchor='ls')
    return put(frame, lay, 6 * (1 - ease(k)), ease(k))


def cyan(frame, text, x, y, size=CYAN_SZ, k=1.0, anchor='ls'):
    lay = layer()
    ImageDraw.Draw(lay).text((x, y), text, font=inter(size, 560), fill=CYAN, anchor=anchor)
    if k < 1:                                          # grows 0.96 to 1.0 about its anchor
        s = 0.96 + 0.04 * ease(k)
        lay = lay.transform((W, H), Image.AFFINE, (1 / s, 0, x - x / s, 0, 1 / s, y - y / s), Image.BICUBIC)
        return put(frame, lay, 4 * (1 - ease(k)), ease(k))
    return put(frame, lay)


def amber(frame, text, x, y, size=AMBER_SZ, k=1.0, anchor='ls'):
    lay = layer()
    ImageDraw.Draw(lay).text((x, y), text, font=inter(size, 520), fill=AMBER, anchor=anchor)
    return put(frame, lay, 0, ease(k))


def coral(frame, text, x, y, size=AMBER_SZ, k=1.0, anchor='ls'):
    lay = layer()
    ImageDraw.Draw(lay).text((x, y), text, font=inter(size, 560), fill=CORAL, anchor=anchor)
    return put(frame, lay, 0, ease(k))


def hairline(frame, x0, y, x1, k=1.0, col=(48, 58, 72)):
    if k <= 0:
        return frame
    ImageDraw.Draw(frame).line((x0, y, x0 + (x1 - x0) * ease(k), y), fill=col, width=2)
    return frame


def caption(frame, text, y=CAP_Y, shadow=True, size=46, bright=False):
    """Centered sentence-case caption. Hard-cut phrase swaps; no pill, no highlight.
    On a bright page, bright=True paints a heavier dark halo so white still reads."""
    f = poppins(size)
    if shadow or bright:
        lay = layer()
        ImageDraw.Draw(lay).text((W / 2, y), text, font=f, fill=(4, 6, 10, 230), anchor='ms')
        put(frame, lay, 7 if bright else 3, 0.9 if bright else 0.7)
        if bright:
            d = ImageDraw.Draw(frame)
            for dx, dy in ((0, 2), (2, 0), (-2, 0), (0, -2), (2, 2), (-2, 2)):
                d.text((W / 2 + dx, y + dy), text, font=f, fill=(8, 10, 14), anchor='ms')
    ImageDraw.Draw(frame).text((W / 2, y), text, font=f, fill=CAP, anchor='ms')
    return frame


def opening_title(frame, line, y=168):
    """4-5 word hook title, on its own Title lane. Sits in the top band, never over a face."""
    d = ImageDraw.Draw(frame)
    d.text((W / 2, y), line, font=inter(42, 600), fill=TITLE, anchor='ms')
    return frame


# ---------- filmed night desk ----------
def _lamp(d, x, y):
    d.ellipse((x - 90, y - 18, x + 90, y + 28), fill=(255, 214, 150))
    d.polygon([(x - 18, y + 20), (x + 18, y + 20), (x + 10, y + 210), (x - 10, y + 210)], fill=(48, 42, 38))
    d.rectangle((x - 28, y + 206, x + 28, y + 222), fill=(36, 32, 30))


def desk(screen='term', t=0.0, figurine=True, prompt='lookup cache'):
    """Filmed night-desk laptop. Slow push is applied by the caller with push()."""
    im = Image.new('RGB', (W, H), (8, 10, 16))
    d = ImageDraw.Draw(im)
    # room falloff and warm lamp
    glow = Image.new('RGB', (W, H), (8, 10, 16))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-80, -40, 620, 720), fill=(92, 62, 36))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    im = Image.blend(im, glow, 0.55)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1180, W, H), fill=DESK)
    d.polygon([(0, 1180), (W, 1120), (W, 1280), (0, 1360)], fill=WOOD)
    _lamp(d, 168, 430)
    # laptop
    lid = [(250, 620), (860, 590), (890, 1120), (220, 1160)]
    d.polygon(lid, fill=(28, 30, 34))
    screen_box = [(292, 656), (828, 630), (850, 1078), (268, 1110)]
    d.polygon(screen_box, fill=TERM if screen == 'term' else PAGE)
    if screen == 'term':
        _term_on_lid(im, prompt, t)
    else:
        _page_on_lid(im)
    # keyboard deck
    d.polygon([(210, 1160), (900, 1124), (980, 1320), (140, 1380)], fill=(22, 23, 27))
    for r in range(5):
        y = 1190 + r * 28
        for c in range(12):
            x = 250 + c * 52 - r * 4
            d.rounded_rectangle((x, y, x + 40, y + 18), 3, fill=(34, 36, 42))
    d.rounded_rectangle((430, 1324, 690, 1354), 6, fill=(40, 42, 48))
    if figurine:
        d.ellipse((900, 1048, 980, 1128), fill=(210, 196, 170))
        d.rectangle((922, 1118, 958, 1208), fill=(70, 92, 120))
        d.ellipse((918, 1028, 962, 1072), fill=(232, 214, 188))
    return _grain(im, 18)


def _term_on_lid(im, prompt, t):
    crop = im.crop((268, 630, 850, 1110)).resize((582, 480), Image.BICUBIC)
    d = ImageDraw.Draw(crop)
    d.rectangle((0, 0, 582, 480), fill=TERM)
    lines = [
        (f'$ {prompt}', GREEN),
        ('cache miss  key=user:1842', CYAN),
        ('origin fetch  42 ms', SUB),
        ('store  ttl=30s', AMBER),
        ('ok', GREEN),
    ]
    n = 1 + int(clamp(t / 0.35) * (len(lines) - 1))
    f = mono(28)
    for i, (line, col) in enumerate(lines[:n]):
        d.text((18, 24 + i * 36), line, font=f, fill=col)
    if int(t * 2) % 2 == 0:
        d.rectangle((18, 24 + n * 36, 30, 48 + n * 36), fill=GREEN)
    im.paste(crop.resize((582, 480), Image.BICUBIC), (268, 630))


def _page_on_lid(im):
    crop = Image.new('RGB', (582, 480), PAGE)
    d = ImageDraw.Draw(crop)
    d.rectangle((0, 0, 582, 36), fill=CHROME)
    d.ellipse((12, 12, 24, 24), fill=(232, 96, 88))
    d.ellipse((32, 12, 44, 24), fill=(232, 184, 72))
    d.ellipse((52, 12, 64, 24), fill=(88, 196, 112))
    d.text((80, 8), 'cache.example  /  edge', font=inter(16, 500), fill=(220, 220, 220))
    d.text((24, 56), 'Edge cache', font=inter(28, 620), fill=(20, 20, 22))
    d.text((24, 100), 'Region   sample-west', font=inter(18, 450), fill=(80, 80, 86))
    d.text((24, 132), 'Hit rate  91%', font=inter(18, 450), fill=(80, 80, 86))
    d.rounded_rectangle((24, 180, 280, 230), 8, fill=(232, 244, 244))
    d.text((36, 192), 'key  user:1842', font=inter(18, 560), fill=(20, 90, 88))
    im.paste(crop, (268, 630))


def push(im, t, amount=0.06, dur=3.0):
    """Creeping push-in. Crops toward the centre; amount is the extra scale."""
    s = 1 + amount * clamp(t / dur)
    nw, nh = int(W * s), int(H * s)
    big = im.resize((nw, nh), Image.BICUBIC)
    x, y = (nw - W) // 2, (nh - H) // 2
    return big.crop((x, y, x + W, y + H))


# ---------- terminal and console proof ----------
LOGS = [
    ('12:04:11', '203.0.113.18', 'lookup', 'user:1842', 'miss'),
    ('12:04:11', '203.0.113.18', 'fetch', 'origin', '42ms'),
    ('12:04:12', '198.51.100.44', 'lookup', 'admin', 'deny'),
    ('12:04:12', '198.51.100.44', 'lookup', 'root', 'deny'),
    ('12:04:13', '203.0.113.91', 'lookup', 'user:2201', 'hit'),
    ('12:04:14', '192.0.2.77', 'lookup', 'guest', 'deny'),
    ('12:04:15', '203.0.113.18', 'store', 'user:1842', 'ok'),
    ('12:04:16', '198.51.100.9', 'lookup', 'test', 'deny'),
]


def terminal(highlight=None, callout=None, t=1.0):
    """Full-frame terminal logs. highlight is a log index; callout is an amber label."""
    im = Image.new('RGB', (W, H), TERM)
    d = ImageDraw.Draw(im)
    d.text((MARGIN, 160), 'edge-cache  ·  lookup.log', font=mono(36), fill=SUB)
    hairline(im, MARGIN, 190, W - MARGIN, 1, (40, 44, 52))
    f = mono(32)
    shown = max(1, int(clamp(t / 0.8) * len(LOGS)))
    boxes = []
    for i, (ts, ip, op, key, res) in enumerate(LOGS[:shown]):
        y = 240 + i * 100
        d.text((MARGIN, y), ts, font=f, fill=(120, 128, 140))
        ip_col = CYAN if highlight == i else (168, 176, 188)
        d.text((MARGIN + 168, y), ip, font=f, fill=ip_col)
        d.text((MARGIN + 430, y), op, font=f, fill=SUB)
        key_col = AMBER if res == 'deny' else CYAN_HI
        kx = MARGIN + 560
        d.text((kx, y), key, font=f, fill=key_col)
        d.text((MARGIN + 800, y), res, font=f, fill=CORAL if res == 'deny' else GREEN)
        boxes.append((kx - 8, y - 8, kx + int(f.getlength(key)) + 10, y + 34))
    if highlight is not None and highlight < len(boxes):
        x0, y0, x1, y1 = boxes[highlight]
        overlay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(overlay).rounded_rectangle((x0, y0, x1, y1), 4, fill=HILITE + (150,))
        im = Image.alpha_composite(im.convert('RGBA'), overlay).convert('RGB')
        if callout:
            callout_line(im, (x1, (y0 + y1) / 2), callout)
    return im


def callout_line(frame, src, text, dest=None):
    """Thin white leader from a blue log highlight to an amber label. Keeps the label in frame."""
    x0, y0 = src
    f = inter(AMBER_SZ, 520)
    tw = f.getlength(text)
    if dest is None:
        # Sit the label under the token so it does not cover the next log line.
        x1, y1 = x0, y0 + 52
        if x0 + 10 + tw < W - 36:
            anchor, tx = 'ls', x0 + 10
        else:
            anchor, tx = 'rs', min(W - 36, x0 - 10)
    else:
        x1, y1 = dest
        anchor, tx = 'ls', x1 + 10
    d = ImageDraw.Draw(frame)
    d.line((x0, y0, x1, y1), fill=(230, 232, 236), width=2)
    d.ellipse((x0 - 3, y0 - 3, x0 + 3, y0 + 3), fill=(230, 232, 236))
    d.text((tx, y1), text, font=f, fill=AMBER, anchor=anchor)
    return frame


def console():
    """Bright full-screen console page. Captions move up and keep a dark shadow."""
    im = Image.new('RGB', (W, H), PAGE)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 88), fill=CHROME)
    for i, col in enumerate(((232, 96, 88), (232, 184, 72), (88, 196, 112))):
        d.ellipse((28 + i * 28, 34, 46 + i * 28, 52), fill=col)
    d.rounded_rectangle((140, 26, 940, 62), 8, fill=(58, 57, 62))
    d.text((160, 32), 'https://cache.example/edge/user-1842', font=inter(20, 450), fill=(210, 210, 214))
    d.text((MARGIN, 360), 'Edge cache', font=inter(56, 640), fill=(18, 18, 20))
    d.text((MARGIN, 430), 'One key, one miss, one origin fetch.', font=inter(28, 430), fill=(90, 90, 96))
    rows = [('Key', 'user:1842'), ('Result', 'miss'), ('Origin', '42 ms'), ('TTL', '30 s'),
            ('Region', 'sample-west'), ('Store', 'written')]
    for i, (k, v) in enumerate(rows):
        y = 500 + i * 88
        d.rounded_rectangle((MARGIN, y, W - MARGIN, y + 72), 12, fill=(244, 245, 247))
        d.text((MARGIN + 28, y + 36), k, font=inter(26, 500), fill=(90, 90, 96), anchor='lm')
        d.text((W - MARGIN - 28, y + 36), v, font=inter(26, 600), fill=(18, 90, 88), anchor='rm')
    return im


# ---------- night B-roll (drawn, original) ----------
def aisle(t=0.0):
    im = Image.new('RGB', (W, H), (4, 8, 16))
    d = ImageDraw.Draw(im)
    vanish = (W / 2, 620)
    for side in (-1, 1):
        for i in range(9):
            z = 0.18 + i * 0.09
            x = vanish[0] + side * (80 + 420 * z)
            y0 = vanish[1] + 40 + 780 * z
            h = 80 + 520 * z
            w = 36 + 70 * z
            col = (18 + i * 4, 28 + i * 5, 42 + i * 6)
            d.rectangle((x - w / 2, y0 - h, x + w / 2, y0), fill=col)
            for k in range(6):
                yy = y0 - h + 16 + k * (h / 7)
                lit = (40, 90, 110) if (i + k) % 3 else CYAN
                d.rectangle((x - w / 2 + 6, yy, x + w / 2 - 6, yy + 6), fill=lit)
    d.polygon([(0, H), (W, H), (vanish[0] + 40, vanish[1] + 80), (vanish[0] - 40, vanish[1] + 80)],
              fill=(10, 16, 26))
    glow = Image.new('RGB', (W, H), (0, 0, 0))
    ImageDraw.Draw(glow).ellipse((W / 2 - 80, 560, W / 2 + 80, 760), fill=(40, 90, 120))
    im = Image.blend(im, glow.filter(ImageFilter.GaussianBlur(40)), 0.35)
    return push(_grain(im, 16), t, 0.04, 4.0)


def racks(t=0.0):
    im = Image.new('RGB', (W, H), (6, 10, 18))
    d = ImageDraw.Draw(im)
    for col in range(4):
        x = 40 + col * 260
        d.rectangle((x, 280, x + 230, 1680), fill=(16, 22, 32), outline=(40, 52, 68), width=3)
        for r in range(14):
            y = 310 + r * 92
            d.rectangle((x + 16, y, x + 214, y + 70), fill=(10, 14, 22))
            for led in range(8):
                on = (col + r + led) % 4 != 0
                d.ellipse((x + 28 + led * 22, y + 28, x + 38 + led * 22, y + 38),
                          fill=CYAN if on else (30, 40, 50))
    return push(_grain(im, 16), t, 0.03, 4.0)


def windows(t=0.0):
    im = Image.new('RGB', (W, H), CITY)
    d = ImageDraw.Draw(im)
    rnd = random.Random(11)
    d.rectangle((80, 220, 1000, 1760), fill=(8, 14, 24))
    for r in range(16):
        for c in range(8):
            x, y = 130 + c * 105, 280 + r * 88
            on = rnd.random() > 0.45
            d.rectangle((x, y, x + 62, y + 48), fill=(210, 186, 120) if on else (16, 24, 36))
    return push(_grain(im, 18), t, 0.03, 4.0)


def city(t=0.0):
    im = Image.new('RGB', (W, H), CITY)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 1180), fill=(8, 16, 32))
    d.rectangle((0, 0, W, 280), fill=(6, 12, 24))
    rnd = random.Random(3)
    x = 0
    while x < W:
        w = rnd.randint(70, 160)
        h = rnd.randint(280, 760)
        d.rectangle((x, 1180 - h, x + w - 8, 1180), fill=(12, 20, 34))
        for yy in range(1180 - h + 20, 1160, 28):
            for xx in range(x + 10, x + w - 20, 18):
                if rnd.random() > 0.55:
                    d.rectangle((xx, yy, xx + 8, yy + 12), fill=(220, 196, 120))
        x += w
    d.rectangle((0, 1180, W, H), fill=(6, 10, 18))
    return push(_grain(im, 18), t, 0.04, 4.0)


# ---------- diagram boards ----------
def layers_board(k=1.0, plate=None):
    """Stacked machine layers: hardware, runtime, cache, request."""
    f = Image.blend(board(), dim(plate, 0.55, 3), 0.72) if plate is not None else board()
    board_title(f, 'One physical machine', 240, SMALL, k)
    subtitle(f, 'Four layers, one lookup', 300, k)
    names = [('request', CYAN), ('cache', CYAN_HI), ('runtime', SUB), ('hardware', TITLE)]
    d = ImageDraw.Draw(f)
    for i, (name, col) in enumerate(names):
        kk = clamp((k - i * 0.12) / 0.35)
        if kk <= 0:
            continue
        y = 420 + i * 150
        w = 720 * ease(kk)
        d.rounded_rectangle((MARGIN, y, MARGIN + w, y + 110), 16, fill=BOARD, outline=col, width=3)
        d.text((MARGIN + 36, y + 58), name, font=inter(40, 560), fill=col, anchor='lm')
    return f


def key_board(k=1.0):
    f = board()
    board_title(f, 'Cache keys', 240, SMALL, k)
    subtitle(f, 'A key is four parts, read left to right', 300, k)
    parts = [('user', 'who'), ('1842', 'id'), ('profile', 'view'), ('v3', 'rev')]
    d = ImageDraw.Draw(f)
    for i, (big, small) in enumerate(parts):
        kk = clamp((k - i * 0.1) / 0.3)
        if kk <= 0:
            continue
        x = MARGIN + i * 230
        d.rounded_rectangle((x, 480, x + 200, 700), 18, fill=BOARD, outline=CYAN, width=3)
        d.text((x + 100, 560), big, font=inter(40, 600), fill=CYAN, anchor='mm')
        d.text((x + 100, 630), small, font=inter(26, 450), fill=SUB, anchor='mm')
        if i < 3 and kk > 0.8:
            d.polygon([(x + 208, 580), (x + 224, 590), (x + 208, 600)], fill=SUB)
    cyan(f, '12 million lookups', MARGIN, 860, 64, clamp((k - 0.55) / 0.3))
    amber(f, 'sample data, illustrative', MARGIN, 920, 28, clamp((k - 0.7) / 0.3))
    return f


def flow_board(k=1.0, plate=None):
    f = Image.blend(board(), dim(plate, 0.5, 3), 0.7) if plate is not None else board()
    board_title(f, 'Automated traffic', 240, SMALL, k)
    subtitle(f, 'Most lookups never come from a person', 300, k)
    nodes = [(MARGIN + 40, 560, 'bot', AMBER), (MARGIN + 340, 560, 'edge', CYAN),
             (MARGIN + 640, 560, 'origin', SUB)]
    d = ImageDraw.Draw(f)
    for i, (x, y, name, col) in enumerate(nodes):
        kk = clamp((k - i * 0.15) / 0.3)
        if kk <= 0:
            continue
        d.rounded_rectangle((x, y, x + 200, y + 120), 16, fill=BOARD, outline=col, width=3)
        d.text((x + 100, y + 60), name, font=inter(36, 560), fill=col, anchor='mm')
        if i and kk > 0.7:
            hairline(f, nodes[i - 1][0] + 200, y + 60, x, 1, col)
    amber(f, 'visitors  ·  sample', MARGIN, 760, AMBER_SZ, clamp((k - 0.5) / 0.3))
    cyan(f, 'hit path stays on the edge', MARGIN, 830, 36, clamp((k - 0.65) / 0.3))
    return f


def checks_board(k=1.0, plate=None):
    f = Image.blend(board(), dim(plate, 0.42, 2), 0.68) if plate is not None else board()
    board_title(f, 'Two cache checks', 240, SMALL, k)
    subtitle(f, 'Allow the owner key. Deny the rest.', 300, k)
    d = ImageDraw.Draw(f)
    rows = [('your key', 'user:1842', CYAN, False), ('unknown key', 'admin', CORAL, True)]
    for i, (label, key, col, blocked) in enumerate(rows):
        kk = clamp((k - i * 0.2) / 0.35)
        if kk <= 0:
            continue
        y = 460 + i * 220
        d.rounded_rectangle((MARGIN, y, W - MARGIN, y + 170), 18, fill=BOARD, outline=col, width=3)
        d.text((MARGIN + 36, y + 60), label, font=inter(32, 500), fill=SUB, anchor='lm')
        d.text((MARGIN + 36, y + 118), key, font=inter(44, 600), fill=col, anchor='lm')
        if blocked:
            coral(f, 'Blocked', W - MARGIN - 36, y + 90, 36, kk, anchor='rs')
            x = W - MARGIN - 36 - inter(36, 560).getlength('Blocked') - 28
            d.line((x - 44, y + 55, x, y + 99), fill=CORAL, width=6)
            d.line((x, y + 55, x - 44, y + 99), fill=CORAL, width=6)
        else:
            cyan(f, 'allowed', W - MARGIN - 36, y + 90, 36, kk, anchor='rs')
    return f


def miss_board(k=1.0):
    f = board()
    board_title(f, 'Cache miss', 240, BIG, k)
    subtitle(f, 'The key was not on the edge', 310, k)
    cyan(f, 'user:1842', MARGIN, 480, 56, k)
    hairline(f, MARGIN, 520, MARGIN + 420, k, CYAN)
    amber(f, 'origin fetch  ·  42 ms', MARGIN, 600, 36, clamp((k - 0.25) / 0.3))
    cyan(f, 'stored  ·  ttl 30 s', MARGIN, 680, 36, clamp((k - 0.45) / 0.3))
    return f


def cost_board(k=1.0, plate=None):
    f = Image.blend(board(), dim(plate, 0.5, 4), 0.7) if plate is not None else board()
    board_title(f, 'Hit versus miss', 240, BIG, k)
    subtitle(f, 'The miss pays for the origin', 310, k)
    d = ImageDraw.Draw(f)
    d.rounded_rectangle((MARGIN, 440, 500, 820), 18, fill=BOARD, outline=CYAN, width=3)
    d.rounded_rectangle((580, 440, W - MARGIN, 820), 18, fill=BOARD, outline=AMBER, width=3)
    cyan(f, 'Hit', 140, 520, 36, k)
    cyan(f, '2 ms', 140, 620, 64, k)
    cyan(f, 'stays on edge', 140, 720, 28, k)
    amber(f, 'Miss', 624, 520, 36, k)
    amber(f, '42 ms', 624, 620, 64, k)
    amber(f, 'origin pays', 624, 720, 28, k)
    return f


# ---------- motion ----------
def dissolve(a, b, k):
    return Image.blend(a.convert('RGB'), b.convert('RGB'), ease(k))


def whip(a, b, k, how='left'):
    k = ease(k)
    out = Image.new('RGB', (W, H))
    if how == 'left':
        dx = int(W * k)
        out.paste(a, (-dx, 0))
        out.paste(b, (W - dx, 0))
    else:
        dy = int(H * k)
        out.paste(a, (0, -dy))
        out.paste(b, (0, H - dy))
    if 0.05 < k < 0.95:
        out = out.filter(ImageFilter.GaussianBlur(8 * math.sin(k * math.pi)))
    return out


def portal(src, dest, k, focus=(540, 900)):
    """Deep zoom about a point on src, then cross-fade into dest from the zoomed-in shot."""
    z = 1 + 3.2 * ease(k / 0.55)
    x, y = focus[0] * (1 - 1 / z), focus[1] * (1 - 1 / z)
    near = src.resize((W, H), Image.BICUBIC, box=(x, y, x + W / z, y + H / z))
    return near if k < 0.55 else dissolve(near, dest, (k - 0.55) / 0.45)
