"""Documentary Red kit (see ../SKILL.md). Learned from a reference reel, Dec 2026.
A spoken quote cut like a short documentary: warm paper for the setup and the resolution, a near-black
room for the weight in the middle, one crimson. The words are the picture: thin lead-ins, one huge
heavy key word, and an object that does what the word says (a card is cut, lights go out, balls pour).
Every function draws on or returns a 1080x1920 PIL frame; t is seconds since the element started,
k is 0-1 progress. A build loops frames and pipes them to ffmpeg. Stills and animatic: kit/sample.py.
Font: Inter at its display optical size (fonts/inter/), so it renders the same on every machine."""
import math
import os
import random
from functools import lru_cache
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
INTER = ROOT + 'fonts/inter/Inter[opsz,wght].ttf'
W, H, FPS = 1080, 1920, 30
PAPER, PAPER_LO = (236, 233, 222), (214, 211, 198)   # #ECE9DE; the filmed reference reads #DADCCB
ROOM, ROOM_RED = (9, 11, 11), (46, 6, 14)            # #090B0B, dark red in the corners only
RED = (186, 15, 46)                                  # #BA0F2E, inside the measured #B40C2E-#C01030
INK, WHITE, SOFT = (18, 18, 17), (250, 249, 245), (110, 108, 100)
LIGHT, BOLD = 250, 740                               # the only two weights
LEAD, HERO, SMALL = 84, 208, 23                      # type sizes: lead-ins, key word, header and footer
MARGIN = 66
WORD_IN, WORD_OUT = 4 / FPS, 3 / FPS                 # words sharpen in 4-6 frames, blur away in 3


# ---------- basics ----------
@lru_cache(maxsize=64)
def sans(size, weight=LIGHT):
    f = ImageFont.truetype(INTER, size)
    f.set_variation_by_axes([32, weight])
    return f


def clamp(x): return max(0.0, min(1.0, x))
def ease(x): return 1 - (1 - clamp(x)) ** 3
def smooth(x): return clamp(x) ** 2 * (3 - 2 * clamp(x))


def text_w(text, f, track=-0.045):
    return f.getlength(text) + track * f.size * max(0, len(text) - 1)


def draw_text(d, x, y, text, f, fill, track=-0.045):
    """Tight-tracked text on a baseline (PIL has no tracking). Returns the x after the last glyph."""
    for i, c in enumerate(text):
        d.text((x, y), c, font=f, fill=fill, anchor='ls')
        nxt = text[i + 1:i + 2]
        x += f.getlength(c + nxt) - f.getlength(nxt) + (track * f.size if nxt else 0)
    return x


def layer(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))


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
    """Composite an RGBA layer with optional blur, opacity and offset. Only its painted box is touched."""
    box = lay.getchannel('A').getbbox()
    if not box or alpha <= 0:
        return frame
    p = int(blur * 3) + 2
    im = Image.new('RGBA', (box[2] - box[0] + 2 * p, box[3] - box[1] + 2 * p), (0, 0, 0, 0))
    im.paste(lay.crop(box), (p, p))
    if blur > 0.3:
        # Blur colour and alpha apart, over a flat fill, so soft edges don't pick up black.
        a = im.getchannel('A')
        flat = Image.composite(im.convert('RGB'), Image.new('RGB', im.size, _tint(lay, box)), a.point(lambda v: 255 if v > 8 else 0))
        im = flat.filter(ImageFilter.GaussianBlur(blur)).convert('RGBA')
        im.putalpha(a.filter(ImageFilter.GaussianBlur(blur)))
    a = im.getchannel('A')
    return _over(frame, im.convert('RGB'), (box[0] - p + int(dx), box[1] - p + int(dy)),
                 a.point(lambda v: int(v * alpha)) if alpha < 1 else a)


def _tint(lay, box):
    c = lay.crop(box).resize((1, 1), Image.BOX).getpixel((0, 0))   # RGBA resize is alpha-weighted
    return c[:3]


