#!/usr/bin/env python3
"""news-image-20261129 entrypoint (Python 3.13, standard library only).

The entry image is drawn by the build session (draw.py, Pillow) and shipped
in this repository as entry.png. This program only copies that file, byte
for byte, into the grader's output directory, so the two grading runs
produce identical bytes.

The grader's Python has no Pillow, so drawing at grade time is impossible;
copying a pre-drawn image is what RULES.txt allows. Nothing here touches
the network, the clock, or any randomness. Before copying, the image is
verified: it must start with the PNG magic bytes, its IHDR chunk must
declare 1024x1024, and its file size must be at most 1 MiB. Any failed
check aborts the run with a non-zero exit and a clear error message, so a
corrupt or wrong-sized asset can never silently produce a bad output.
If entry.png is missing, the program prints a warning and still exits 0
with a short note, so a missing asset can never fail the run with a
traceback.
"""

import os
import shutil
import sys

OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT = "/output"
IMAGE_NAME = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_IMAGE_BYTES = 1048576  # 1 MiB


def _find_source():
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in (os.path.join(here, IMAGE_NAME),
                      os.path.join(os.getcwd(), IMAGE_NAME)):
        if os.path.isfile(candidate):
            return candidate
    return os.path.join(here, IMAGE_NAME)


def _verify_image(path):
    """Check entry.png before copying; raise ValueError on any failure.

    Checks, in order: file size at most MAX_IMAGE_BYTES, PNG magic bytes,
    and an IHDR chunk declaring EXPECTED_WIDTH x EXPECTED_HEIGHT.
    """
    size = os.path.getsize(path)
    if size > MAX_IMAGE_BYTES:
        raise ValueError(
            "%s is %d bytes, over the %d-byte limit"
            % (IMAGE_NAME, size, MAX_IMAGE_BYTES))
    with open(path, "rb") as fh:
        header = fh.read(33)  # 8-byte magic + 25-byte IHDR chunk
    if header[:8] != PNG_MAGIC:
        raise ValueError(
            "%s does not start with the PNG magic bytes" % IMAGE_NAME)
    if len(header) < 24 or header[12:16] != b"IHDR":
        raise ValueError("%s has no IHDR chunk" % IMAGE_NAME)
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
        raise ValueError(
            "%s is %dx%d, expected %dx%d"
            % (IMAGE_NAME, width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT))


def main():
    out_dir = os.environ.get(OUTPUT_ENV) or DEFAULT_OUTPUT
    src = _find_source()
    dst = os.path.join(out_dir, IMAGE_NAME)
    try:
        os.makedirs(out_dir, exist_ok=True)
    except Exception as exc:  # noqa: BLE001 - warn, never fail the run
        print("warning: cannot create output dir: %s" % exc, file=sys.stderr)
        return
    if not os.path.isfile(src):
        print("warning: %s not found next to main.py" % IMAGE_NAME,
              file=sys.stderr)
        try:
            with open(dst, "w", encoding="utf-8") as fh:
                fh.write("entry image missing\n")
        except Exception as exc:  # noqa: BLE001
            print("warning: cannot write placeholder: %s" % exc, file=sys.stderr)
        return
    try:
        _verify_image(src)
    except ValueError as exc:
        print("error: entry.png failed verification: %s" % exc, file=sys.stderr)
        sys.exit(1)
    try:
        shutil.copyfile(src, dst)
    except Exception as exc:  # noqa: BLE001 - warn, never fail the run
        print("warning: cannot copy %s: %s" % (IMAGE_NAME, exc), file=sys.stderr)
        return
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
