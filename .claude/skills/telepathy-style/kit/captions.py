"""Render a 30 fps transparent caption track or the Rattle example graphics."""
import argparse
import json
import re
import subprocess
from pathlib import Path

from PIL import ImageDraw
from render import WHITE, blank, fit


def timestamp(value):
    h, m, s, ms = map(int, re.split('[:,.]', value))
    return (h * 3600 + m * 60 + s) * 30 + round(ms * .03)


def read_srt(path):
    for block in re.split(r'\n\s*\n', path.read_text(encoding='utf-8-sig').strip()):
        lines = block.splitlines()
        if lines[0].isdigit():
            lines = lines[1:]
        start, end = lines[0].split('-->')
        yield timestamp(start.strip()), timestamp(end.strip()), ' '.join(lines[1:])


def caption(text, y, size):
    im = blank()
    draw = ImageDraw.Draw(im)
    face = fit(text, size, 888, 10)
    w = round(face.getlength(text) / 2) + 43
    draw.rounded_rectangle((540-w, y-62, 540+w, y+62), 62,
                           (11,16,30,231), (255,255,255,92), 2)
    draw.text((540, y-3), text, WHITE, face, anchor='mm')
    return im.tobytes()


def track(cfg, cues):
    empty = blank().tobytes()
    splits = cfg['split_frames']
    cursor = 0
    for start, stop, text in cues:
        if not cursor <= start < stop <= cfg['frames']:
            raise ValueError(f'Check overlapping or out-of-range cue: {text}')
        for _ in range(cursor, start):
            yield empty
        previous = None
        for frame in range(start, stop):
            split = any(a <= frame < b for a, b in splits)
            y = cfg['split_y' if split else 'full_y']
            if y != previous:
                data = caption(text, y, cfg['font_size'])
                previous = y
            yield data
        cursor = stop
    for _ in range(cursor, cfg['frames']):
        yield empty


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument('--srt', type=Path)
    mode.add_argument('--rattle-graphics', action='store_true')
    cli.add_argument('--config', type=Path, default=Path(__file__).with_name('rattle.json'))
    cli.add_argument('--output', type=Path, required=True)
    args = cli.parse_args()
    if args.output.exists():
        cli.error('Choose a new MOV filename to preserve existing exports.')
    if args.rattle_graphics:
        from rattle import board
        frames = (board(i).tobytes() for i in range(1474))
    else:
        cfg = json.loads(args.config.read_text())
        frames = track(cfg, read_srt(args.srt))
    cmd = ['ffmpeg', '-v', 'error', '-n', '-f', 'rawvideo', '-pix_fmt', 'rgba',
           '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'prores_ks',
           '-profile:v', '4', '-pix_fmt', 'yuva444p10le', str(args.output)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        for data in frames:
            proc.stdin.write(data)
    if proc.returncode:
        raise SystemExit(proc.returncode)


if __name__ == '__main__':
    main()
