"""Check both approved references and the headline-only test region."""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageChops

HERE = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([sys.executable, str(HERE / "render.py"), "--out", tmp], check=True)
    images = []
    for name in ("A.jpg", "C.jpg"):
        path = Path(tmp) / name
        with Image.open(path) as rendered, Image.open(HERE / name) as reference:
            assert rendered.size == (1280, 720) and path.stat().st_size < 2_000_000
            assert ImageChops.difference(rendered, reference).getbbox() is None, name
            images.append(rendered.copy())
    left, top, right, bottom = ImageChops.difference(*images).getbbox()
    assert left >= 480 and top >= 40 and right <= 1146 and bottom <= 304
    print("A and C match both approved images. Only the headline region differs.")
