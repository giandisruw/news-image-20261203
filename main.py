"""Entrypoint for make.fun news-image-20261203.

Ships the front page rendered beforehand by build_image.py: it
verifies the bundled entry.png is a whole, genuine PNG inside the
competition's limits and copies it to the output directory.

Standard library only. No network, no clock, no randomness, so two
runs write byte-identical output. `main.py --check` validates the
bundled image without writing anything.
"""

import binascii
import hashlib
import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def output_dir():
    """Where to write: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def die(message):
    print("error: " + message, file=sys.stderr)
    return 1


def check_png(path):
    """Validate the bundled image; return (size, width, height).

    Checks the PNG magic, the IHDR dimensions against the 1024x1024
    cap, and walks every chunk to the IEND marker, verifying each
    chunk's CRC, so a truncated or corrupted file is refused instead
    of shipped.
    """
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        return None, "entry.png is %d bytes, over the 1 MiB limit" % size
    with open(path, "rb") as handle:
        data = handle.read()
    if data[: len(PNG_MAGIC)] != PNG_MAGIC:
        return None, "entry.png is not a PNG file"

    pos = len(PNG_MAGIC)
    width = height = None
    chunks = 0
    saw_iend = False
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos : pos + 4])[0]
        ctype = data[pos + 4 : pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            return None, "entry.png is truncated inside chunk %r" % ctype
        body = data[pos + 8 : pos + 8 + length]
        want = struct.unpack(">I", data[pos + 8 + length : end])[0]
        got = binascii.crc32(ctype + body) & 0xFFFFFFFF
        if got != want:
            return None, "entry.png chunk %r fails its CRC" % ctype
        if ctype == b"IHDR":
            if length != 13:
                return None, "entry.png IHDR is %d bytes, not 13" % length
            width, height = struct.unpack(">II", body[:8])
            if width > MAX_SIDE or height > MAX_SIDE:
                return None, ("entry.png is %dx%d, over the 1024x1024 "
                              "limit" % (width, height))
        chunks += 1
        pos = end
        if ctype == b"IEND":
            saw_iend = True
            break
    if not saw_iend:
        return None, "entry.png has no IEND chunk"
    if width is None:
        return None, "entry.png has no IHDR chunk"
    if pos != len(data):
        return None, "entry.png has %d trailing bytes after IEND" % (
            len(data) - pos)
    return (size, width, height, chunks), None


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    check_only = False
    if argv == ["--check"]:
        check_only = True
    elif argv:
        return die("usage: main.py [--check]")

    here = os.path.dirname(os.path.abspath(__file__))
    bundled = os.path.join(here, "entry.png")
    if not os.path.isfile(bundled):
        return die("entry.png missing next to main.py")

    info, problem = check_png(bundled)
    if problem is not None:
        return die(problem)
    size, width, height, chunks = info
    if check_only:
        print("ok: entry.png (%d bytes, %dx%d, %d chunks)"
              % (size, width, height, chunks))
        return 0

    out = output_dir()
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.png")
    shutil.copyfile(bundled, target)

    with open(target, "rb") as handle:
        digest = hashlib.sha256(handle.read()).hexdigest()
    print("wrote %s (%d bytes, %dx%d, %d chunks, sha256 %s)"
          % (target, size, width, height, chunks, digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
