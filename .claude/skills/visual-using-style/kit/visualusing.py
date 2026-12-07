"""Visual Using kit (see ../SKILL.md). Learned from a reference reel, Dec 2026.
A visual-first explainer: the face opens with a serif hook card, then about 70% of the reel is
full-screen motion boards (a soft frosted light board or a dark ink board) where 2-4 word labels
sit over tiles, logo grids, maps, stats and checklists that build on the words. The face comes
back as a 50/50 split (visual on top) or full frame for opinion lines. No running captions:
the words live inside the visuals. Every function draws on a 1080x1920 PIL frame; t is seconds
since the element started, so a build loops frames and pipes them to ffmpeg.
Fonts: Instrument Serif (repo), SF Pro (macOS; Poppins elsewhere)."""
import math
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
SERIF = ROOT + 'fonts/instrumentserif/InstrumentSerif-Regular.ttf'
SANS = next(p for p in ('/System/Library/Fonts/SFNS.ttf', ROOT + 'fonts/poppins/Poppins-Regular.ttf',
                        '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf') if os.path.exists(p))
W, H, FPS = 1080, 1920, 30
# Harnoor's surfaces (not the reference's): warm mist instead of cool grey, his sky blue as the one accent.
MIST, MIST_BLOB = (243, 239, 232), (214, 222, 230)        # #F3EFE8 board, soft blue-grey blob
NIGHT, NIGHT_GLOW = (17, 19, 26), (34, 46, 70)            # #11131A dark board
INK, SOFT_INK, WHITE = (34, 30, 28), (120, 116, 110), (255, 255, 255)   # #221E1C
SKY, SKY_DEEP, SKY_INK = (124, 198, 255), (36, 132, 214), (34, 30, 28)  # #7CC6FF fill, #2484D6 text
AMBER = (255, 200, 80)                                    # "careful" beats only
SPLIT_Y = 960                                             # 50/50 seam
LABEL_Y = 760                                             # label line on a full board


def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    if weight:
        try:
            axes = f.get_variation_axes()
            f.set_variation_by_axes([weight if 'eight' in str(a['name']) else a['default'] for a in axes])
        except Exception:
            pass
    return f


def sans(s, w=400): return font(SANS, s, w)
def serif(s): return font(SERIF, s)


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def cover(im, w, h, focus=(0.5, 0.5), zoom=1.0):
    im = im.convert('RGB')
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(round(focus[0] * im.width - w / 2), 0), im.width - w)
    y = min(max(round(focus[1] * im.height - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))


def shadow(frame, box, r=36, blur=30, dy=14, alpha=60):
    sh = Image.new('L', frame.size, 0)
    x0, y0, x1, y1 = box
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + dy, x1, y1 + dy), r, fill=alpha)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    frame.paste(Image.new('RGB', frame.size, (0, 0, 0)), (0, 0), sh)


def rounded(frame, im, box, r=36):
    x0, y0, x1, y1 = box
    m = Image.new('L', (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), r, fill=255)
    frame.paste(im.resize((x1 - x0, y1 - y0)), (x0, y0), m)


# ---------- backgrounds ----------
def mist():
    """Light board: warm mist with two big soft blobs. Only a slow 2% drift moves it."""
    f = Image.new('RGB', (W, H), MIST)
    d = ImageDraw.Draw(f)
    d.ellipse((520, 1150, 1260, 1890), fill=MIST_BLOB)
    d.ellipse((-260, 1500, 420, 2160), fill=(228, 224, 216))
    return f.filter(ImageFilter.GaussianBlur(120))


def night():
    """Dark board for warnings, systems and the verdict."""
    f = Image.new('RGB', (W, H), NIGHT)
    ImageDraw.Draw(f).ellipse((140, 560, 940, 1360), fill=NIGHT_GLOW)
    return f.filter(ImageFilter.GaussianBlur(170))


def photo_board(photo, focus=(0.5, 0.5), dim=0.55, blur=0):
    """A real photo full frame, darkened so white labels and cards read on it."""
    f = cover(photo, W, H, focus)
    if blur:
        f = f.filter(ImageFilter.GaussianBlur(blur))
    return Image.blend(f, Image.new('RGB', (W, H), (10, 10, 14)), dim)


def face(cam, focus=(0.5, 0.42)):
    return cover(cam, W, H, focus)


