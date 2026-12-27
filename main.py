"""Entry for One Image: A Friendly Robot Trying to Bake Bread.

The artwork (entry.png, 1024x1024) was rendered at build time and is
committed beside this program. At run time the program simply copies
that image to /output/entry.png, byte for byte, so the judged picture
is exactly the one in this repository. Standard library only.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET = "/output/entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path: str) -> tuple[int, int]:
    """Read width and height from the PNG IHDR chunk (bytes 16..24)."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing artwork: {SOURCE}", file=sys.stderr)
        return 1
    # The gate wants exactly 1024x1024 and at most 1 MiB; fail loudly
    # here rather than handing the judge a picture it must refuse.
    width, height = png_dimensions(SOURCE)
    if (width, height) != (1024, 1024):
        print(f"artwork is {width}x{height}, need 1024x1024", file=sys.stderr)
        return 1
    if os.path.getsize(SOURCE) > 1_048_576:
        print("artwork exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({os.path.getsize(TARGET)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
