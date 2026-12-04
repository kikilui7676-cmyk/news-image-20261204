#!/usr/bin/env python3
"""news-image-20261204 entry program.

Copies the pre-rendered entry.png (built in this session from verified
4 December 2026 world news) to $MAKEFUN_OUTPUT_DIR/entry.png and verifies
the copy byte-for-byte. Stdlib only; no network; deterministic.
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(SRC, "rb") as f:
        data = f.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        sys.exit("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        sys.exit("entry.png exceeds 1 MiB: %d bytes" % len(data))
    if len(data) < 33 or data[12:16] != b"IHDR":
        sys.exit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024:
        sys.exit("entry.png exceeds 1024x1024: %dx%d" % (width, height))
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    tmp = dst + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, dst)
    with open(dst, "rb") as f:
        written = f.read()
    if written != data:
        sys.exit("verification failed: output differs from entry.png")
    print("wrote %s (%dx%d, %d bytes, sha256 %s)"
          % (dst, width, height, len(data), sha256_hex(data)))


if __name__ == "__main__":
    main()
