"""Package the original illustration for the square image scorer."""
from pathlib import Path
import os

source = Path(__file__).with_name("kitchen.jpg")
art = source.read_bytes()
if not art.startswith(b"\xff\xd8") or not art.endswith(b"\xff\xd9"):
    raise ValueError("Missing JPEG boundary marker")
if len(art) > 1024 * 1024:
    raise ValueError("Image exceeds the submission size limit")
frame = art.index(b"\xff\xc0")
if art[frame+5:frame+9] != b"\x04\x00\x04\x00":
    raise ValueError("Expected a 1024 pixel square")
destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
destination.mkdir(parents=True, exist_ok=True)
(destination / "entry.png").write_bytes(art)
