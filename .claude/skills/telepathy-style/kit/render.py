"""Telepathy motion preset. Time arguments use a nine-second reference clock."""
import argparse
import json
import subprocess
import sys
import tempfile
import wave
from functools import lru_cache
from math import pi, sin, cos
from pathlib import Path

import numpy as np
from PIL import Image, ImageColor, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[3]/'scripts'))
from layerkit import TAGS709, TO709, alpha_args  # noqa: E402
W, H = 1080, 1920
FONT = '/System/Library/Fonts/HelveticaNeue.ttc'
WHITE = (250, 252, 255)
INK = (23, 24, 28)
BEATS = [2.12, 2.48, 2.84, 3.20, 3.56]


def ease(t, start, duration):
    x = min(1, max(0, (t-start)/duration))
    return x*x*(3-2*x)


@lru_cache(128)
def font(size, weight=7):
    return ImageFont.truetype(FONT, size, index=weight)


def fit(s, size, width, weight=7):
    return font(min(size, int(size*width/max(1, font(size, weight).getlength(s)))), weight)


def blank():
    return Image.new('RGBA', (W, H))


@lru_cache(1)
def sky():
    y, x = np.mgrid[0:480, 0:270]
    a = (y/480)**1.45
    b = np.exp(-((x-135)/124)**2-((y-255)/125)**2)
    rgb = [4, 10, 32] + a[..., None]*[80, 90, 105] + b[..., None]*[13, 21, 39]
    im = Image.fromarray(rgb.astype('uint8')).resize((W, H)).convert('RGBA')
    d = ImageDraw.Draw(im)
    for x, y, r in np.random.default_rng(21).uniform(size=(220, 3)):
        d.circle((x*W, y*H), 1+r, tuple(int(v+45*r) for v in im.getpixel((int(x*W), int(y*H)))[:3]))
    return im


def pill(im, label, y, progress):
    f = fit(label, 56, 650)
    w = round(f.getlength(label)/2)+108
    x = 540+w-74
    glass = blank()
    d = ImageDraw.Draw(glass)
    d.rounded_rectangle((540-w, y-72, 540+w, y+72), 72, (*WHITE, 31), (*WHITE, 65), 2)
    d.text((540-37, y), label, (*WHITE, 232), f, anchor='mm')
    d.circle((x, y), 44, (*WHITE, 27), (*WHITE, 88), 2)
    if progress < 1:
        d.arc((x-43, y-43, x+43, y+43), -90, -90+360*progress, WHITE, 4)
    else:
        d.line([(x-19,y), (x-4,y+14), (x+21,y-17)], WHITE, 5)
    im.alpha_composite(glass)


def pointer(im, x, y, color, action='', pulse=0):
    layer = blank()
    d = ImageDraw.Draw(layer)
    if pulse:
        d.circle((x,y), 26+62*pulse, (*color, int(90*(1-pulse))), (*color,int(240*(1-pulse))), 4)
    if action:
        f = fit(action, 38, 205)
        width = int(f.getlength(action))+95
        left = min(x+54, W-45-width)
        d.rounded_rectangle((left,y+20,left+width,y+98),39,(24,24,26,245))
        d.circle((left+37,y+59),10,color)
        d.text((left+62,y+58),action,WHITE,f,anchor='lm')
    pts = [(x+i,y+j) for i,j in [(0,0),(0,64),(16,49),(28,76),(41,70),(28,44),(50,44),(0,0)]]
    d.polygon(pts, (8,9,11))
    d.line(pts, WHITE, 3, joint='curve')
    im.alpha_composite(layer)


