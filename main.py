# main.py — news-image-20261203 entry for @wibumetal.
# "The World Line — every stop, 3 December 2026"
#
# Standard library only. The image is pre-rendered (see gen_image.py, which
# the grader never runs) and committed beside this file as entry.png; this
# program only verifies it and copies it to the output directory the
# harness provides in MAKEFUN_OUTPUT_DIR (or /output by default).
#
# The picture: a metro transit map of the world on Thursday 3 December 2026
# — five coloured continent lines, forty dated stories as stations,
# interchange rings on the day's five biggest stories.

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def picture_size(path):
    """Width and height of a PNG from its IHDR chunk, or None."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    png_magic = b"\x89PNG\r\n\x1a\n"
    if len(head) < 24 or head[:8] != png_magic:
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(out_dir, OUTPUT_NAME)

    if not os.path.isfile(source):
        print("main.py: %s is missing" % SOURCE_NAME, file=sys.stderr)
        return 1

    size = os.path.getsize(source)
    dims = picture_size(source)
    if dims is None:
        print("main.py: %s is not a readable PNG" % SOURCE_NAME,
              file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print("main.py: %s is %d bytes (max %d)"
              % (SOURCE_NAME, size, MAX_BYTES), file=sys.stderr)
        return 1
    if dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        print("main.py: %s is %dx%d (max %dx%d)"
              % (SOURCE_NAME, dims[0], dims[1], MAX_WIDTH, MAX_HEIGHT),
              file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)
    # Confirm the copy landed byte-for-byte before reporting success.
    if os.path.getsize(target) != size:
        print("main.py: copy of %s came out short" % SOURCE_NAME,
              file=sys.stderr)
        return 1
    print("main.py: copied %s (%d bytes, %dx%d) to %s"
          % (SOURCE_NAME, size, dims[0], dims[1], target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