def arrive(frame, lay, t, out=None, dur=WORD_IN, blur=20):
    """The one entrance: a word or object sharpens from a blur in 4 frames. No slide, no scale.
    out = seconds at which it blurs away again (3 frames)."""
    if t < 0:
        return frame
    k = clamp((t + 1 / FPS) / dur)
    if out is not None and t >= out:
        k = 1 - clamp((t - out + 1 / FPS) / WORD_OUT)
    return put(frame, lay, blur * (1 - k), k)


def mono(im, gain=1.18, lift=4):
    """Every photo goes through this one black-and-white grade so mixed sources match. Keeps alpha."""
    im = ImageOps.exif_transpose(im)
    a = im.getchannel('A') if im.mode == 'RGBA' else None
    g = im.convert('RGB').convert('L')
    g = g.point(lambda v: int(clamp(((v / 255 - 0.5) * gain + 0.53)) * (251 - lift) + lift)).convert('RGB')
    if a is not None:
        g.putalpha(a)
    return g


def clean_edge(im, px=2):
    """Pull a cutout's alpha in by px so no light fringe shows against the disc or the dark room."""
    im = im.copy()
    im.putalpha(im.getchannel('A').filter(ImageFilter.MinFilter(px * 2 + 1)).filter(ImageFilter.GaussianBlur(1.2)))
    return im


# ---------- grounds ----------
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
    g = _noise(4, 2, 0.8).point(lambda v: 128 + round((v - 128) / div)).convert('RGB')
    return ImageChops.add(im, g, 1, -128)


@lru_cache(maxsize=1)
def _paper():
    im = Image.composite(Image.new('RGB', (W, H), PAPER), Image.new('RGB', (W, H), PAPER_LO), _falloff(640, 1060, 260))
    return _grain(im, 11)


def paper():
    """Light ground: warm cream stock, fine grain, edges a touch darker. Setup and resolution only."""
    return _paper().copy()


@lru_cache(maxsize=1)
def _room():
    im = Image.composite(Image.new('RGB', (W, H), ROOM), Image.new('RGB', (W, H), ROOM_RED), _falloff(700, 1130, 300))
    return _grain(im, 24)                            # just enough grain to stop the falloff banding


def room():
    """Dark ground: near-black with a little dark red in the corners. The heavy middle."""
    return _room().copy()


@lru_cache(maxsize=1)
def _red():
    lo = tuple(int(c * 0.8) for c in RED)
    return Image.composite(Image.new('RGB', (W, H), RED), Image.new('RGB', (W, H), lo), _falloff(680, 1100, 300))


def red_field():
    """The accent takes the whole frame. Once a reel, on the turn."""
    return _red().copy()


def chrome(frame, name, topic, page, source, k=1.0, dark=False):
    """Header (name, topic, page number over a hairline) and footer (the source). k draws the rule.
    Dark and red grounds keep only the footer. The page number goes up once per paper act."""
    d = ImageDraw.Draw(frame)
    f = sans(SMALL, 520)
    d.text((W / 2, 1868), source, font=sans(20, 450), fill=(150, 146, 140) if dark else SOFT, anchor='mm')
    if not dark:
        d.text((MARGIN, 190), name, font=f, fill=INK, anchor='ls')
        d.text((W / 2, 190), topic, font=f, fill=INK, anchor='ms')
        d.text((W - MARGIN, 190), str(page), font=f, fill=INK, anchor='rs')
        if k > 0:
            d.line((MARGIN, 210, MARGIN + (W - 2 * MARGIN) * ease(k), 210), fill=INK, width=2)
    return frame


