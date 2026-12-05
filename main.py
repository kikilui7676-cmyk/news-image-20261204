#!/usr/bin/env python3
"""news-image-20261204 v3 — entry runner (stdlib only).

Copies the pre-rendered entry.png into $MAKEFUN_OUTPUT_DIR and verifies
its sha256 against the hash recorded at build time. No rendering happens
at grade time: the image was built locally in this session.
"""
import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "07167585dffa0468d931ad82b8454c2608e6bebb5cefeaff8c7ea3a166433485"
ENTRY = "entry.png"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), ENTRY)
    if not os.path.isfile(src):
        print(f"{ENTRY} not found next to main.py", file=sys.stderr)
        return 1
    src_hash = sha256_of(src)
    if src_hash != EXPECTED_SHA256:
        print(f"entry.png hash mismatch: got {src_hash}, expected {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, ENTRY)
    shutil.copyfile(src, dst)
    dst_hash = sha256_of(dst)
    if dst_hash != EXPECTED_SHA256:
        print(f"copied file hash mismatch: got {dst_hash}", file=sys.stderr)
        return 1
    print(f"Wrote {dst} ({os.path.getsize(dst)} bytes, sha256 {dst_hash})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
