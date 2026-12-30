"""Shared render helpers for every kit and per-video script: fast alpha layers, one-pass preview, drawing cache.

    sys.path.insert(0, f'{REPO}/scripts'); from layerkit import Layer, memo, composite

    with Layer('renders/captions.mov', 1080, 1920, 30) as out:      # ProRes 4444 with alpha, Rec. 709
        for f in range(total):
            k = caption_at(f)                                       # anything that names the picture
            out.write(lambda: draw_caption(k), key=k)               # drawn once, then reused while key is unchanged

Why it exists (docs/10x-hunt.md has the numbers): the per-video scripts encoded with prores_ks, which was about 94% of the
CPU time of a build, and with ffmpeg's default BT.601 matrix, which Final Cut reads as Rec. 709, so accents came out wrong.
Needs ffmpeg only; frames may be PIL images, numpy arrays or raw RGBA bytes.
"""
import functools, hashlib, json, os, pickle, subprocess, sys, uuid
from pathlib import Path

TAGS709 = ['-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv']
# VideoToolbox tags small layers as SD and leaves primaries unknown, so the frame header is stamped as well.
STAMP709 = ['-bsf:v', 'prores_metadata=color_primaries=bt709:color_trc=bt709:colorspace=bt709']
TO709 = 'scale=out_color_matrix=bt709:out_range=tv'


def ffmpeg():
    return os.environ.get('LAYERKIT_FFMPEG', 'ffmpeg')


@functools.lru_cache(None)
def _works(program, encoder, pix, profile):
    """Try the encoder for real: it can be listed and still refuse to start (no media engine, a VM, CI)."""
    r = subprocess.run([program, '-nostdin', '-v', 'error', '-f', 'lavfi', '-i', 'color=c=red@0.5:s=320x240:r=30,format=rgba', '-frames:v', '2',
                        '-c:v', encoder, *profile, '-pix_fmt', pix, '-f', 'null', '-'], capture_output=True)
    return r.returncode == 0


def alpha_args(hardware=None):
    """ffmpeg output options for a ProRes 4444 alpha layer. hardware: None = use it when it works, True, False."""
    if hardware is None:
        hardware = sys.platform == 'darwin' and _works(ffmpeg(), 'prores_videotoolbox', 'bgra', ('-profile:v', '4444'))
    if hardware:
        return ['-c:v', 'prores_videotoolbox', '-profile:v', '4444', '-pix_fmt', 'bgra', *TAGS709, *STAMP709]
    return ['-vf', f'{TO709},format=yuva444p10le', '-c:v', 'prores_ks', '-profile:v', '4444', '-vendor', 'apl0', *TAGS709, *STAMP709]


def preview_args(quality=68):
    """ffmpeg output options for a review MP4. quality is VideoToolbox's 1-100 scale."""
    if sys.platform == 'darwin' and _works(ffmpeg(), 'h264_videotoolbox', 'yuv420p', ('-q:v', '60')):
        return ['-c:v', 'h264_videotoolbox', '-q:v', str(quality), '-profile:v', 'high', '-pix_fmt', 'yuv420p', *TAGS709]
    return ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', *TAGS709]


def _raw(im):
    if isinstance(im, (bytes, bytearray, memoryview)):
        return im
    if hasattr(im, 'mode'):                                          # PIL
        return (im if im.mode == 'RGBA' else im.convert('RGBA')).tobytes()
    return im.tobytes()                                              # numpy, HxWx4 uint8


def _part(path, ext='.mov'):
    """A temporary name beside `path` that no other writer uses, with the same extension so ffmpeg picks the same format."""
    root, own = os.path.splitext(str(path))
    return f'{root}.{uuid.uuid4().hex[:8]}.part{own or ext}'


def _frozen(key):
    """The key as bytes: 0 and False differ, arrays compare, and changing a list later can't change the key kept here."""
    try:
        return None if key is None else pickle.dumps(key)
    except Exception:                                                # can't be pickled: draw every time
        return None


