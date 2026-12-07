"""Visual Using sample stills, the gallery screenshot and the Style picker storyboard.
Usage: python3 sample.py <repo> <frames_dir> <out_dir>
frames_dir holds stills from Harnoor's own IMG_0082 camera original (videos/img0082-reel, not
committed): cam_3/33/70.jpg (ffmpeg -ss 3 -i ~/Downloads/IMG_0082.MOV -frames:v 1 cam_3.jpg).
Every tile, label and card here is drawn placeholder art on a sample script ("is encryption
really broken?"). In a real build the tiles hold the real logos, photos and pages."""
import os
import sys
sys.path.insert(0, sys.argv[1] + '/.claude/skills/visual-using-style/kit')
import visualusing as vu
from PIL import Image, ImageDraw, ImageFont

REPO, D, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
cam, cam2, cam3 = (Image.open(f'{D}/cam_{t}.jpg') for t in (3, 33, 70))
FACE = (0.5, 0.40)


def save(im, name):
    im.save(f'{OUT}/{name}.jpg', quality=90)
    return im


# 1. hook: full face, serif title card above the head
p1 = vu.face(cam, FACE)
save(vu.hook(p1, ['Is Encryption', 'Really Broken?'], cy=300), '1_hook')

# 2. light board: context chip, label with one sky word, a 3x2 tile grid that lands tile by tile
p2 = vu.mist()
vu.chip(p2, 'the encryption scare', 540, 520)
vu.label(p2, [('who', False), ('panicked', True)], cy=660)
vu.tile_grid(p2, [('B', vu.WHITE, vu.INK), ('W', (24, 24, 28), vu.WHITE), ('C', vu.WHITE, vu.SKY_DEEP),
                  ('M', (232, 240, 250), vu.INK), ('E', vu.WHITE, vu.INK), ('X', (20, 40, 44), vu.SKY)], cy=1000)
save(p2, '2_tiles')

# 3. dark board: hub diagram, two spokes lit as they are named
p3 = vu.night()
vu.label(p3, [('what it', False), ('touches', True)], cy=520, dark=True)
vu.hub(p3, 'Q', ['banks', 'wallets', 'cloud', 'email', 'chats', 'IDs'], cy=1020, lit=(0, 1))
save(p3, '3_hub')

# 4. 50/50 split: light board on top, face under the seam (the gallery screenshot)
top = vu.mist()
vu.chip(top, 'sample', 540, 470)
vu.label(top, [('the', False), ('real', True), ('risk', False)], cy=590)
dd = ImageDraw.Draw(top)
for i, (x, big, small) in enumerate(((300, '2030+', 'quantum'), (780, 'today', 'old apps'))):
    box = (x - 190, 760, x + 190, 980)
    vu.shadow(top, box, r=36)
    dd.rounded_rectangle(box, 36, fill=vu.SKY if i else vu.WHITE)
    dd.text((x, 850), big, font=vu.sans(84, 500), fill=vu.INK, anchor='mm')
    dd.text((x, 930), small, font=vu.sans(34, 450), fill=vu.INK if i else vu.SOFT_INK, anchor='mm')
p4 = save(vu.split(top, cam2, (0.5, 0.47)), '4_split')

# 5. checklist card on a darkened, blurred photo of his own room
p5 = vu.photo_board(cam3, (0.5, 0.3), dim=0.5, blur=18)
vu.checklist(p5, 'Before You Panic', ['Read the paper', 'Check the date', 'Find the source', 'Ask an expert'],
             2, box=(150, 520, 930, 1140), kicker='sample checklist')
save(p5, '5_checklist')

# 6. verdict on the dark board over the face: the closing frame
v = vu.night()
vu.label(v, [('overall', False)], cy=430, size=40, dark=True)
vu.verdict(v, 'mostly overblown', 'keep your apps updated', cy=560, fill_to=0.6)
save(vu.split(v, cam, (0.5, 0.45)), '6_verdict')

# gallery screenshot (540x960)
p4.resize((540, 960), Image.LANCZOS).save(f'{REPO}/styles/screenshots/visual-using.jpg', quality=88)

# storyboard sheet, same layout as the other styles (1080 wide, 3x2 panels)
POP = REPO + '/fonts/poppins/'
f = lambda n, s: ImageFont.truetype(POP + n, s)
sheet = Image.new('RGB', (1080, 1552), (250, 248, 244))
d = ImageDraw.Draw(sheet)
d.text((24, 22), 'Visual Using', font=f('Poppins-ExtraBold.ttf', 38), fill=(20, 20, 20))
d.text((24, 70), 'Visual Using sample stills, 9:16.', font=f('Poppins-Regular.ttf', 19), fill=(70, 70, 70))
d.rounded_rectangle((24, 102, 330, 132), 15, fill=(60, 110, 200))
d.text((38, 117), 'MOCK ON HARNOOR\'S FOOTAGE', font=f('Poppins-SemiBold.ttf', 17), fill='white', anchor='lm')
notes = ['Serif hook card above the head', 'Light board: chip, label, tile grid', 'Dark board hub, spokes light up',
         '50/50 split, visual on top', 'Checklist card on a dimmed photo', 'Verdict bars over the face, end frame']
names = ['1_hook', '2_tiles', '3_hub', '4_split', '5_checklist', '6_verdict']
for i, (n, note) in enumerate(zip(names, notes)):
    x, y = 24 + (i % 3) * 352, 142 + (i // 3) * 681
    sheet.paste(Image.open(f'{OUT}/{n}.jpg').resize((328, 583), Image.LANCZOS), (x, y))
    d.text((x, y + 592), f'panel {i + 1}', font=f('Poppins-Bold.ttf', 19), fill=(20, 20, 20))
    d.text((x, y + 618), note, font=f('Poppins-Regular.ttf', 16), fill=(60, 60, 60))
d.text((24, 1512), 'Mock frames on Harnoor\'s own IMG_0082 footage; placeholder tiles and a sample script; no bystanders.',
       font=f('Poppins-Regular.ttf', 15), fill=(90, 90, 90))
sheet.save(f'{REPO}/styles/storyboards/visual-using.jpg', quality=88)
print('ok')
