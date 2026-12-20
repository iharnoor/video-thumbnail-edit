"""Render the right-facing Rising Curve thumbnail pair or a custom headline."""
import argparse
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageCms, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FACE = ROOT / "assets/thumbnail-faces/leather jacket/best5_cutouts/skeptical_02_t36.44_cutout.png"
FONT = ROOT / "fonts/poppins/Poppins-Bold.ttf"
ICONS = [HERE / "icons" / f"{key}.png" for key in ("grok", "codex", "claude")]
LANCZOS = Image.Resampling.LANCZOS
PRESETS = {"A": ("Don’t Waste", "Your Time", 630), "C": ("Build Your", "First AI Agent", 598)}


def place(canvas, layer, x, y, shadow):
    left, top = int(x - layer.width / 2), int(y - layer.height / 2)
    mask = Image.new("L", canvas.size)
    mask.paste(layer.getchannel("A"), (left, top + shadow // 2))
    mask = mask.filter(ImageFilter.GaussianBlur(shadow)).point(lambda n: n * .65)
    canvas.paste((0, 0, 0, 190), (0, 0, *canvas.size), mask)
    canvas.alpha_composite(layer, (left, top))


def portrait(canvas):
    photo = Image.open(FACE).convert("RGBA")
    photo = photo.crop(photo.getbbox())
    # Remove the thin background sliver beside the hair on this specific cutout.
    mask = photo.getchannel("A")
    ImageDraw.Draw(mask).polygon([(380, 0), (498, 0), (489, 83), (470, 123),
                                 (455, 164), (391, 179)], 0)
    photo.putalpha(mask.filter(ImageFilter.GaussianBlur(1.7)))
    photo = ImageOps.mirror(photo).resize((950, int(950 * photo.height / photo.width)), LANCZOS)
    channels = [v.point(lambda x: 255 * (x / 255) ** .88 * gain)
                for v, gain in zip(photo.convert("RGB").split(), (1, 1.115, 1.185))]
    rgb = ImageEnhance.Color(Image.merge("RGB", channels)).enhance(.82)
    rgb = rgb.filter(ImageFilter.UnsharpMask(2, 75, 4))
    rgb.putalpha(photo.getchannel("A").filter(ImageFilter.MinFilter(3)))
    # Continue the jacket diagonally beyond the source crop.
    wide = Image.new("RGBA", (1250, photo.height))
    wide.paste(rgb, (150, 0))
    for j in range(150):
        for src, dst in [(j // 4, 149 - j), (949 - j // 4, 1100 + j)]:
            strip = rgb.crop((src, 0, src + 1, rgb.height))
            wide.paste(strip, (dst, round(j * 1.32 + j * j * .009)))
    place(canvas, wide, 256, 3 + photo.height / 2, 14)


def arrow(canvas):
    layer = Image.new("RGBA", (2560, 1440))
    draw = ImageDraw.Draw(layer)
    points = [2 * z for z in (956+332j, 953+378j, 966+437j, 1040+485j)]

    def curve(t):
        return sum(z * math.comb(3, i) * t**i * (1-t)**(3-i) for i, z in enumerate(points))

    def xy(z):
        return z.real, z.imag

    for t in np.linspace(0, 1, 300):
        center = curve(t)
        span = (4 + 8 * math.sin(t * 2.5)) * 1.04 * (1+1j)
        draw.ellipse([xy(center - span), xy(center + span)], "#101012")
    tip = curve(1)
    u = (tip - curve(.99)) / abs(tip - curve(.99))
    draw.line([xy(tip + (-64+39j)*u*1.04), xy(tip + u*4), xy(tip + (-64-39j)*u*1.04)],
              fill="#101012", width=20, joint="curve")
    canvas.alpha_composite(layer.resize(canvas.size, LANCZOS))


def background(icons):
    canvas = Image.new("RGBA", (1280, 720), "white")
    layer = Image.new("RGBA", (3840, 2160))
    draw = ImageDraw.Draw(layer)

    def line(points, color, width):
        draw.line([(round(x*3), round(y*3)) for x, y in points], color, width*3, joint="curve")

    def axis(x):
        return 547 - (x-1040)*.158

    line([(202, axis(202)), (1280, axis(1280))], "#171719", 7)
    line([(1040-750*t, 547+97*t**.63+145*t) for t in np.linspace(1, 0, 450)], "#f00009", 10)
    line([(1040+164*(1-(1-t)**3.4), 547-563*t) for t in np.linspace(0, 1, 450)], "#00bc33", 14)
    draw.ellipse((3067, 1588, 3173, 1694), fill="black")
    canvas.alpha_composite(layer.resize(canvas.size, LANCZOS))
    for i, path in enumerate(icons):
        tile = Image.open(path).convert("RGBA").resize((125, 125), LANCZOS)
        tile = tile.rotate(9, resample=Image.Resampling.BICUBIC, expand=True)
        x = 633 + 147*i
        place(canvas, tile, x, axis(x)-48, 19)
    arrow(canvas)
    portrait(canvas)
    ImageDraw.Draw(canvas).rectangle((481, 169, 1145, 302), "#ef0004")
    return canvas


def headline(canvas, text, y, width, height, color):
    font = ImageFont.truetype(str(FONT), 278)
    mask = Image.new("L", (5600, 520))
    draw = ImageDraw.Draw(mask)
    x = 16
    for char in text:
        draw.text((x, 360), char, font=font, anchor="ls", fill=255)
        x += font.getlength(char) - 12
    if not mask.getbbox() or x > 5530:
        raise ValueError("Use a short, nonempty headline")
    mask = mask.crop(mask.getbbox())
    if width is None:
        width = min(650, round(height * mask.width / mask.height))
    left = 481 + (664-width)//2
    canvas.paste(color, (left, y, left+width, y+height), mask.resize((width, height), LANCZOS))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("renders"))
    parser.add_argument("--copy", nargs=2, metavar=("TOP", "RED"))
    parser.add_argument("--icons", type=Path, nargs=3, default=ICONS)
    args = parser.parse_args()
    if args.out.resolve() == HERE:
        parser.error("Choose a separate output directory to preserve the reference pair")
    args.out.mkdir(parents=True, exist_ok=True)
    base = background(args.icons)
    variants = {"custom": (*args.copy, None)} if args.copy else PRESETS
    for name, (first, second, width) in variants.items():
        image = base.copy()
        headline(image, first, 47, width, 96, "#09090b")
        headline(image, second, 182, 630, 107, "white")
        profile = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
        image.convert("RGB").save(args.out / f"{name}.jpg", quality=96, subsampling=0,
                                  icc_profile=profile)


if __name__ == "__main__":
    main()
