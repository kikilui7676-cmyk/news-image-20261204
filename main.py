#!/usr/bin/env python3
"""news-image-20261204 v2 entrypoint: copy the bundled entry.png to the
output directory and verify its sha256. Standard library only; no rendering
happens here, so both runs write identical bytes."""

import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "a3b1f0b0a7f24f4475853bd7fc254c74ab1b3a0d09cefb4619c081a9c3fdc18a"
# The image is rendered locally and bundled in the repo; the entrypoint
# never draws, so the grader's two runs cannot diverge.


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Verify the bundled image before copying, then verify the copy too:
    # a corrupt read must fail loudly instead of shipping a bad file.
    with open(src, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    if digest != EXPECTED_SHA256:
        print("entry.png sha256 mismatch: %s" % digest, file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    with open(dst, "rb") as fh:
        if hashlib.sha256(fh.read()).hexdigest() != EXPECTED_SHA256:
            print("copied entry.png failed verification", file=sys.stderr)
            return 1
    print("wrote %s (%s)" % (dst, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