class Layer:
    """One alpha layer on disk. It is written under a temporary name and moved into place when it is complete, so a stopped
    render never leaves half a file, and an existing file is refused unless overwrite=True (Final Cut keeps the copy it
    imported: a changed layer needs a new name)."""

    def __init__(self, path, width=1080, height=1920, fps=30, hardware=None, overwrite=False):
        self.path, self.size, self.overwrite = str(path), width * height * 4, overwrite
        if os.path.exists(self.path) and not overwrite:
            raise FileExistsError(f'{self.path} exists. Use a new name (v2) or pass overwrite=True before Final Cut has imported it.')
        self.tmp, self.frames, self.drawn, self._key, self._last = _part(self.path), 0, 0, None, None
        self.proc = subprocess.Popen([ffmpeg(), '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{width}x{height}',
                                      '-r', str(fps), '-i', 'pipe:0', *alpha_args(hardware), self.tmp], stdin=subprocess.PIPE)

    def write(self, frame, key=None):
        """frame: a picture, or a function that draws it. With the same key as the frame before, nothing is drawn."""
        key = _frozen(key)
        if key is None or key != self._key or self._last is None:
            data = _raw(frame() if callable(frame) else frame)
            if len(data) != self.size:
                raise ValueError(f'{self.path}: frame has {len(data)} bytes, expected {self.size}')
            self._last, self._key = data, key
            self.drawn += 1
        self.proc.stdin.write(self._last)
        self.frames += 1

    def close(self, ok=True):
        try:
            self.proc.stdin.close()
        except BrokenPipeError:                                      # ffmpeg died first; its exit code says so below
            pass
        code = self.proc.wait()
        try:
            if ok and code == 0 and self.frames:
                self._place()
                return self.path
        finally:
            if os.path.exists(self.tmp):
                os.remove(self.tmp)
        if ok:
            raise RuntimeError(f'{self.path}: ' + ('no frames written' if code == 0 else f'ffmpeg exited {code}'))

    def _place(self):
        if not self.overwrite:
            try:
                return os.link(self.tmp, self.path)                  # fails if another writer finished this name first
            except FileExistsError:
                raise
            except OSError:                                          # a disk without hard links
                if os.path.exists(self.path):
                    raise FileExistsError(self.path)
        os.replace(self.tmp, self.path)

    def __enter__(self):
        return self

    def __exit__(self, kind, *_):
        self.close(ok=kind is None)


def memo(fn):
    """Cache a drawing helper (text, chips, icons) by its arguments. Returns a copy, so callers may paint on the result."""
    @functools.lru_cache(512)
    def cached(*a, **k):
        return fn(*a, **k)

    @functools.wraps(fn)
    def wrapper(*a, **k):
        try:
            im = cached(*a, **k)
        except TypeError:                                            # an unhashable argument: just draw it
            return fn(*a, **k)
        return im.copy() if hasattr(im, 'copy') else im
    return wrapper


def composite(out, base, layers, frames, fps=30, audio=None, quality=68):
    """Camera base + layers -> review MP4 in one encode. layers: [(path, start_frame)] bottom to top."""
    cmd, fc, last = [ffmpeg(), '-nostdin', '-v', 'error', '-y', '-i', str(base)], [], '0:v'
    for k, (path, start) in enumerate(layers):
        cmd += ['-itsoffset', f'{start / fps:.6f}', '-i', str(path)]  # the input clock carries the offset, so no setpts per layer
        fc.append(f'[{k + 1}:v]format=yuva420p[l{k}];[{last}][l{k}]overlay=eof_action=pass:repeatlast=0:format=yuv420[v{k}]')
        last = f'v{k}'
    fc.append(f'[{last}]format=yuv420p[out]')
    if audio:
        cmd += ['-i', str(audio)]
    cmd += ['-filter_complex', ';'.join(fc), '-map', '[out]']
    if audio:
        cmd += ['-map', f'{len(layers) + 1}:a', '-c:a', 'aac', '-b:a', '256k']
    subprocess.run([*cmd, '-frames:v', str(frames), *preview_args(quality), '-movflags', '+faststart', str(out)], check=True)
    return str(out)


def run_cached(cmd, out, inputs=()):
    """Run an ffmpeg command (without `out`) unless `out` was already made by the same command from the same, unchanged
    inputs. For camera pieces: changing one beat then re-renders one piece. A failed run keeps the last good file.
    Returns True when it had to run."""
    stamp = hashlib.sha256(json.dumps([list(map(str, cmd)), [[str(p), os.stat(p).st_size, os.stat(p).st_mtime_ns] for p in inputs]]).encode()).hexdigest()
    note = f'{out}.key'
    made = lambda: f'{stamp} {os.stat(out).st_size} {os.stat(out).st_mtime_ns}'    # the output counts too, so a damaged piece is remade
    if os.path.exists(out) and os.path.exists(note) and Path(note).read_text() == made():
        return False
    tmp = _part(out, '')
    try:
        subprocess.run([*map(str, cmd), tmp], check=True)
        os.replace(tmp, out)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    Path(note).write_text(made())
    return True


def matrix(path):
    """The colour matrix tag of a video ('bt709', or 'unknown' on layers made the old way)."""
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=color_space', '-of', 'json', str(path)],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)['streams'][0].get('color_space', 'unknown')