def split(top, cam, focus=(0.5, 0.42), scale=0.925):
    """50/50: the visual on top (its middle 960 px if a full board), the face below the seam.
    Don't crop in on the face: the head (hair to chin) is about 70% of the lower half with collar
    and shoulders in frame. The camera is fitted at `scale` and the side strips are blurred fill."""
    f = Image.new('RGB', (W, H))
    if top.height == H:
        top = top.crop((0, 300, W, 300 + SPLIT_Y))
    f.paste(top, (0, 0))
    lh = H - SPLIT_Y
    f.paste(cover(cam, W, lh, focus).filter(ImageFilter.GaussianBlur(40)), (0, SPLIT_Y))
    src_h = int(cam.height * 0.58)                       # hair to collar on a 9:16 selfie take
    y0 = min(max(int(focus[1] * cam.height - src_h / 2), 0), cam.height - src_h)
    band = cam.convert('RGB').crop((0, y0, cam.width, y0 + src_h))
    h = int(lh * scale / 0.925)
    w = int(band.width * h / band.height)
    band = band.resize((w, h), Image.LANCZOS)
    f.paste(band, ((W - w) // 2, SPLIT_Y + lh - h))
    return f


# ---------- type ----------
def hook(frame, lines, cy=330, size=84):
    """Opening title: warm white card, ink Instrument Serif in Title Case, above the head,
    with a short sky underline. 4-5 words, on from frame 0, off at the first cut."""
    fnt = serif(size)
    d = ImageDraw.Draw(frame)
    lh = int(size * 1.02)
    bw = int(max(d.textlength(l, font=fnt) for l in lines)) + 84
    bh = lh * len(lines) + 54
    box = (W // 2 - bw // 2, cy - bh // 2, W // 2 + bw // 2, cy + bh // 2)
    shadow(frame, box, r=28, blur=22, dy=10, alpha=70)
    d.rounded_rectangle(box, 28, fill=(252, 249, 243))
    for i, l in enumerate(lines):
        d.text((W // 2, box[1] + 27 + lh * i + lh // 2), l, font=fnt, fill=INK, anchor='mm')
    d.rounded_rectangle((W // 2 - 70, box[3] - 18, W // 2 + 70, box[3] - 10), 4, fill=SKY)
    return frame


def label(frame, parts, cy=LABEL_Y, size=72, dark=False):
    """A 2-4 word lowercase line; parts = [(text, accent?)]. One accent word in sky."""
    fnt = sans(size, 380)
    d = ImageDraw.Draw(frame)
    sp = d.textlength(' ', font=fnt)
    total = sum(d.textlength(t, font=fnt) for t, _ in parts) + sp * (len(parts) - 1)
    x = W / 2 - total / 2
    base = (236, 236, 240) if dark else INK
    for t, acc in parts:
        d.text((x, cy), t, font=fnt, fill=(SKY if dark else SKY_DEEP) if acc else base, anchor='lm')
        x += d.textlength(t, font=fnt) + sp
    return frame


def chip(frame, text, cx, cy, size=34, dark=False, fill=None, ink=None, dot=SKY):
    """Small context pill (the topic), sits above the label or on a bar."""
    fnt = sans(size, 500)
    d = ImageDraw.Draw(frame)
    w, h = int(d.textlength(text, font=fnt)) + 96, size + 34
    box = (cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2)
    fill = fill or ((38, 42, 52) if dark else WHITE)
    ink = ink or ((230, 230, 236) if dark else INK)
    if not dark:
        shadow(frame, box, r=h // 2, blur=12, dy=4, alpha=30)
    d.rounded_rectangle(box, h // 2, fill=fill)
    d.ellipse((box[0] + 26, cy - 9, box[0] + 44, cy + 9), fill=dot)
    d.text((box[0] + 60, cy), text, font=fnt, fill=ink, anchor='lm')
    return frame


# ---------- cards ----------
def photo_tile(frame, photo, box, text, focus=(0.5, 0.45), r=44):
    """Glassy rounded photo tile, white hairline, white label bottom-left over a soft gradient."""
    x0, y0, x1, y1 = box
    shadow(frame, box, r=r)
    im = cover(photo, x1 - x0, y1 - y0, focus)
    g = Image.new('L', (1, 256))
    for i in range(256):
        g.putpixel((0, i), int(max(0, i - 120) * 1.4))
    im.paste(Image.new('RGB', im.size, (12, 12, 16)), (0, 0), g.resize(im.size))
    rounded(frame, im, box, r)
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle(box, r, outline=WHITE, width=3)
    d.text((x0 + 40, y1 - 52), text, font=sans(48, 450), fill=WHITE, anchor='lm')
    return frame


def app_tile(frame, cx, cy, letter, fill=WHITE, ink=INK, size=150):
    """App or logo tile. In a real build it holds the real logo; samples use a letter mark."""
    r = size // 2
    box = (cx - r, cy - r, cx + r, cy + r)
    shadow(frame, box, r=36, blur=14, dy=6, alpha=40)
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle(box, int(size * 0.25), fill=fill)
    d.text((cx, cy), letter, font=sans(int(size * 0.42), 700), fill=ink, anchor='mm')
    return frame


def tile_grid(frame, tiles, cy=900, size=150, gap=36, cols=3):
    """tiles = [(letter, fill, ink)], left to right, top to bottom; land them 0.1 s apart."""
    rows = (len(tiles) + cols - 1) // cols
    for i, (letter, fill, ink) in enumerate(tiles):
        c, rr = i % cols, i // cols
        cx = W // 2 + (c - (cols - 1) / 2) * (size + gap)
        y = cy + (rr - (rows - 1) / 2) * (size + gap)
        app_tile(frame, int(cx), int(y), letter, fill, ink, size)
    return frame


def hub(frame, center, spokes, cx=540, cy=560, rad=300, lit=()):
    """Hub diagram on the dark board: a centre tile, icon tiles round it; lit spokes in sky."""
    d = ImageDraw.Draw(frame)
    pts = []
    for i, name in enumerate(spokes):
        a = -math.pi / 2 + 2 * math.pi * i / len(spokes)
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a), name, i in lit))
    for x, y, _, on in pts:
        d.line((cx, cy, x, y), fill=SKY if on else (60, 66, 80), width=4 if on else 2)
    for x, y, name, on in pts:
        d.rounded_rectangle((x - 44, y - 44, x + 44, y + 44), 22, fill=SKY if on else (36, 40, 50))
        d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=SKY_INK if on else (150, 156, 170))
        d.text((x, y + 74), name, font=sans(28, 450), fill=(170, 176, 190), anchor='mm')
    app_tile(frame, cx, cy, center, (252, 246, 236), INK, 170)
    return frame


def stat_bars(frame, bars, base=780, x0=250, bw=230, gap=60, unit=110):
    """Rank bars: [(big text, chip text, height steps, accent?)]. The accent bar is sky."""
    d = ImageDraw.Draw(frame)
    for i, (big, tag, steps, acc) in enumerate(bars):
        x = x0 + i * (bw + gap)
        top = base - steps * unit
        d.rectangle((x, top, x + bw, base), fill=SKY if acc else (110, 112, 118))
        d.text((x + bw / 2, top + 80), big, font=sans(110, 500), fill=SKY_INK if acc else WHITE, anchor='mm')
        chip(frame, tag, int(x + bw / 2), top - 50, size=28)
    d.line((x0 - 40, base + 2, x0 + len(bars) * (bw + gap) - gap + 40, base + 2), fill=(235, 235, 235), width=4)
    return frame


def checklist(frame, title, items, done, box=(150, 360, 930, 980), kicker=''):
    """White document card, serif title, checkboxes that tick one per item as it is said."""
    shadow(frame, box, r=36)
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle(box, 36, fill=(252, 250, 246))
    x0, y0 = box[0] + 60, box[1] + 60
    if kicker:
        d.text((x0, y0), kicker, font=sans(26, 450), fill=SOFT_INK, anchor='lm')
    d.text((x0, y0 + 70), title, font=serif(92), fill=INK, anchor='lm')
    for i, it in enumerate(items):
        y = y0 + 180 + i * 84
        on = i < done
        d.rounded_rectangle((x0, y - 22, x0 + 44, y + 22), 10, fill=SKY if on else None,
                            outline=SKY_DEEP if on else (200, 196, 190), width=3)
        if on:
            d.line((x0 + 10, y, x0 + 19, y + 10, x0 + 35, y - 11), fill=SKY_INK, width=5)
        d.text((x0 + 76, y), it, font=sans(40, 420), fill=INK if on else SOFT_INK, anchor='lm')
    return frame


def verdict(frame, good, warn, cy=420, fill_to=0.45):
    """Closing pair on the dark board: a sky 'yes' bar, a plus, an amber 'but' bar filling."""
    d = ImageDraw.Draw(frame)
    b1 = (190, cy - 60, 890, cy + 60)
    d.rounded_rectangle(b1, 26, fill=SKY)
    d.ellipse((b1[0] + 34, cy - 24, b1[0] + 82, cy + 24), fill=WHITE)
    d.line((b1[0] + 46, cy, b1[0] + 56, cy + 10, b1[0] + 72, cy - 10), fill=SKY_DEEP, width=5)
    d.text((b1[0] + 110, cy), good, font=sans(52, 500), fill=SKY_INK, anchor='lm')
    d.text((540, cy + 120), '+', font=sans(56, 300), fill=(200, 200, 210), anchor='mm')
    b2 = (190, cy + 180, 890, cy + 330)
    d.rounded_rectangle(b2, 26, fill=(40, 36, 30), outline=(110, 96, 60), width=2)
    d.text((b2[0] + 50, cy + 230), warn, font=sans(38, 450), fill=(236, 226, 200), anchor='lm')
    d.rounded_rectangle((b2[0] + 50, cy + 288, b2[2] - 50, cy + 298), 5, fill=(70, 64, 52))
    d.rounded_rectangle((b2[0] + 50, cy + 288, b2[0] + 50 + int((b2[2] - b2[0] - 100) * fill_to), cy + 298),
                        5, fill=AMBER)
    return frame


# ---------- motion ----------
def land(frame, layer, t, dur=0.3, delay=0.0):
    """The one entrance: blur 14->0 px, scale 0.92->1, opacity 0->1, ease-out cubic, 9 frames.
    layer is an RGBA 1080x1920 image of the element alone. Stagger tiles 0.1 s apart."""
    k = ease((t - delay) / dur)
    if k <= 0:
        return frame
    s = 0.92 + 0.08 * k
    lw, lh = int(W * s), int(H * s)
    lay = layer.resize((lw, lh), Image.LANCZOS)
    if k < 1:
        lay = lay.filter(ImageFilter.GaussianBlur(14 * (1 - k)))
    a = lay.getchannel('A').point(lambda v: int(v * k))
    frame.paste(lay, ((W - lw) // 2, (H - lh) // 2), a)
    return frame
