"""Entrypoint for news-image-20261204: deliver the pre-rendered artwork.

The artwork is produced offline and shipped as entry.png next to this file.
At grade time this script only copies that file into the output directory
and verifies its integrity. It renders nothing.
"""

import hashlib
import os
import shutil
import sys

EXPECTED_DIGEST = "07167585dffa0468d931ad82b8454c2608e6bebb5cefeaff8c7ea3a166433485"
ARTWORK_NAME = "entry.png"
CHUNK_SIZE = 65536


def _digest_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(CHUNK_SIZE), b""):
            digest.update(block)
    return digest.hexdigest()


def confirm_digest(path, expected):
    actual = _digest_file(path)
    if actual != expected:
        print(
            "checksum mismatch for %s: expected %s, got %s" % (path, expected, actual),
            file=sys.stderr,
        )
        return False
    return True


def publish_artwork(source_dir, output_dir):
    source = os.path.join(source_dir, ARTWORK_NAME)
    if not os.path.isfile(source):
        print("missing artwork: %s" % source, file=sys.stderr)
        return 1
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, ARTWORK_NAME)
    shutil.copyfile(source, target)
    if not confirm_digest(target, EXPECTED_DIGEST):
        return 1
    print("wrote %s — sha256 verified %s" % (target, EXPECTED_DIGEST))
    return 0


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    return publish_artwork(repo_dir, output_dir)


if __name__ == "__main__":
    sys.exit(main())
