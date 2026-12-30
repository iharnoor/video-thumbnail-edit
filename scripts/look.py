#!/usr/bin/env python3
"""Find the seconds of a finished video where little is on screen or nothing moves.

    python3 scripts/vedit.py look VIDEO...

Prints the time ranges to look at. It reads small colour frames, five a second:
  empty   over 60% of the frame is flat colour for 1 s or longer
  frozen  under 1% of the frame changes for 2.5 s or longer
Exit code 1 when it finds any. The numbers point at frames to look at; they don't judge taste.
A quiet hold on purpose is fine: say so in project.md. Paper or grain with nothing on it counts as full, so look at those yourself.
"""
import argparse
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

FPS, W, H, B = 5, 144, 256, 8                                             # W x H for 9:16; other shapes keep a long side of 256
EMPTY, EMPTY_FOR, FROZEN, FROZEN_FOR, FEW_CUTS = .60, 1.0, .01, 2.5, 8


def frames(video):
    r = subprocess.run([shutil.which('ffmpeg') or 'ffmpeg', '-v', 'error', '-threads', '2', '-i', str(video), '-an',
                        '-vf', f"fps={FPS},scale='round(iw*{H}/max(iw,ih)/{B})*{B}':'round(ih*{H}/max(iw,ih)/{B})*{B}'",
                        '-c:v', 'ppm', '-f', 'image2pipe', '-'], capture_output=True)
    if r.returncode or not r.stdout:
        raise SystemExit(f'cannot read {video}: {r.stderr.decode(errors="ignore").strip()[:200]}')
    head = b'\n'.join(r.stdout[:32].split(b'\n', 3)[:3]) + b'\n'              # P6, width height, 255
    w, h = map(int, head.split()[1:3])
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, len(head) + w * h * 3)[:, len(head):].reshape(-1, h, w, 3)


def spans(mask, least, extra=0):
    """[(start, end)] in seconds for runs of True that last `least` seconds or more. extra=1 when the mask compares
    neighbours: a run of n differences covers n + 1 frames."""
    edge = np.flatnonzero(np.diff(np.r_[0, np.asarray(mask, int), 0]))
    return [(a / FPS, (b + extra) / FPS) for a, b in edge.reshape(-1, 2) if (b - a + extra) / FPS >= least]


def measure(x):
    x = x.reshape(*x.shape[:3], -1)
    n, h, w, c = x.shape
    empty, moved = [], []
    for i in range(0, n, 200):                                            # in parts, so a long video stays small in memory
        part = x[i:i + 201].astype('f4')
        flat = part[:200].reshape(-1, h // B, B, w // B, B, c).std((2, 4)).max(-1) < 2
        empty.append(flat.mean((1, 2)))
        moved.append((np.abs(np.diff(part, axis=0)).max(-1) > 12).mean((1, 2)))
    empty, moved, secs = np.concatenate(empty), np.concatenate(moved), n / FPS
    blank, still = spans(empty > EMPTY, EMPTY_FOR), spans(moved < FROZEN, FROZEN_FOR, 1) if len(moved) else []
    share = lambda s: float(sum(b - a for a, b in s) / secs)
    return {'seconds': secs, 'empty': float(empty.mean()), 'empty_time': share(blank),
            'motion': float(np.median(moved)) if len(moved) else 0., 'frozen_time': share(still),
            'changes_per_min': float((moved > .35).sum() / secs * 60), 'empty_spans': blank, 'frozen_spans': still}


def report(video):
    m = measure(frames(video))
    say = lambda s: ', '.join(f'{a:.1f}-{b:.1f}' for a, b in s) or 'none'
    out = [f"{Path(video).name}: {m['seconds']:.1f}s | mostly empty {m['empty_time']:.0%} of the time | "
           f"frozen {m['frozen_time']:.0%} | big changes {m['changes_per_min']:.0f} a minute",
           f"  empty:  {say(m['empty_spans'])}", f"  frozen: {say(m['frozen_spans'])}"]
    if m['seconds'] >= 20 and m['changes_per_min'] < FEW_CUTS:
        out.append('  note: one layout nearly all the way through; check that is on purpose')
    return '\n'.join(out), not (m['empty_spans'] or m['frozen_spans'])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('videos', nargs='+')
    with ThreadPoolExecutor(2) as ex:
        res = list(ex.map(report, ap.parse_args().videos))
    print('\n'.join(t for t, _ in res))
    return 0 if all(ok for _, ok in res) else 1


if __name__ == '__main__':
    sys.exit(main())
