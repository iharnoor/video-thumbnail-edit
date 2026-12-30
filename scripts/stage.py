"""A camera for flat cards: place RGBA images in 3D space and film them with depth of field.

Opt-in for any style. Colours, cards and type stay the style's own; this only changes how big they
are, how they sit in space and how the camera moves past them. Needs numpy and OpenCV:
run through `python3 scripts/vedit.py py`.

    card = Plane(image, width=900)                       # width in frame pixels at z = 0
    cam = Camera(x=0, y=0, z=0, focus=0)
    shoot(background, [(card, dict(x=0, y=-100, z=0, ry=-14, rx=6))], cam)  -> uint8 RGB frame

Units are output pixels, origin at the frame centre, y down. z > 0 is further away. An object at
z = 0 with the camera at z = 0 shows at its real size. `focus` is the z that stays sharp.
Cards are drawn whole, furthest centre first, so two tilted cards that cut through each other won't intersect.
"""
import cv2
import numpy as np
from PIL import Image

LENS = 1700.0                                  # distance from the camera to z = 0: a mild portrait lens
MAX_BLUR = 26
NEAR = 120                                     # a card with a corner closer than this is not drawn
DETAIL = 3                                     # source pixels kept per frame pixel, so a push-in up to 3x stays sharp


def ease(u):
    """Fast start, soft landing."""
    u = min(1.0, max(0.0, u))
    return 1 - (1 - u) ** 4


def glide(u):
    """Slow in and out, for camera moves."""
    u = min(1.0, max(0.0, u))
    return u * u * u * (u * (6 * u - 15) + 10)


class Plane:
    """An RGBA image plus its shadow, stored premultiplied with smaller copies for clean shrinking."""

    def __init__(self, image, width=None, shadow=.30, spread=46, drop=34):
        width = image.width if width is None else width
        if width <= 0:
            raise ValueError(f'width must be above 0, got {width}')
        image = image.convert('RGBA')
        if image.width > DETAIL * width:
            w = max(1, round(DETAIL * width))
            image = image.resize((w, max(1, round(image.height * w / image.width))), Image.LANCZOS)
        im = np.asarray(image, np.float32) / 255
        im[..., :3] *= im[..., 3:]
        self.scale = width / image.width
        p = int(spread * 2.2 + abs(drop)) if shadow else 2
        im = cv2.copyMakeBorder(im, p, p, p, p, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
        if shadow:
            a = cv2.GaussianBlur(np.roll(im[..., 3], drop, 0), (0, 0), spread) * shadow
            im[..., 3] += a * (1 - im[..., 3])
        self.mips = [im]
        while min(self.mips[-1].shape[:2]) > 4:
            self.mips.append(cv2.pyrDown(self.mips[-1]))
        self.h, self.w = im.shape[:2]
        self._soft = {}

    def picture(self, shrink, blur):
        """(the copy nearest the drawn size, blurred by `blur` output pixels; how much wider and higher the blur made it).
        Kept, so holds are free."""
        lod = int(np.clip(np.floor(np.log2(max(shrink, 1.0)) + .35), 0, len(self.mips) - 1))
        if blur > 3:                           # soft pictures need no fine detail
            lod = min(len(self.mips) - 1, max(lod, int(np.log2(max(1, shrink * blur / 3)))))
        im, sigma = self.mips[lod], round(blur * shrink / 2 ** lod * 4) / 4       # in pixels of that copy
        if sigma < .5:
            return im, (1, 1)
        key = lod, sigma
        if key not in self._soft:
            if len(self._soft) > 5:
                self._soft.pop(next(iter(self._soft)))
            p = int(np.ceil(3 * sigma))                                            # room for the blur to fade out
            self._soft[key] = cv2.GaussianBlur(cv2.copyMakeBorder(im, p, p, p, p, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)), (0, 0), sigma)
        soft = self._soft[key]
        return soft, (soft.shape[1] / im.shape[1], soft.shape[0] / im.shape[0])


class Camera:
    def __init__(self, x=0., y=0., z=0., roll=0., focus=0., aperture=.020):
        self.x, self.y, self.z, self.roll, self.focus, self.aperture = x, y, z, roll, focus, aperture


def _corners(plane, x, y, z, rx, ry, rz, scale, grow=(1, 1)):
    s = plane.scale * scale
    a, b = plane.w / 2 * s * grow[0], plane.h / 2 * s * grow[1]
    p = np.array([[-a, -b, 0], [a, -b, 0], [a, b, 0], [-a, b, 0]], np.float64)
    (cx, sx), (cy, sy), (cz, sz) = [(np.cos(np.radians(v)), np.sin(np.radians(v))) for v in (rx, ry, rz)]
    turn = (np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
            @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]))
    return p @ turn.T + [x, y, z]


def project(points, cam, w, h):
    d = np.maximum(LENS + points[:, 2] - cam.z, NEAR)
    q = np.stack([(points[:, 0] - cam.x) * LENS / d, (points[:, 1] - cam.y) * LENS / d], 1)
    c, s = np.cos(np.radians(cam.roll)), np.sin(np.radians(cam.roll))
    return q @ np.array([[c, s], [-s, c]]) + [w / 2, h / 2]


def shoot(background, items, cam):
    """Draw [(Plane, placement)] over an RGB uint8 background, far to near. Placement keys:
    x y z rx ry rz scale alpha blur (blur adds to the lens blur)."""
    out = np.array(background, np.uint8)
    h, w = out.shape[:2]
    for plane, at in sorted(items, key=lambda i: -i[1].get('z', 0)):
        g = lambda k, d=0.: at.get(k, d)
        alpha, z = min(1., g('alpha', 1.)), g('z')
        depth = LENS + z - cam.z
        size = plane.scale * g('scale', 1.)
        if alpha <= 0.004 or depth < NEAR or min(plane.w, plane.h) * size * LENS / depth < 1:
            continue
        lens = abs(z - cam.focus) * cam.aperture * LENS / depth
        src, grow = plane.picture(depth / LENS / size, min(MAX_BLUR, lens + g('blur')))
        corners = _corners(plane, g('x'), g('y'), z, g('rx'), g('ry'), g('rz'), g('scale', 1.), grow)
        quad = project(corners, cam, w, h)
        (ax, ay), (bx, by) = quad[2] - quad[0], quad[3] - quad[1]
        if (LENS + corners[:, 2] - cam.z).min() < NEAR or abs(ax * by - ay * bx) < 2:      # through the lens, or edge on
            continue
        x0, y0 = np.maximum(np.floor(quad.min(0)).astype(int) - 2, 0)
        x1, y1 = np.minimum(np.ceil(quad.max(0)).astype(int) + 2, [w, h])
        if x1 <= x0 or y1 <= y0:
            continue
        sh, sw = src.shape[:2]
        m = cv2.getPerspectiveTransform(np.float32([[0, 0], [sw, 0], [sw, sh], [0, sh]]), np.float32(quad - [x0, y0]))
        layer = cv2.warpPerspective(src, m, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR) * alpha
        roi = out[y0:y1, x0:x1]
        roi[:] = np.clip(layer[..., :3] * 255 + roi * (1 - layer[..., 3:]) + .5, 0, 255).astype(np.uint8)
    return out
