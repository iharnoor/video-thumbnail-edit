"""Grid Card Explainer kit (see ../SKILL.md). Learned from a reference reel, Dec 2026.
A locked-off presenter answers a question in numbered reasons: ivory graph-paper diagram
cards above the head, white phrase captions on the chest, and short full-screen dark navy
3D diagrams. Every function draws on or returns a 1080x1920 PIL frame; t is seconds since
the element started, k is 0-1 progress. A build loops frames and pipes them to ffmpeg.
Stills and animatic: kit/sample.py. Fonts in the repo: Inter, Poppins, Instrument Serif,
Playfair Display, Archivo Black, Bodoni Moda, JetBrains Mono."""
import math
import os
import random
from functools import lru_cache
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')) + '/'
INTER = ROOT + 'fonts/inter/Inter[opsz,wght].ttf'
POPPINS = ROOT + 'fonts/poppins/'
SERIF = ROOT + 'fonts/instrumentserif/InstrumentSerif-Regular.ttf'
SERIF_I = ROOT + 'fonts/instrumentserif/InstrumentSerif-Italic.ttf'
PLAYFAIR = ROOT + 'fonts/playfairdisplay/PlayfairDisplay[wght].ttf'
ARCHIVO = ROOT + 'fonts/archivoblack/ArchivoBlack-Regular.ttf'
BODONI = ROOT + 'fonts/bodonimoda/BodoniModa[opsz,wght].ttf'
MONO = ROOT + 'fonts/jetbrainsmono/JetBrainsMono[wght].ttf'
W, H, FPS = 1080, 1920, 30
PAPER, PAPER_HI = (245, 246, 241), (247, 248, 242)     # #F5F6F1 / #F7F8F2
INK, INK_SOFT = (20, 32, 43), (39, 52, 66)             # #14202B / #273442
GREEN, PALE = (18, 123, 87), (215, 251, 238)           # #127B57 / #D7FBEE
DASH = (138, 144, 150)                                # #8A9096
DARK, GLOW, GLOW_HI = (8, 13, 19), (14, 33, 50), (18, 48, 73)
BLUE, BLUE_HI = (65, 182, 248), (67, 183, 252)         # #41B6F8 / #43B7FC
CUBE, CUBE_DK = (80, 169, 212), (10, 75, 132)
TEAL, TEAL_HI = (71, 169, 165), (115, 194, 189)
CORAL = (250, 91, 72)                                 # #FA5B48
MUTED, MUTED_HI = (117, 125, 135), (160, 166, 174)
EDITOR, GLOW_BLUE = (30, 30, 30), (47, 150, 214)       # #1E1E1E / #2F96D6
CAP = (250, 251, 251)                                 # #FAFBFB
NAVY = (8, 21, 27)                                    # #08151B
GRID = 15
CARD = (100, 186, 980, 522)                            # 880x336
CAP_Y = 1068
COLLAGE = [(65, 140, 220), (20, 20, 20), (120, 72, 40), (18, 123, 87),
           (112, 64, 176), (196, 148, 36), (196, 48, 48)]
PASTELS = [(120, 190, 240), (240, 160, 190), (240, 220, 120), (240, 190, 150),
           (150, 220, 190), (190, 170, 230)]


def clamp(x): return max(0.0, min(1.0, x))
def ease(x): return 1 - (1 - clamp(x)) ** 3
def smooth(x): return clamp(x) ** 2 * (3 - 2 * clamp(x))


@lru_cache(maxsize=64)
def inter(size, weight=700):
    f = ImageFont.truetype(INTER, size)
    f.set_variation_by_axes([32, weight])
    return f


@lru_cache(maxsize=16)
def poppins(size, name='SemiBold'):
    return ImageFont.truetype(POPPINS + f'Poppins-{name}.ttf', size)


@lru_cache(maxsize=16)
def mono(size, weight=500):
    f = ImageFont.truetype(MONO, size)
    f.set_variation_by_axes([weight])
    return f


@lru_cache(maxsize=8)
def serif(size, italic=False):
    return ImageFont.truetype(SERIF_I if italic else SERIF, size)


@lru_cache(maxsize=8)
def playfair(size, weight=700):
    f = ImageFont.truetype(PLAYFAIR, size)
    f.set_variation_by_axes([weight])
    return f


