"""Regenerate the illustrated Clipper style samples without camera or reference footage."""
from PIL import Image, ImageDraw
from clipper import ROOT, caption, compose, font, stage, title


def placeholder():
    p = Image.new('RGB', (1080, 748), '#354c65')
    d = ImageDraw.Draw(p)
    d.rectangle((0, 0, 210, 748), '#aecac8')
    d.rectangle((886, 0, 1080, 748), '#24304a')
    for y in (96, 357):
        d.rectangle((842, y+122, 1080, y+138), '#d69862')
        for j, c in enumerate(['#709b9a', '#aa6052', '#cfac78']):
            d.rectangle((889+49*j, y+16*j, 931+49*j, y+120), c)
    ink, skin = '#10192a', '#cb896c'
    d.ellipse((119, 515, 961, 1040), '#196989')
    d.rounded_rectangle((464, 399, 616, 593), 70, skin)
    d.rounded_rectangle((317, 44, 763, 436), 168, ink)
    d.rounded_rectangle((355, 137, 725, 515), 148, skin)
    d.ellipse((342, 80, 660, 216), ink)
    d.line((400, 301, 676, 301), ink, 14)
    for x in (455, 625):
        d.ellipse((x-72, 247, x+72, 374), '#e7bc99', ink, 14)
        d.ellipse((x-21, 280, x+8, 321), ink)
    d.arc((470, 352, 610, 462), 25, 155, ink, 13)
    return p


def sample(i):
    p = Image.new('RGB', (1000, 520), '#101d30')
    d = ImageDraw.Draw(p)
    d.text((60, 40), 'Voice track', '#98d8fe', font(48))
    gap = [255, 255, 255, 120, 0, 0][i]
    for x in [62, 375+gap]:
        d.rounded_rectangle((x, 163, x+300, 372), 14, '#16608c')
        for j in range(18, 288, 13):
            a = 8 + (j*7)%81
            d.line((x+j, 267-a, x+j, 267+a), '#97e8ff', 8)
    if gap:
        d.line((370, 267, 368+gap, 267), '#fd9870', 7)
        if i in [1, 2]:
            d.rectangle((369, 156, 370+gap, 377), outline='#fd9870', width=6)
    label = ['2 s gap', 'Silence selected', 'Cut this gap', 'Closing the gap', 'Check the join', '2 s removed'][i]
    d.text((500, 445), label, '#ffe28e' if gap else '#89f8ca', font(46), anchor='mm')
    return p


if __name__ == '__main__':
    icon = Image.new('RGBA', (96, 96))
    for x, h in [(18, 10), (36, 29), (54, 20), (72, 9)]:
        ImageDraw.Draw(icon).line((x, 48-h, x, 48+h), '#0572b8', 9)
    face = placeholder()
    base = stage('Audio editor   ·   Example', [icon], 'xp')
    sheet = Image.new('RGB', (1152, 1604), '#faf8f4')
    d = ImageDraw.Draw(sheet)
    d.text((18, 18), 'Clipper', '#141414', font(44))
    d.text((18, 74), 'One reel, one trim, 9:16. Shown on the XP desktop.', '#464646', font(20))
    d.rounded_rectangle((18, 106, 398, 138), 16, '#3c6ec8')
    d.text((34, 122), 'DRAWN SAMPLE, NO CAMERA FOOTAGE', 'white', font(17), anchor='lm')
    beats = [('0:00', 'Trim a long pause', 'I can trim this gap.', 'Benefit, demo and face together'),
             ('0:08', 'Find the silence', 'I select the pause.', 'The control, framed tightly'),
             ('0:16', 'Keep both words', 'Just remove the gap.', 'The decision before the change'),
             ('0:26', 'Close the gap', 'Now bring them together.', 'The change happens on screen'),
             ('0:36', 'Play it back', 'I check the last word.', 'Proof: listen to the join'),
             ('0:45', 'Two seconds saved', 'Both words are intact.', 'Hold on the result')]
    for i, (start, heading, speech, note) in enumerate(beats):
        p = compose(base, sample(i), title(heading), caption(speech), face)
        if i == 0:
            opening = title(heading), caption(speech)
            p.resize((540, 960), Image.Resampling.LANCZOS).save(
                ROOT / 'styles/screenshots/clipper.jpg', quality=91)
        x, y = 18+378*(i%3), 154+704*(i//3)
        sheet.paste(p.resize((360, 640), Image.Resampling.LANCZOS), (x, y))
        d.text((x, y+646), f'{i+1}  ·  {start}', '#141414', font(19))
        d.text((x, y+671), note, '#464646', font(17))
    d.text((18, 1572), 'Illustrative timings and a made-up trim. Original drawings; no reference frames, '
           'footage or lines.', '#5a5a5a', font(16))
    sheet.save(ROOT / 'styles/storyboards/clipper.jpg', quality=90)

    vista = stage('Audio editor   ·   Example', [icon], 'vista')
    frame = compose(vista, sample(0), *opening, face)
    frame.resize((540, 960), Image.Resampling.LANCZOS).save(
        ROOT / 'styles/screenshots/clipper-vista.jpg', quality=91)
