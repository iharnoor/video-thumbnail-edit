"""Animated XP evidence pane. Put this folder on sys.path alongside xp.py."""
from functools import lru_cache
from PIL import Image, ImageDraw
import xp

@lru_cache(24)
def _shell(app, title):
    desktop = xp.base.copy()
    xp.tab(desktop, 324, 245, app, True)
    xp.win(desktop, 156, 99, 968, 544, title)
    return desktop

def cursor_at(seconds, path):
    """Interpolate a sequence of (seconds, x, y) inside the content pane."""
    t0, x, y = path[0]
    for t1, a, b in path[1:]:
        if seconds < t1:
            u = xp.smooth((seconds - t0) / (t1 - t0))
            return round(x + u * (a - x)), round(y + u * (b - y))
        t0, x, y = t1, a, b
    return x, y

def evidence(content, app, title, seconds, path=(), clicks=(), reveal=1):
    """Return a 1080 by 678 RGB image. Supply a 968 by 544 RGB scene.
    Pass reveal from 0 to 1 over eight frames for an opening from the taskbar.
    Mouse positions use scene pixels. Clicks and path use the same clock.
    """
    if content.size != (968, 544):
        raise ValueError('Frame the scene at 968 by 544 before compositing')
    desktop = _shell(app, title).copy()
    desktop.paste(content, (156, 99))
    if reveal < 1:
        window = desktop.crop((146, 50, 1134, 654))
        desktop = xp.base.copy()
        xp.tab(desktop, 324, 245, app, True)
        u = xp.smooth(reveal)
        w, h = round(220 + u * 768), round(45 + u * 559)
        desktop.paste(window.resize((w, h)), (round(330 - 184*u), round(624 - 574*u)))
    d = ImageDraw.Draw(desktop)
    xp.text(d, 1267, 700, f'{int(seconds)//60:02}:{int(seconds)%60:02}', 20, anchor='rm')
    if path and reveal >= 1:
        x, y = cursor_at(seconds, path)
        x, y = x + 156, y + 99
        for click in clicks:
            if 0 <= seconds - click < .28:
                r = round(12 + 136 * (seconds - click))
                d.ellipse((x-r,y-r,x+r,y+r), outline='#ffbe19', width=5)
        points = [(x+i,y+j) for i,j in [(0,0),(0,53),(13,40),(25,64),(36,58),(24,35),(44,35),(0,0)]]
        d.polygon([(a+3,b+4) for a,b in points], '#425372')
        d.polygon(points, 'white')
        d.line(points, '#101827', 4, joint='curve')
    return desktop.resize((1080,678), Image.Resampling.BILINEAR)
