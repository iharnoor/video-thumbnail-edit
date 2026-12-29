"""Stable, progressively revealed freehand paths. Coordinates use 1920 × 1080."""
import math
import random
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageFont

SIZE = (1920, 1080)
WHITE = '#f4f3ed'
ACCENT = '#6bf4c4'
FONTS = Path(__file__).resolve().parents[4] / 'fonts'


@lru_cache(None)
def font(size, hand=False):
    file = 'caveat/Caveat[wght].ttf' if hand else 'inter/Inter[opsz,wght].ttf'
    face = ImageFont.truetype(str(FONTS / file), size)
    face.set_variation_by_axes([570] if hand else [24, 500])
    return face


def reveal(frame, cue, length=9):
    return min(1., max(0., (frame - cue) / length))


def rough(points, seed, wobble):
    """Keep corners and endpoints fixed, with subtle deviations between them."""
    rng = random.Random(seed)
    yield points[0]
    for (x, y), (xx, yy) in zip(points, points[1:]):
        n = max(1, round(math.hypot(xx - x, yy - y) / 16))
        for i in range(1, n):
            yield (x + (xx - x) * i / n + rng.uniform(-wobble, wobble),
                   y + (yy - y) * i / n + rng.uniform(-wobble, wobble))
        yield xx, yy


def stroke(draw, points, progress=1, color=WHITE, width=4, seed=1, wobble=1.7):
    """Reveal by path length, independent of the density of points."""
    if progress <= 0:
        return
    path = list(rough(points, seed, wobble))
    lengths = [math.dist(a, b) for a, b in zip(path, path[1:])]
    remaining = sum(lengths) * min(progress, 1)
    visible = [path[0]]
    for (x, y), (xx, yy), length in zip(path, path[1:], lengths):
        if length > remaining:
            visible.append((x + (xx - x) * remaining / length,
                            y + (yy - y) * remaining / length))
            break
        visible.append((xx, yy))
        remaining -= length
    draw.line(visible, fill=color, width=width, joint='curve')


def arc(cx, cy, rx, ry, start=0, end=360, steps=40):
    for i in range(steps + 1):
        a = math.radians(start + (end - start) * i / steps)
        yield cx + rx * math.cos(a), cy + ry * math.sin(a)


def layer():
    return Image.new('RGBA', SIZE)


def composite(parts):
    frame = Image.new('RGBA', SIZE, 'black')
    for part in parts.values():
        frame.alpha_composite(part)
    return frame.convert('RGB')
