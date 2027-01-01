"""Illustrative false start. All waveforms are synthetic. No camera or audio needed."""
from math import exp, sin
from pathlib import Path
from PIL import Image, ImageDraw
from ink import ACCENT, WHITE, arc, composite, font, layer, reveal, stroke

ROOT = Path(__file__).resolve().parents[4]
# Peaks are in 10-pixel units. The keeper is drawn identically on both tracks.
PEAKS = [(6, 62, 3), (16, 78, 3.5), (24, 34, 3), (41, 60, 3),
         (52, 91, 4), (61, 48, 2), (76, 55, 3.5), (84, 97, 3),
         (91, 53, 3.4), (103, 60, 3), (113, 78, 4), (125, 42, 3)]


def waveform(d, x, y, start, progress):
    for i in range(start, start + round((136 - start) * progress)):
        level = sum(h * exp(-((i - peak) / width) ** 2) for peak, h, width in PEAKS)
        h = 3 + level * (.75 + .25 * sin(i * 4.4))
        u = x + 10 * (i - start)
        d.line((u, y - h, u + sin(i) * 2, y + h), WHITE, 5)


def microphone(d):
    stroke(d, [(225, 357), *arc(273, 270, 48, 48, 180, 360),
               (321, 357), *arc(273, 357, 48, 48, 0, 180)])
    for y in range(270, 333, 20):
        stroke(d, [(226, y), (250, y - 1)])
        stroke(d, [(299, y), (321, y - 1)])
    stroke(d, [(199, 337), *arc(273, 356, 74, 74, 180, 0), (347, 337)])
    stroke(d, [(273, 431), (272, 476)])
    stroke(d, [(223, 478), (321, 476)])
    for x, y, dx, dy in [(170, 250, -36, -23), (166, 281, -47, 0), (170, 310, -32, 20)]:
        stroke(d, [(x, y), (x + dx, y + dy)])


def parts(frame):
    layers = {}

    def add(name):
        layers[name] = layer()
        return ImageDraw.Draw(layers[name])

    microphone(add('Microphone'))
    waveform(add('Recording'), 430, 350, 0, reveal(frame, 0, 10))
    if frame >= 27:
        d = add('False start')
        stroke(d, list(arc(578, 349, 180, 127, -52, 321, 52)),
               reveal(frame, 27), ACCENT, 5)
    if frame >= 36:
        add('Note').text((565, 156), 'false start', ACCENT, font(72, True), anchor='mm')
    if frame >= 70:
        d = add('Edit point')
        for y in range(220, 490, 28):
            if y < 220 + 280 * reveal(frame, 70):
                d.line((770, y, 770, y + 15), ACCENT, 4)
    if frame >= 103:
        d = add('Arrow')
        stroke(d, [(1472, 462), (1486, 494), (1491, 524), (1483, 557),
                   (1460, 584), (1410, 610), (1353, 618)], reveal(frame, 103))
        if frame >= 112:
            stroke(d, [(1390, 587), (1353, 618), (1395, 640)])
    if frame >= 120:
        waveform(add('Keeper'), 770, 775, 34, reveal(frame, 120, 10))
    if frame >= 158:
        stroke(add('Check'), [(506, 773), (557, 823), (665, 691)],
               reveal(frame, 158), ACCENT, 9)
    if frame >= 167:
        add('Result').text((1260, 915), 'One complete take', WHITE, font(54), anchor='mm')
    return layers


if __name__ == '__main__':
    sheet = Image.new('RGB', (1480, 1380), '#17191b')
    for i, t in enumerate([15, 49, 85, 114, 142, 180]):
        x, y = 24 + i % 2 * 728, 24 + i // 2 * 450
        im = composite(parts(t))
        sheet.paste(im.resize((704, 396), Image.Resampling.LANCZOS), (x, y))
        ImageDraw.Draw(sheet).text((x, y + 420), f'{i + 1:02d}     {t/30:.2f} s',
                                   WHITE, font(21), anchor='lm')
    sheet.save(ROOT / 'styles/storyboards/white-ink.jpg', quality=95, subsampling=0)
    im.resize((960, 540), Image.Resampling.LANCZOS).save(
        ROOT / 'styles/screenshots/long-white-ink.jpg', quality=95, subsampling=0)
