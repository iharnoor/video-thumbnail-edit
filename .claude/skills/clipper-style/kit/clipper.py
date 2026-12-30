"""Clipper vertical reel layout. Feed RGB frames from the camera and demo at the same time."""
from functools import lru_cache
from pathlib import Path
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


def stage(note, icons=()):
    """Build once per shot. Pass up to three approved app icons as Pillow images."""
    if len(icons) > 3:
        raise ValueError('Use at most three app icons.')
    y, x = np.ogrid[:1172, :1080]
    sky = np.full((1172, 1080, 3), [8, 11, 17], dtype=np.float32)
    for cx, cy, color in [(850, 207, [26, 99, 119]), (100, 490, [131, 74, 33]),
                          (650, 601, [40, 58, 90])]:
        sky += np.exp(-((x-cx)**2 + (y-cy)**2) / 185000)[..., None] * color
    p = Image.fromarray(np.clip(sky, 0, 255).astype('uint8'))
    d = ImageDraw.Draw(p)
    d.rounded_rectangle((21, 150, 1059, 759), 43, '#10141c', '#76808c', 3)
    for i, c in enumerate(['#fa786f', '#ffc563', '#55ce94']):
        d.ellipse((56+i*32, 178, 73+i*32, 195), c)
    d.text((529, 184), note, '#f2f6ff', font(fit([note], 36, 683)), anchor='mm')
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
    n = fit(lines, 77, 843)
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