# ---------- type: the captions are the design ----------
def run(frame, parts, y, t=99.0, x=MARGIN, size=LEAD, center=False, out=None):
    """One line of caption. parts = [(text, 'light'|'bold', colour, start)]; each word sharpens in at
    its own start (seconds, the ASR word onset) and holds. Lines never reflow: spacing is final from
    the first word. A tuple may carry a fifth item, its own size."""
    sp = size * 0.23
    fonts = [sans(p[4] if len(p) > 4 else size, BOLD if p[1] == 'bold' else LIGHT) for p in parts]
    if center:
        x = W / 2 - (sum(text_w(p[0], f) for p, f in zip(parts, fonts)) + sp * (len(parts) - 1)) / 2
    for p, f in zip(parts, fonts):
        if t >= p[3]:
            lay = layer()
            draw_text(ImageDraw.Draw(lay), x, y, p[0], f, p[2])
            arrive(frame, lay, t - p[3], None if out is None else out - p[3], blur=14)
        x += text_w(p[0], f) + sp
    return frame


def hero(frame, words, y, t=99.0, size=HERO, max_w=W - 2 * MARGIN, x=None, out=None):
    """The key word, as wide as the frame allows (shrinks to fit max_w). words = [(text, colour, start)]."""
    def width(s):
        return sum(text_w(w[0], sans(s, BOLD), -0.055) for w in words) + 0.2 * s * (len(words) - 1)
    while size > 10 and width(size) > max_w:
        size -= 2
    f = sans(size, BOLD)
    cx = W / 2 - width(size) / 2 if x is None else x
    for word, col, start in words:
        if t >= start:
            lay = layer()
            draw_text(ImageDraw.Draw(lay), cx, y, word, f, col, -0.055)
            arrive(frame, lay, t - start, None if out is None else out - start, blur=22)
        cx += text_w(word, f, -0.055) + 0.2 * size
    return frame