def signal(t, cfg, colors, overlay):
    im = blank() if overlay else sky().copy()
    morph = ease(t, 1.43, .68)
    fade = 1-ease(t, 1.35, .65)
    # A field of moving sample points folds into the five meter positions.
    dots = blank()
    d = ImageDraw.Draw(dots)
    for j in range(21):
        for i in range(105):
            u = i/104
            phase = 10*u-3*t+j*.16
            amp = sin(pi*u)**1.6
            x = (20+1040*u)*(1-morph)+(220+160*(i//21))*morph
            y = 930+fade*((j-10)*15+amp*(158*sin(phase)+58*cos(phase*1.8)))+morph*(j-10)*14
            d.circle((x,y), 1+amp*2.5, (150+4*j,198+2*j,255,int((38+190*amp)*fade)))
    if fade:
        im.alpha_composite(dots.filter(ImageFilter.GaussianBlur(10)))
        im.alpha_composite(dots)
    if morph:
        bars = blank()
        d = ImageDraw.Draw(bars)
        for i, (beat, color) in enumerate(zip(BEATS, colors)):
            x = 220+i*160
            level = ease(t, beat-.16, .23)
            height = 395*morph
            bottom = 930+height/2
            top = bottom-height
            d.rounded_rectangle((x-72,top,x+72,bottom),22,(*WHITE,30),(*WHITE,57),2)
            h = height*level*([.68,.88,1,.79,.6][i]+.038*sin(10*t+i))
            if level:
                h = min(height, h)
                d.rounded_rectangle((x-72,bottom-h,x+72,bottom),min(22,h/2), color)
            if morph == 1:
                d.text((x,top-49),str(round(h/height*100)),WHITE,font(32,0),anchor='mm')
        if morph == 1:
            reflection = bars.crop((0,730,W,1128)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
            alpha = np.asarray(reflection.getchannel('A'))*.46*np.linspace(1,0,398)[:,None]**3
            reflection.putalpha(Image.fromarray(alpha.astype('uint8')))
            im.alpha_composite(reflection.filter(ImageFilter.GaussianBlur(8)), (0,1132))
        im.alpha_composite(bars)
    pill(im, cfg['connect'] if morph < .5 else cfg['prompt'], 500,
         ease(t,0,1.22) if morph < .5 else ease(t,1.96,1.67))
    if t > 1.65:
        pos = sum(ease(t,b-.25,.23) for b in BEATS[1:])
        x = 220+160*pos+330*(1-ease(t,1.65,.45))
        y = 1060+400*(1-ease(t,1.65,.45))-40*sin(pi*pos)**2
        p = min(1,max(0,(t-BEATS[round(pos)])/.33))
        pointer(im,x,y,colors[round(pos)],pulse=p)
    return im


def selection(t, cfg, colors, overlay):
    im = blank() if overlay else Image.new('RGBA',(W,H),'white')
    d = ImageDraw.Draw(im)
    lines = cfg['lines']
    f = min((fit(s,162,872,0) for s in lines), key=lambda face: face.size)
    pitch = int(f.size*1.18)
    y = 920-(len(lines)-1)*pitch/2
    k = cfg['select_line']
    center = y+k*pitch
    progress = ease(t,4.91,1.13)
    end = 100+f.getlength(lines[k])*progress
    if progress:
        d.rectangle((100,center-pitch*.48,end,center+pitch*.52), '#add6ff')
    for i, line in enumerate(lines):
        d.text((100,y+i*pitch),line,INK,f,anchor='lm')
    q = 1-ease(t,4.24,.63)
    pointer(im,end+685*q,center+43+350*q*q,colors[2],
            cfg['action'] if 4.9<t<6.45 else '',ease(t,4.9,.3))
    return im


def artwork(t, cfg, overlay=False):
    colors = list(map(ImageColor.getrgb,cfg['colors']))
    if t < 4.28:
        im = signal(t,cfg,colors,overlay)
        fade = ease(t,4,.28)
    elif t < 6.98:
        im = selection(t,cfg,colors,overlay)
        fade = ease(t,6.58,.4)
    else:
        im = blank() if overlay else Image.new('RGBA',(W,H),'white')
        s = cfg['end']
        ImageDraw.Draw(im).text((540,960),s,INK,fit(s,125,890),anchor='mm')
        fade = 1-ease(t,6.98,.55)
    if fade and overlay:
        im.putalpha(im.getchannel('A').point(lambda a: a*(1-fade)))
    elif fade:
        im = Image.blend(im, Image.new('RGBA',(W,H),'white'), fade)
    return im


@lru_cache(1)
def turntable():
    """Original demo footage for the lower slot."""
    y, x = np.mgrid[-480:480, -540:540]
    r = np.hypot(x,y)
    angle = np.arctan2(y,x)
    shine = (.5+.5*np.cos(2*angle+1.2))**6
    grooves = (1+np.cos(r*1.65))*6
    v = 12+shine*55+grooves+6*np.sin(r*.12)
    v[r>428] = 8
    disc = np.stack([v,v+2,v+7],axis=2)
    bg = [178,192,222]+(x+y)[:,:,None]*.042
    im = Image.fromarray(np.where((r<437)[:,:,None],disc,bg).clip(0,255).astype('uint8'))
    d = ImageDraw.Draw(im)
    d.circle((540,480),152,'#ff773f')
    d.circle((540,480),114,outline=INK,width=2)
    d.circle((540,480),18,INK)
    d.circle((540,480),10,'#ced6df')
    return im


def frame(t, cfg, overlay=False, plates=False):
    if not any(a <= t < b for a,b in cfg.get('half_screen', [])):
        return artwork(t,cfg,overlay)
    im = artwork(t,cfg,True)
    # Fit the active region uniformly. Extend its background to both edges.
    out = blank()
    top = im.crop((0,300,W,1580)).resize((810,960), Image.Resampling.LANCZOS)
    if not overlay:
        bg = sky() if t < 4 else Image.new('RGBA',(W,H),'white')
        bg = bg.crop((0,300,W,1580)).resize((W,960))
        if 4 <= t < 4.28:
            bg = Image.blend(sky().crop((0,300,W,1580)).resize((W,960)),bg,ease(t,4,.28))
        out.paste(bg)
    out.alpha_composite(top,(135,0))
    if not (overlay or plates):
        deck = turntable().copy()
        d = ImageDraw.Draw(deck)
        for j in range(3):
            a = t*3.49+j*.18
            d.circle((540+88*cos(a),480+88*sin(a)),14-j*3,INK)
        out.paste(deck,(0,960))
    return out


def score(path, duration):
    rate = 48000
    samples = np.zeros(round(duration*rate))
    events = [(0,220), (1.22,660), *zip(BEATS,[330,440,494,554,660]),
              (4.9,1280),(6.04,1560),(7.05,330),(7.13,494),(7.21,660)]
    for start, hz in events:
        i = round(start*duration/9*rate)
        u = np.arange(len(samples)-i)/rate
        env = (1-np.exp(-u*800))*np.exp(-u*(42 if hz>1000 else 3.9))
        samples[i:] += .23*env*np.sin(2*pi*hz*u)
    with wave.open(str(path),'wb') as out:
        out.setparams((1,2,rate,0,'NONE',''))
        out.writeframes((np.clip(samples,-1,1)*32767).astype('<i2').tobytes())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config',type=Path,default=ROOT/'style.json')
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument('--overlay',action='store_true')
    mode.add_argument('--plates',action='store_true')
    ap.add_argument('--output',type=Path)
    args = ap.parse_args()
    cfg = json.loads(args.config.read_text())
    duration = cfg['duration']
    if any(not 0 <= a < b <= 9 for a,b in cfg.get('half_screen', [])):
        ap.error('half_screen ranges must lie inside the nine-second reference clock')
    if duration <= 0 or len(cfg['colors']) != 5 or not 0 <= cfg['select_line'] < len(cfg['lines']):
        ap.error('Use positive duration, five colors and a valid zero-based select_line')
    output = args.output or ROOT/('plates.mov' if args.plates else 'switch-controls.mov' if args.overlay else 'Telepathy-switch.mp4')
    with tempfile.TemporaryDirectory() as tmp:
        cmd = ['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba',
               '-s','1080x1920','-r','30','-i','-']
        if args.overlay or args.plates:
            cmd += alpha_args()
        else:
            audio = Path(tmp)/'score.wav'
            score(audio,duration)
            cmd += ['-i',str(audio),'-c:a','aac','-c:v','libx264','-crf','16',
                    '-vf',f'{TO709},format=yuv420p',*TAGS709,'-movflags','+faststart']
        count = round(duration*30)
        with subprocess.Popen(cmd+[str(output)],stdin=subprocess.PIPE) as proc:
            for i in range(count):
                proc.stdin.write(frame(9*i/count,cfg,args.overlay,args.plates).tobytes())
        if proc.returncode:
            raise SystemExit(proc.returncode)


if __name__ == '__main__':
    main()
