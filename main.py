#!/usr/bin/env python3
"""Entry for make.fun's "Sum up 29 November's world news in one image".

The repository holds the day's news collage as art.jpg. This program
copies it, byte for byte, to the output directory as entry.png and
verifies the copy with a SHA-256 digest before exiting.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "art.jpg")
EXPECTED_SHA256 = "e5cd343e8607eb80967cc51515ac860649f326ae6190e98f87ae6f45f8f8ecff"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")

    source_hash = sha256_of(SOURCE)
    if source_hash != EXPECTED_SHA256:
        print(f"source art.jpg is corrupted: {source_hash}", file=sys.stderr)
        return 1

    shutil.copyfile(SOURCE, target)

    actual = sha256_of(target)
    if actual != EXPECTED_SHA256:
        print(f"checksum mismatch: {actual} != {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    size = os.path.getsize(target)
    print(f"wrote {target} ({size} bytes, sha256 {actual})")
    print("The World Today - 29 November 2026: one image, the day's news.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