def ghost(frame, word, y, t=99.0, alpha=0.16, col=None, size=520):
    """The key word again, huge, blurred and cropped by the frame, behind everything. One per act."""
    lay = layer()
    f = sans(size, BOLD)
    col = col or (WHITE if frame.getpixel((W // 2, 20))[1] < 120 else INK)
    draw_text(ImageDraw.Draw(lay), W / 2 - text_w(word, f, -0.055) / 2 - 24 * clamp(t / 2), y, word, f, col, -0.055)
    return put(frame, lay, 16, alpha * clamp(t / 0.3))


def strike(frame, x0, x1, y, k, col=RED, width=11):
    """A hand-pulled strike through a word, left to right, slightly rising. Draws in about 6 frames."""
    if k <= 0:
        return frame
    n, pts = 24, []
    for i in range(int(n * ease(k)) + 1):
        u = i / n
        pts.append((x0 + (x1 - x0) * u, y - 10 * u + 3 * math.sin(u * 7)))
    if len(pts) > 1:
        top = int(y - 40)
        m = Image.new('L', (W * 3, 240), 0)
        ImageDraw.Draw(m).line([(p[0] * 3, (p[1] - top) * 3) for p in pts], fill=255, width=width * 3, joint='curve')
        m = m.resize((W, 80), Image.LANCZOS)
        _over(frame, Image.new('RGB', m.size, col), (0, top), m)
    return frame


# ---------- objects ----------
def disc(frame, cx, cy, r, col=RED, soft=0.0):
    """The perfect crimson circle: behind a person on paper, growing or shrinking as a wipe."""
    r = max(1, r)
    box = (max(0, int(cx - r - 3 * soft - 2)), max(0, int(cy - r - 3 * soft - 2)),
           min(W, int(cx + r + 3 * soft + 2)), min(H, int(cy + r + 3 * soft + 2)))
    if box[2] <= box[0] or box[3] <= box[1]:
        return frame
    m = Image.new('L', ((box[2] - box[0]) * 2, (box[3] - box[1]) * 2), 0)
    ImageDraw.Draw(m).ellipse([2 * v for v in (cx - r - box[0], cy - r - box[1], cx + r - box[0], cy + r - box[1])], 255)
    m = m.resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS)
    if soft:
        m = m.filter(ImageFilter.GaussianBlur(soft))
    return _over(frame, Image.new('RGB', m.size, col), box[:2], m)


def push(t, amount=0.03, dur=2.5):
    """The slow Ken Burns scale on a still or a cutout. Linear, never more than 3% a shot."""
    return 1 + amount * clamp(t / dur)


def cutout(frame, person, dy=0, scale=1.0, light=1.0, dx=0):
    """A black-and-white cutout (already through mono(), RGBA, sized to fill 1080x1920) standing on the
    bottom edge, in front of the type. Draw the footer after it. light < 1 turns the room down on him; keep scale >= 1 so no crop edge shows."""
    size = (round(W * scale), round(H * scale))
    im = person if person.size == size else person.resize(size, Image.BICUBIC)
    x, y = round((W - im.width) / 2 + dx), round(H - im.height + dy)
    a = im.getchannel('A')
    rgb = im.convert('RGB')
    if light < 1:
        rgb = rgb.point(lambda v: int(v * light))
    return _over(frame, rgb, (x, y), a)


def photo_card(lay, photo, box, off=(76, -66), focus=(0.5, 0.5)):
    """A black-and-white photo on paper with a hard red block offset up and right behind it.
    Draws on an RGBA layer so the whole thing (and a name across it) can be cut in half."""
    x0, y0, x1, y1 = box
    sh = Image.new('L', (W, H), 0)
    ImageDraw.Draw(sh).rectangle((x0 + 4, y0 + 20, x1 + 4, y1 + 26), 95)
    sh = sh.filter(ImageFilter.GaussianBlur(24))
    s = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    s.putalpha(sh)
    lay.alpha_composite(s)
    ImageDraw.Draw(lay).rectangle((x0 + (x1 - x0) * 0.35 + off[0], y0 + off[1], x1 + off[0], y1 - (y1 - y0) * 0.24), RED + (255,))
    lay.paste(ImageOps.fit(photo.convert('RGB'), (x1 - x0, y1 - y0), Image.LANCZOS, centering=focus), (x0, y0))
    return lay


def sliced(frame, lay, y, k, shift=46, gap=6):
    """'Cut': the layer is sliced straight across at y, through the name; the lower half slides right.
    A pale blade line runs edge to edge while it happens and stays as the gap."""
    k = ease(k)
    put(frame, _crop(lay, 0, y))
    put(frame, _crop(lay, y, H), dx=shift * k, dy=gap * k)
    if k > 0:
        d = ImageDraw.Draw(frame)
        d.line((0, y + gap * k / 2, W * min(1, k * 1.6), y + gap * k / 2), fill=(250, 247, 238), width=max(2, int(gap * k)))
        d.line((0, y + gap * k + 1, W * min(1, k * 1.6), y + gap * k + 1), fill=(70, 68, 62), width=2)
    return frame


def _crop(lay, y0, y1):
    out = layer()
    out.paste(lay.crop((0, y0, W, y1)), (0, y0))
    return out


def portrait(frame, person, cx, cy, r, focus=(0.55, 0.42), zoom=1.0, k=1.0):
    """The face in a circle with a thin white ring, on the dark ground. The red disc shrinks onto it.
    focus is the face centre and 1.0 zoom frames about 1000 px of a 1080x1920 cutout."""
    s = r * 2 / (1000 / zoom)
    bg = Image.new('RGB', (r * 2, r * 2), (112, 112, 110))
    im = person.resize((round(person.width * s), round(person.height * s)), Image.LANCZOS)
    bg.paste(im.convert('RGB'), (round(r - focus[0] * im.width), round(r - focus[1] * im.height)),
             im.getchannel('A') if 'A' in im.getbands() else None)
    m = Image.new('L', (r * 4, r * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, r * 4 - 1, r * 4 - 1), 255)
    m = m.resize((r * 2, r * 2), Image.LANCZOS).point(lambda v: int(v * clamp(k)))
    _over(frame, bg, (cx - r, cy - r), m)
    q = r + 18
    ring = Image.new('L', (q * 4 + 8, q * 4 + 8), 0)
    ImageDraw.Draw(ring).ellipse((4, 4, q * 4 + 3, q * 4 + 3), outline=int(255 * clamp(k)), width=7)
    ring = ring.resize((q * 2 + 4, q * 2 + 4), Image.LANCZOS)
    return _over(frame, Image.new('RGB', ring.size, WHITE), (cx - q - 2, cy - q - 2), ring)


def lights(frame, levels, y=330, spread=0.36):
    """'Lost', 'nobody', 'alone': a row of lamps with a cone each. levels = one 0-1 value per lamp;
    drop them to 0 one after another on the words."""
    n = len(levels)
    glow = Image.new('L', (W // 3, H // 3), 0)
    for i, lv in enumerate(levels):
        if lv <= 0:
            continue
        x, one = W * (i + 0.5) / n, Image.new('L', glow.size, 0)
        reach = 900
        ImageDraw.Draw(one).polygon([(v[0] / 3, v[1] / 3) for v in
                                     ((x - 16, y), (x + 16, y), (x + reach * spread, y + reach), (x - reach * spread, y + reach))], int(92 * lv))
        fade = Image.linear_gradient('L').resize((W // 3, reach // 3)).point(lambda v: 255 - v)
        full = Image.new('L', glow.size, 0)
        full.paste(fade, (0, y // 3))
        glow = ImageChops.add(glow, ImageChops.multiply(one, full))
    glow = glow.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BICUBIC)
    _over(frame, Image.new('RGB', (W, H), (232, 232, 226)), (0, 0), glow)
    d = ImageDraw.Draw(frame)
    for i, lv in enumerate(levels):
        x = W * (i + 0.5) / n
        d.line((x, 0, x, y - 34), fill=(52, 52, 52), width=4)
        d.polygon([(x - 18, y - 34), (x + 18, y - 34), (x + 38, y), (x - 38, y)], fill=(44, 44, 44))
        c = int(58 + 192 * lv)
        d.ellipse((x - 34, y - 9, x + 34, y + 9), fill=(c, c, int(c * 0.97)))
    return frame


@lru_cache(maxsize=64)
def crumple(r, seed=7, turn=0.0):
    """A crumpled ball of paper: a jittered sphere of flat-shaded facets, turned by `turn` radians."""
    rnd, pts = random.Random(seed), {}
    rows, cols = (24, 38) if r > 200 else (12, 18)
    for i in range(rows + 1):
        for j in range(cols):
            a = math.pi * clamp((i + (rnd.uniform(-.32, .32) if 0 < i < rows else 0)) / rows)
            b = 2 * math.pi * (j + rnd.uniform(-.35, .35)) / cols
            q = rnd.uniform(0.86, 1.0) if 0 < i < rows else 0.93
            x, y, z = q * math.sin(a) * math.cos(b), q * math.cos(a), q * math.sin(a) * math.sin(b)
            x, z = x * math.cos(turn) - z * math.sin(turn), x * math.sin(turn) + z * math.cos(turn)
            pts[i, j] = (x, y * .95 + z * .3, z * .95 - y * .3)
    tris = []
    for i in range(rows):
        for j in range(cols):
            a, b, c, e = pts[i, j], pts[i, (j + 1) % cols], pts[i + 1, (j + 1) % cols], pts[i + 1, j]
            tris += [(a, b, c), (a, c, e)] if rnd.random() < .5 else [(a, b, e), (b, c, e)]
    im = Image.new('RGBA', (r * 4 + 8, r * 4 + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for tri in sorted(tris, key=lambda q: sum(p[2] for p in q)):
        u, v = [[tri[n][m] - tri[0][m] for m in range(3)] for n in (1, 2)]
        nx, ny, nz = u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]
        ln = math.sqrt(nx * nx + ny * ny + nz * nz) or 1
        if nx * tri[0][0] + ny * tri[0][1] + nz * tri[0][2] < 0:
            nx, ny, nz = -nx, -ny, -nz
        if nz < -0.12 * ln:
            continue
        g = int(clamp(0.2 + 0.82 * max(0, (-0.45 * nx - 0.62 * ny + 0.64 * nz) / ln)) * 244)
        d.polygon([(r * 2 + 4 + p[0] * r * 2, r * 2 + 4 + p[1] * r * 2) for p in tri], fill=(g, g, int(g * .97), 255))
    im = im.resize((r * 2 + 4, r * 2 + 4), Image.LANCZOS)
    a = im.getchannel('A')
    im = im.filter(ImageFilter.GaussianBlur(r / 160))   # creases, not cut glass
    im.putalpha(a)
    return im


def stamp(frame, sprite, cx, cy, blur=0, light=1.0):
    """Centre an RGBA sprite on the frame."""
    if blur:
        im = Image.new('RGBA', (sprite.width + 6 * int(blur), sprite.height + 6 * int(blur)), (0, 0, 0, 0))
        im.paste(sprite, (3 * int(blur), 3 * int(blur)))
        sprite = im.filter(ImageFilter.GaussianBlur(blur))
    rgb = sprite.convert('RGB')
    if light < 1:
        rgb = rgb.point(lambda v: int(v * light))
    return _over(frame, rgb, (round(cx - sprite.width / 2), round(cy - sprite.height / 2)), sprite.getchannel('A'))


def pour(frame, t, front, n=46, seed=11, speed=1050, clear=None):
    """'Hundreds', 'thousands': the object pours past the type. Call once with front=False before the
    word and once with front=True after it, so some pass behind and some in front.
    clear=(y0, y1) is the reading band: front objects then fall down the two side edges, clear of the words."""
    rnd = random.Random(seed)
    for i in range(n):
        near, x, y0 = rnd.random() < .3, rnd.uniform(-20, W + 20), rnd.uniform(-H * .2, H * 1.15)
        r, spin, v = (rnd.choice((74, 88)) if near else rnd.choice((38, 50, 62))), rnd.randrange(6), rnd.uniform(.8, 1.25)
        if near != front:
            continue
        y = (y0 + t * speed * v * (1.25 if near else 1)) % (H + 400) - 200
        if front and clear:                            # one lane for the whole fall, so nothing jumps sideways
            out = r * (.35 + .35 * clamp(min(x, W - x) / (W / 2)))
            x = -out if x < W / 2 else W + out
        stamp(frame, crumple(r, 3 + spin, spin * 1.1), x, y, light=1.0 if near else .62)
    return frame


# ---------- transitions ----------
def _smear(im, px, axis):
    if px < 3:
        return im
    small = (max(1, W // px), H) if axis == 'x' else (W, max(1, H // px))
    return im.resize(small, Image.BOX).resize((W, H), Image.BICUBIC)


def whip(a, b, k, way='left'):
    """The board slides: b pushes a out with directional motion blur. 11-15 frames, eased both ends.
    way is the direction the picture travels."""
    p, speed = smooth(k), 6 * clamp(k) * (1 - clamp(k)) / 1.5
    axis, sign = ('x', -1 if way == 'left' else 1) if way in ('left', 'right') else ('y', -1 if way == 'up' else 1)
    size = W if axis == 'x' else H
    o = round(size * p)
    f = Image.new('RGB', (W, H))
    f.paste(a, (sign * o, 0) if axis == 'x' else (0, sign * o))
    f.paste(b, (sign * (o - size), 0) if axis == 'x' else (0, sign * (o - size)))
    return _smear(f, round(90 * speed), axis)


def disc_wipe(a, b, k, cx=540, cy=960, soft=10):
    """b opens through a growing circle. With b = red_field() it is the red burst that turns the reel;
    run k from 1 to 0 to shrink the disc onto a portrait."""
    m = Image.new('L', (W // 2, H // 2), 0)
    r = clamp(k) * math.hypot(max(cx, W - cx), max(cy, H - cy)) * 1.04
    ImageDraw.Draw(m).ellipse([v / 2 for v in (cx - r, cy - r, cx + r, cy + r)], 255 if r > 0 else 0)
    return Image.composite(b, a, m.filter(ImageFilter.GaussianBlur(soft / 2)).resize((W, H), Image.BICUBIC))


def dissolve(a, b, k): return Image.blend(a, b, clamp(k))