@lru_cache(maxsize=4)
def archivo(size):
    return ImageFont.truetype(ARCHIVO, size)


@lru_cache(maxsize=4)
def bodoni(size, weight=700):
    f = ImageFont.truetype(BODONI, size)
    try:
        f.set_variation_by_axes([18, weight])
    except Exception:
        pass
    return f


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
        im = im.convert('RGBa').filter(ImageFilter.GaussianBlur(blur)).convert('RGBA')
    a = im.getchannel('A')
    return _over(frame, im.convert('RGB'), (box[0] - p + int(dx), box[1] - p + int(dy)),
                 a.point(lambda v: int(v * alpha)) if alpha < 1 else a)


def dissolve(a, b, k):
    """Linear cross-dissolve, about 7 frames. No wipe, whip or flash."""
    return Image.blend(a.convert('RGB'), b.convert('RGB'), clamp(k))


@lru_cache(maxsize=1)
def _glow():
    m = Image.new('L', (W // 4, H // 4), 0)
    ImageDraw.Draw(m).ellipse((W / 8 - 220, H / 8 - 280, W / 8 + 220, H / 8 + 280), 255)
    return m.filter(ImageFilter.GaussianBlur(70)).resize((W, H), Image.BICUBIC)


def dark_board():
    """Full-screen navy diagram ground with a soft centre glow."""
    return Image.composite(Image.new('RGB', (W, H), GLOW_HI), Image.new('RGB', (W, H), DARK), _glow())


def bottom_gradient(frame):
    """Navy-black grade on the presenter only. Noticeable from y ~1200, near #08151B by y 1500."""
    overlay = Image.new('RGB', (W, H), NAVY)
    mask = Image.new('L', (W, H), 0)
    px = mask.load()
    for y in range(H):
        if y < 1200:
            a = 0
        elif y < 1500:
            a = int(210 * ((y - 1200) / 300) ** 1.15)
        else:
            a = min(245, 220 + int(25 * (y - 1500) / 420))
        for x in range(W):
            px[x, y] = a
    out = frame.convert('RGB')
    out.paste(overlay, mask=mask)
    return out


def presenter(t=0.0):
    """Drawn stand-in for the locked-off talking head. Samples only; a build uses real footage."""
    im = Image.new('RGB', (W, H), (142, 196, 214))
    d = ImageDraw.Draw(im)
    for y in range(0, 980):
        k = y / 980
        d.line((0, y, W, y), fill=(int(150 + 40 * k), int(198 + 20 * k), int(214 - 10 * k)))
    d.rectangle((0, 980, W, H), fill=(92, 148, 78))
    d.ellipse((40, 900, 420, 1180), fill=(78, 132, 70))
    d.ellipse((680, 920, 1100, 1240), fill=(70, 124, 66))
    d.polygon([(180, 980), (260, 820), (340, 980)], fill=(86, 70, 52))
    d.rectangle((200, 900, 320, 980), fill=(120, 92, 64))
    # seated figure, head around y 590-960, eyes near y 760. Title stays above the hair.
    d.ellipse((400, 600, 680, 940), fill=(214, 176, 142))          # head
    d.pieslice((408, 588, 672, 800), 200, 340, fill=(42, 36, 34))  # hair
    d.ellipse((458, 748, 508, 796), fill=(40, 36, 34))
    d.ellipse((572, 748, 622, 796), fill=(40, 36, 34))
    d.ellipse((471, 760, 495, 784), fill=(250, 250, 248))
    d.ellipse((585, 760, 609, 784), fill=(250, 250, 248))
    d.arc((500, 838, 580, 896), 20, 160, fill=(120, 80, 70), width=4)
    d.rounded_rectangle((300, 910, 780, 1680), 80, fill=(28, 36, 44))  # jacket
    d.polygon([(300, 990), (180, 1280), (260, 1320), (360, 1050)], fill=(28, 36, 44))
    d.polygon([(780, 990), (920, 1240), (840, 1300), (720, 1050)], fill=(28, 36, 44))
    d.ellipse((168, 1260, 268, 1360), fill=(214, 176, 142))
    d.ellipse((832, 1220, 932, 1320), fill=(214, 176, 142))
    return bottom_gradient(im)


def caption(frame, text, y=CAP_Y, size=74):
    """Centred white phrase on the chest. Hard-cut swaps; no pill, karaoke or bounce."""
    f = poppins(size)
    lay = layer()
    ImageDraw.Draw(lay).text((W / 2, y), text, font=f, fill=(8, 12, 16, 180), anchor='mm')
    put(frame, lay, 3, 0.55)
    ImageDraw.Draw(frame).text((W / 2, y), text, font=f, fill=CAP, anchor='mm')
    return frame


def _shadow(frame, box, r=18, blur=16, dy=8, alpha=70):
    x0, y0, x1, y1 = box
    pad = blur * 3
    sh = Image.new('RGBA', (x1 - x0 + 2 * pad, y1 - y0 + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((pad, pad, pad + x1 - x0, pad + y1 - y0), r, (8, 12, 16, alpha))
    blurred = sh.filter(ImageFilter.GaussianBlur(blur))
    if frame.mode == 'RGBA':
        tile = frame.crop((x0 - pad, y0 - pad + dy, x0 - pad + blurred.width, y0 - pad + dy + blurred.height))
        tile.alpha_composite(blurred)
        frame.paste(tile, (x0 - pad, y0 - pad + dy))
    else:
        frame.paste(blurred, (x0 - pad, y0 - pad + dy), blurred)
    return frame


def _sticker(frame, x, y):
    """Small cache-chip sticker for the sample hook. A build uses an original or licensed object."""
    lay = layer()
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((x, y, x + 135, y + 155), 10, fill=(232, 214, 170, 255), outline=(40, 36, 30, 255), width=3)
    d.rectangle((x + 28, y + 28, x + 107, y + 100), fill=(46, 90, 70, 255))
    for i in range(4):
        d.rectangle((x + 18, y + 36 + i * 16, x + 28, y + 46 + i * 16), fill=(40, 36, 30, 255))
        d.rectangle((x + 107, y + 36 + i * 16, x + 117, y + 46 + i * 16), fill=(40, 36, 30, 255))
    d.rectangle((x + 40, y + 112, x + 96, y + 132), fill=(40, 36, 30, 255))
    return put(frame, lay, 0.4)


def hook_title(frame, line1, line2, collage, k=1.0):
    """Two-line hook. Last word is collage letters. Static from frame 0. 4-5 words in a build."""
    if k <= 0:
        return frame
    d = ImageDraw.Draw(frame)
    f1 = inter(102, 860)
    d.text((W / 2, 348), line1, font=f1, fill=(0, 0, 0), anchor='mm')
    f2 = inter(102, 860)
    rest = line2
    collage_w = 0
    faces = [playfair(82, 800), archivo(78), bodoni(82, 800), inter(80, 860), playfair(76, 700), archivo(74)]
    letters = []
    for i, ch in enumerate(collage):
        face = faces[i % len(faces)]
        letters.append((ch, face, COLLAGE[i % len(COLLAGE)], -8 + (i * 5) % 17))
        collage_w += face.getlength(ch) + 10
    prefix_w = f2.getlength(rest + ' ') if rest else 0
    total = prefix_w + collage_w + 150
    x = (W - total) / 2 + 70
    _sticker(frame, int(x - 150), 392)
    if rest:
        d.text((x, 454), rest, font=f2, fill=(0, 0, 0), anchor='lm')
        x += prefix_w
    for ch, face, col, rot in letters:
        tw, th = int(face.getlength(ch) + 16), 92
        tile = Image.new('RGBA', (tw + 16, th + 16), (0, 0, 0, 0))
        td = ImageDraw.Draw(tile)
        td.rounded_rectangle((4, 8, tw + 4, th), 4, fill=(*col, 255))
        td.text((10, 18), ch, font=face, fill=(250, 250, 248, 255) if sum(col) < 280 else (20, 20, 20, 255))
        tile = tile.rotate(rot, resample=Image.BICUBIC, expand=True)
        frame.paste(tile, (int(x), 392), tile)
        x += tw - 4
    return frame


def editor_card(frame, lines, typed=1.0, convert=0.0, glow=0.0, binary=None):
    """Dark editor over the lap. convert 0-1 turns lines into the contrasting representation."""
    box = (150, 1140, 930, 1492)
    _shadow(frame, box, 18, 18, 10, 90)
    lay = layer()
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle(box, 18, fill=(*EDITOR, 255))
    if glow > 0:
        glow_lay = layer()
        ImageDraw.Draw(glow_lay).rounded_rectangle((box[0] - 6, box[1] - 6, box[2] + 6, box[3] + 6), 22,
                                                   outline=(*GLOW_BLUE, int(220 * glow)), width=8)
        put(frame, glow_lay, 6, glow)
    d.ellipse((172, 1158, 190, 1176), fill=(255, 95, 86, 255))
    d.ellipse((198, 1158, 216, 1176), fill=(255, 189, 46, 255))
    d.ellipse((224, 1158, 242, 1176), fill=(39, 201, 63, 255))
    d.text((270, 1167), 'lookup.c', font=mono(20), fill=(180, 180, 180, 255), anchor='lm')
    shown = binary if convert > 0 and binary else lines
    n = max(1, int(len(shown) * clamp(typed) + 0.001))
    mix_from = int(len(shown) * clamp(convert))
    body = mono(26)
    for i, line in enumerate(shown[:n]):
        y = 1204 + i * 36
        d.text((176, y), str(i + 1), font=mono(20), fill=(110, 110, 110, 255), anchor='lm')
        use = binary[i] if binary and i < mix_from else line
        col = (180, 230, 255, 255) if binary and i < mix_from else (220, 220, 220, 255)
        d.text((214, y), use, font=body, fill=col, anchor='lm')
    d.rectangle((150, 1456, 930, 1492), fill=(24, 24, 24, 255))
    d.text((170, 1474), 'C', font=mono(18), fill=(160, 160, 160, 255), anchor='lm')
    d.text((900, 1474), 'UTF-8', font=mono(18), fill=(160, 160, 160, 255), anchor='rm')
    return put(frame, lay)


def comment_card(frame, text, k=1.0):
    """Dark viewer-comment card. Hide the username; use a real comment or a labelled illustration."""
    if k <= 0:
        return frame
    box = (160, 1170, 920, 1465)
    _shadow(frame, box, 18, 16, 8, 80)
    lay = layer()
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle(box, 18, fill=(*EDITOR, int(255 * k)))
    d.ellipse((184, 1194, 236, 1246), fill=(90, 94, 98, int(255 * k)))
    d.text((252, 1210), 'viewer', font=inter(22, 560), fill=(160, 164, 168, int(255 * k)), anchor='lm')
    d.text((252, 1236), 'illustrative question', font=inter(18, 450), fill=(120, 124, 128, int(255 * k)), anchor='lm')
    y = 1270
    words, line = text.split(), ''
    f = inter(28, 500)
    for w in words:
        trial = (line + ' ' + w).strip()
        if f.getlength(trial) > 680:
            d.text((184, y), line, font=f, fill=(236, 236, 232, int(255 * k)), anchor='lm')
            y += 38
            line = w
        else:
            line = trial
    if line:
        d.text((184, y), line, font=f, fill=(236, 236, 232, int(255 * k)), anchor='lm')
    d.text((184, 1428), '2h    Reply', font=inter(20, 450), fill=(130, 134, 138, int(255 * k)), anchor='lm')
    return put(frame, lay, 0, k)


def grid_card(frame, eyebrow, title, emph=None, timer='T+00.00'):
    """Ivory graph-paper chapter card. Same shell every chapter. Timer keeps running after a dark diagram."""
    x0, y0, x1, y1 = CARD
    _shadow(frame, CARD, 16, 14, 8, 60)
    lay = layer()
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle(CARD, 16, fill=(*PAPER, 255), outline=(*INK, 255), width=2)
    for x in range(x0 + 8, x1 - 8, GRID):
        d.line((x, y0 + 8, x, y1 - 8), fill=(228, 230, 222, 255), width=1)
    for y in range(y0 + 8, y1 - 8, GRID):
        d.line((x0 + 8, y, x1 - 8, y), fill=(228, 230, 222, 255), width=1)
    for cx, cy, dx, dy in ((x0 + 14, y0 + 14, 1, 1), (x1 - 14, y0 + 14, -1, 1),
                           (x0 + 14, y1 - 14, 1, -1), (x1 - 14, y1 - 14, -1, -1)):
        d.line((cx, cy, cx + 16 * dx, cy), fill=(*INK, 255), width=2)
        d.line((cx, cy, cx, cy + 16 * dy), fill=(*INK, 255), width=2)
    d.text((135, 224), eyebrow, font=mono(20, 600), fill=(*INK_SOFT, 255), anchor='ls')
    d.text((955, 224), timer, font=mono(20, 500), fill=(*INK_SOFT, 255), anchor='rs')
    d.line((124, 236, 956, 236), fill=(*INK, 255), width=1)
    if emph and emph in title:
        pre, post = title.split(emph, 1)
        d.text((135, 278), pre, font=serif(48), fill=(*INK, 255), anchor='ls')
        x = 135 + serif(48).getlength(pre)
        d.text((x, 278), emph, font=serif(48, True), fill=(*GREEN, 255), anchor='ls')
        d.text((x + serif(48, True).getlength(emph), 278), post, font=serif(48), fill=(*INK, 255), anchor='ls')
    else:
        d.text((135, 278), title, font=serif(48), fill=(*INK, 255), anchor='ls')
    put(frame, lay)
    return frame


def flow(frame, k=1.0):
    """Hit-path nodes inside the top card. Main node solid green; weak path dashed."""
    nodes = [(170, 360, 150, 90, 'lookup', False), (400, 360, 170, 90, 'cache', True),
             (650, 360, 180, 90, 'origin', False)]
    d = ImageDraw.Draw(frame)
    for i, (x, y, w, h, name, main) in enumerate(nodes):
        kk = clamp((k - i * 0.18) / 0.35)
        if kk <= 0:
            continue
        if main:
            d.rounded_rectangle((x, y, x + w, y + h), 12, fill=GREEN)
            d.text((x + w / 2, y + h / 2), name, font=inter(32, 600), fill=(255, 255, 255), anchor='mm')
        elif i == 2:
            d.rounded_rectangle((x, y, x + w, y + h), 12, outline=DASH, width=3)
            d.text((x + w / 2, y + h / 2), name, font=inter(32, 560), fill=DASH, anchor='mm')
        else:
            d.rounded_rectangle((x, y, x + w, y + h), 12, fill=(255, 255, 255), outline=GREEN, width=3)
            d.text((x + w / 2, y + h / 2), name, font=inter(32, 560), fill=INK, anchor='mm')
        if i and kk > 0.7:
            x1, x2 = nodes[i - 1][0] + nodes[i - 1][2], x
            col = GREEN if i == 1 else DASH
            d.line((x1 + 6, y + h / 2, x2 - 6, y + h / 2), fill=col, width=3)
            d.ellipse((x1 + 28, y + h / 2 - 5, x1 + 38, y + h / 2 + 5), fill=col)
    return frame


def code_card(frame, lines, highlight=None, tag=None, k=1.0):
    """Nested off-white code window inside the top card."""
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle((150, 318, 930, 500), 10, fill=(252, 252, 248), outline=INK_SOFT, width=2)
    for i, col in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        d.ellipse((166 + i * 18, 330, 178 + i * 18, 342), fill=col)
    d.text((230, 336), 'lookup.c', font=mono(18), fill=INK_SOFT, anchor='lm')
    n = max(1, int(len(lines) * clamp(k) + 0.001))
    for i, line in enumerate(lines[:n]):
        y = 368 + i * 32
        if highlight and highlight in line:
            pre, post = line.split(highlight, 1)
            x = 170
            d.text((x, y), pre, font=mono(26), fill=INK, anchor='lm')
            x += mono(26).getlength(pre)
            w = mono(26).getlength(highlight)
            d.rectangle((x - 2, y - 16, x + w + 2, y + 14), fill=PALE)
            d.text((x, y), highlight, font=mono(26, 700), fill=GREEN, anchor='lm')
            d.text((x + w, y), post, font=mono(26), fill=INK, anchor='lm')
        else:
            d.text((170, y), line, font=mono(26), fill=INK, anchor='lm')
    if tag and k > 0.8:
        tw = mono(18, 600).getlength(tag) + 20
        d.rounded_rectangle((900 - tw, 328, 910, 356), 8, fill=GREEN)
        d.text((905 - tw / 2, 342), tag, font=mono(18, 600), fill=(255, 255, 255), anchor='mm')
    return frame


def dark_header(frame, eyebrow, headline, emph=None):
    d = ImageDraw.Draw(frame)
    d.text((150, 210), eyebrow, font=mono(28, 500), fill=MUTED_HI, anchor='ls')
    if emph and emph in headline:
        pre, post = headline.split(emph, 1)
        d.text((150, 278), pre, font=inter(78, 780), fill=CAP, anchor='ls')
        x = 150 + inter(78, 780).getlength(pre)
        d.text((x, 278), emph, font=inter(78, 780), fill=BLUE, anchor='ls')
        d.text((x + inter(78, 780).getlength(emph), 278), post, font=inter(78, 780), fill=CAP, anchor='ls')
    else:
        d.text((150, 278), headline, font=inter(78, 780), fill=CAP, anchor='ls')
    return frame


def stream(frame, t=0.0, k=1.0):
    """Pastel dashes flying toward a wireframe sphere. Volume, training or collection."""
    dark_header(frame, '01  ·  TRAINING DATA', 'Filled from live traffic', 'live')
    rnd = random.Random(4)
    d = ImageDraw.Draw(frame)
    cx, cy = 540, 760
    for i in range(220):
        ang = rnd.random() * math.tau
        dist = 80 + rnd.random() * 620
        z = 0.35 + rnd.random() * 0.9
        x = cx + math.cos(ang) * dist * z
        y = cy + math.sin(ang) * dist * 0.42 * z + math.sin(t * 2 + i) * 6
        length = 18 + 40 * z
        col = PASTELS[i % len(PASTELS)]
        d.rounded_rectangle((x, y, x + length, y + 8 + 4 * z), 4, fill=col)
    # wireframe sphere
    for r, a in ((150, 90), (110, 70), (70, 50)):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(*BLUE, a), width=2)
    d.ellipse((cx - 150, cy - 50, cx + 150, cy + 50), outline=BLUE_HI, width=2)
    d.arc((cx - 50, cy - 150, cx + 50, cy + 150), 0, 360, fill=BLUE, width=2)
    d.text((W / 2, 1280), 'cache', font=mono(36, 600), fill=BLUE, anchor='mm')
    d.text((W / 2, 1330), 'lookups collected from real requests', font=mono(28), fill=MUTED_HI, anchor='mm')
    return frame


def _cube(d, x, y, s, top, left, right):
    """Isometric cube. (x, y) is the top-front corner of the top face."""
    dx, dy, h = s, int(s * 0.5), int(s * 0.95)
    d.polygon([(x, y), (x + dx, y - dy), (x + 2 * dx, y), (x + dx, y + dy)], fill=top)
    d.polygon([(x, y), (x + dx, y + dy), (x + dx, y + dy + h), (x, y + h)], fill=left)
    d.polygon([(x + dx, y + dy), (x + 2 * dx, y), (x + 2 * dx, y + h), (x + dx, y + dy + h)], fill=right)


def compare(frame, t=0.0, k=1.0):
    """Small teal pile beside a larger blue tower, coral drawback badges."""
    dark_header(frame, '02  ·  SIZE', 'A miss is much larger', 'larger')
    d = ImageDraw.Draw(frame)
    d.polygon([(80, 1180), (540, 1040), (1000, 1180), (540, 1320)], outline=(40, 60, 80), width=2)
    for i in range(3):
        _cube(d, 200, 980 - i * 52, 34, TEAL_HI, TEAL, (40, 120, 118))
    n = 4 + int(6 * clamp(k))
    for i in range(n):
        fall = max(0.0, 1 - (t * 2 - i * 0.08))
        _cube(d, 640, 980 - i * 58 - int(70 * fall), 40, (105, 185, 220), CUBE, CUBE_DK)
    d.rounded_rectangle((180, 1360, 430, 1424), 10, outline=CORAL, width=3)
    d.text((305, 1392), 'slow path', font=inter(28, 600), fill=CORAL, anchor='mm')
    d.line((210, 1436, 400, 1436), fill=CORAL, width=4)
    d.rounded_rectangle((650, 1360, 920, 1424), 10, outline=CORAL, width=3)
    d.text((785, 1392), 'origin wait', font=inter(28, 600), fill=CORAL, anchor='mm')
    d.line((680, 1436, 890, 1436), fill=CORAL, width=4)
    return frame


def transform(frame, t=0.0, k=1.0):
    """Laptop feeds a rotating blue shape in a wireframe cube; ordered data comes out."""
    dark_header(frame, '03  ·  THE MODEL', 'The model ranks the keys', 'ranks')
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle((80, 700, 280, 860), 12, outline=MUTED_HI, width=3)
    d.rectangle((100, 720, 260, 820), fill=(20, 30, 40))
    d.rectangle((150, 860, 210, 880), fill=MUTED)
    cx, cy, s = 540, 760, 150
    rot = t * 0.6
    pts = []
    for i in range(8):
        a = rot + i * math.tau / 8
        pts.append((cx + math.cos(a) * s * 0.7, cy + math.sin(a) * s * 0.45))
    d.polygon(pts, fill=CUBE, outline=BLUE_HI)
    # wireframe cube
    corners = [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
               (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]
    proj = []
    for x, y, z in corners:
        xr = x * math.cos(rot) - z * math.sin(rot)
        zr = x * math.sin(rot) + z * math.cos(rot)
        proj.append((cx + xr * 130, cy + y * 110 + zr * 40))
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
    for a, b in edges:
        d.line((*proj[a], *proj[b]), fill=BLUE, width=2)
    d.rounded_rectangle((800, 700, 1000, 860), 12, outline=TEAL_HI, width=3)
    for i in range(4):
        d.rectangle((830, 724 + i * 30, 970, 744 + i * 30), fill=TEAL if i < int(4 * k) else (30, 50, 50))
    d.line((280, 780, 390, 780), fill=BLUE, width=3)
    d.line((690, 780, 800, 780), fill=TEAL, width=3)
    d.text((W / 2, 1280), 'ranker', font=mono(36, 600), fill=BLUE, anchor='mm')
    d.text((W / 2, 1330), 'raw keys in, ordered hits out', font=mono(28), fill=MUTED_HI, anchor='mm')
    return frame


def loop(frame, t=0.0, k=1.0):
    """Central polyhedron, teal cubes as steps, ring closes at the end."""
    dark_header(frame, 'NEXT  ·  THE LOOP', 'AI runs the whole loop', 'whole')
    d = ImageDraw.Draw(frame)
    cx, cy = 540, 760
    d.ellipse((cx - 260, cy - 160, cx + 260, cy + 160), outline=TEAL, width=3)
    # cage
    d.rectangle((cx - 90, cy - 90, cx + 90, cy + 90), outline=BLUE, width=2)
    d.polygon([(cx, cy - 70), (cx + 70, cy), (cx, cy + 70), (cx - 70, cy)], fill=CUBE, outline=BLUE_HI)
    steps = 4
    shown = max(1, int(steps * clamp(k) + 0.001))
    labels = ('fetch', 'rank', 'store', 'serve')
    for i in range(shown):
        a = -math.pi / 2 + i * math.tau / steps
        x, y = cx + math.cos(a) * 240, cy + math.sin(a) * 145
        _cube(d, x - 28, y - 10, 26, TEAL_HI, TEAL, (40, 120, 118))
        d.line((cx, cy, x, y), fill=TEAL, width=2)
        d.text((x, y + 58), labels[i], font=mono(24), fill=TEAL_HI, anchor='mm')
    if k > 0.85:
        a = t * 1.4
        x, y = cx + math.cos(a) * 260, cy + math.sin(a) * 160
        d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(255, 255, 255))
    d.text((W / 2, 1280), 'loop', font=mono(36, 600), fill=BLUE, anchor='mm')
    d.text((W / 2, 1330), 'each step feeds the next lookup', font=mono(28), fill=MUTED_HI, anchor='mm')
    return frame


def final_prompt(frame, command, arg, typed=1.0, blink=True, cta='comment a miss you hit'):
    """Closing card: typed monospace conclusion. CTA large enough to read, or leave it to speech."""
    grid_card(frame, 'CLOSE', '', timer='T+01.15')
    d = ImageDraw.Draw(frame)
    text = f'$ {command} "{arg}"'
    n = max(0, int(len(text) * clamp(typed)))
    shown = text[:n]
    f = mono(42, 600)
    x = 150
    # colour: green prompt, dark command, green argument
    i = 0
    while i < len(shown):
        if i < 2:
            col = GREEN
        elif '"' in shown[:i + 1] and shown[i] != '"':
            col = GREEN
        else:
            col = INK
        d.text((x, 400), shown[i], font=f, fill=col, anchor='lm')
        x += f.getlength(shown[i])
        i += 1
    if blink and typed >= 1:
        d.rectangle((x + 4, 378, x + 22, 422), fill=INK)
    d.text((150, 470), cta, font=mono(28), fill=MUTED, anchor='lm')
    return frame
