"""Clipper vertical reel layout. Feed RGB frames from the camera and demo at the same time."""
from functools import lru_cache
from pathlib import Path
from random import Random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[4]
FRAME = (1080, 1920)
# Offsets in pixels from the top left, also useful for editable timelines.
ORIGINS = dict(stage=(0, 0), demo=(40, 219), title=(0, 848),
               caption=(0, 1060), camera=(0, 1172))


@lru_cache(96)
def font(size):
    f = ImageFont.truetype(str(ROOT / 'fonts/inter/Inter[opsz,wght].ttf'), size)
    f.set_variation_by_axes([30, 805])
    return f


def fit(lines, size, width):
    while size >= 36:
        if all(font(size).getlength(s) <= width for s in lines):
            return size
        size -= 1
    raise ValueError('Split the phrase into shorter beats.')


def choose_themes(reels, seed):
    """Shuffle balanced pairs once per batch. Persist assignments across revisions."""
    rng = Random(seed)
    themes = {}
    for i, name in enumerate(reels):
        if name in themes:
            raise ValueError('Use a unique name for each reel.')
        if i % 2 == 0:
            pair = rng.sample(['xp', 'vista'], 2)
        themes[name] = pair[i % 2]
    return themes


def desktop(theme):
    y, x = np.ogrid[:1172, :1080]
    if theme == 'xp':
        sky = np.array([14, 78, 186]) + (y / 790)[..., None] * [105, 133, 68]
        crest = 808 - 70*np.sin(x/254)
        hill = np.array([158, 205, 44]) + ((y-crest)/340)[..., None] * [-135, -117, 5]
        rgb = np.where((y < crest)[..., None], sky, hill)
        ridge = 880 + 86*np.cos(x/273)
        rgb = np.where((y > ridge)[..., None], [39, 123, 38], rgb)
    elif theme == 'vista':
        rgb = np.zeros((1172, 1080, 3)) + [5, 29, 60]
        for center, radius, tint in [(130, 315, [9, 106, 118]), (635, 193, [50, 64, 144]),
                                     (850, 63, [54, 145, 91]), (903, 13, [132, 146, 105])]:
            distance = y - center + 175*np.sin(x/354 + center/336)
            rgb += np.exp(-(distance/radius)**2)[..., None] * tint
    else:
        raise ValueError('Choose xp or vista.')
    rgb *= np.clip((1180-y)/215, .24, 1)[..., None]
    return Image.fromarray(np.clip(rgb, 0, 255).astype('uint8'))


def stage(note, icons=(), theme='xp'):
    """Pass one fixed theme for the entire reel and up to three approved icons."""
    if len(icons) > 3:
        raise ValueError('Use at most three app icons.')
    p = desktop(theme)
    d = ImageDraw.Draw(p)
    xp = theme == 'xp'
    edge = '#0045c6' if xp else '#173d55'
    d.rounded_rectangle((21, 150, 1059, 759), 18, edge, '#ccedff', 2)
    colors = (['#8ccfff', '#1675fc', '#0758ea', '#0045c6'] if xp else
              ['#b5e9ff', '#6cbed4', '#295b78', '#173d55'])
    for i, c in enumerate(colors):
        d.rounded_rectangle((25, 153 + (0, 6, 29, 54)[i], 1055, 218), 12, c)
    d.polygon([(55, 170), (55, 201), (81, 185)], '#d2fa7f')
    d.text((101, 184), note, '#ffffff', font(fit([note], 36, 683)), anchor='lm')
    for i in range(3):
        x = 866 + i * 58
        d.rounded_rectangle((x, 163, x+52, 207), 7, '#d84a20' if i == 2 else edge, 'white', 2)
        if i == 0:
            d.line((x+13, 195, x+36, 195), 'white', 4)
        elif i == 1:
            d.rectangle((x+14, 175, x+38, 196), outline='white', width=3)
        else:
            for dy in [-10, 10]:
                d.line((x+15, 185+dy, x+37, 185-dy), 'white', 4)
    for i, icon in enumerate(icons):
        cx = 518 + round((i-(len(icons)-1)/2) * 126)
        d.rounded_rectangle((cx-52, 742, cx+52, 846), 25, '#f8f8f8')
        z = ImageOps.contain(icon.convert('RGBA'), (96, 96), Image.Resampling.LANCZOS)
        p.paste(z, (cx-z.width//2, 794-z.height//2), z)
    return p


def title(phrase):
    lines = phrase.split('|')
    if len(lines) > 2:
        raise ValueError('Use at most two title lines.')
    p = Image.new('RGBA', (1080, 208))
    n = fit(lines, 77 if len(lines) == 1 else 68, 843)  # two lines must clear the badge
    w = round(max(font(n).getlength(s) for s in lines)/2) + 36
    h = (len(lines)*n + 43)//2
    d = ImageDraw.Draw(p)
    d.rounded_rectangle((518-w, 103-h, 518+w, 103+h), 32, '#fffefa')
    for i, s in enumerate(lines):
        d.text((518, 98 + int((i-(len(lines)-1)/2)*n)), s, '#101216', font(n), anchor='mm')
    return p


def caption(phrase):
    p = Image.new('RGBA', (1080, 104))
    n = fit([phrase], 66, 900)
    ImageDraw.Draw(p).text((514, 48), phrase, 'white', font(n), anchor='mm',
                           stroke_width=3, stroke_fill='#08090f')
    return p


def compose(stage, demo, title, caption, camera):
    """Composite without scaling. Crop the original inputs deliberately before calling."""
    p = Image.new('RGB', FRAME)
    layers = dict(stage=stage, demo=demo, title=title, caption=caption, camera=camera)
    sizes = dict(stage=(1080, 1172), demo=(1000, 520), title=(1080, 208),
                 caption=(1080, 104), camera=(1080, 748))
    for key, layer in layers.items():
        if layer.size != sizes[key]:
            raise ValueError(f'{key} requires {sizes[key]}, got {layer.size}')
        p.paste(layer, ORIGINS[key], layer if layer.mode == 'RGBA' else None)
    return p
