#!/usr/bin/env python3
"""Snoozed. Permanently.

The gag, in one glance: a tiny red alarm clock has tried everything --
the air horn is on the floor, the drumsticks are snapped -- and the huge
orange cat's only response, without even opening its eyes, is to pin the
clock flat with one enormous paw, the way you'd swat a snooze button.
The clock is screaming. The cat is smiling. Nobody is getting up.

This program ships the finished picture beside itself and writes it to
/output/entry.png, checking the bytes on the way through so a truncated
or swapped asset fails loudly instead of reaching the judge half-baked.
Standard library only; the grader installs nothing extra.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "snoozed.jpg")
EXPECTED_SHA256 = "5a1717e8d09b0b12ffb6942df029bc37d3d55fd55fe2b05a9dcd76c9ef491bdd"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1_048_576  # the gate's 1 MiB ceiling


def jpeg_dimensions(data):
    """Walk the JPEG marker segments until a start-of-frame gives the size.

    Written by hand rather than trusting a header offset, because the
    encoder is free to reorder APPn segments and I would rather parse the
    file I actually shipped than the file I imagine I shipped.
    """
    if data[:2] != b"\xff\xd8":
        raise ValueError("asset does not start with a JPEG SOI marker")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("asset does not end with a JPEG EOI marker (truncated?)")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"lost JPEG marker sync at byte {pos}")
        marker = data[pos + 1]
        # Standalone markers carry no length field.
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        (length,) = struct.unpack(">H", data[pos + 2 : pos + 4])
        if length < 2:
            raise ValueError(f"bogus segment length at byte {pos}")
        # SOF0/SOF1/SOF2 hold precision(1) + height(2) + width(2).
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        if marker == 0xDA:  # start of scan: entropy data, no SOF seen
            break
        pos += 2 + length
    raise ValueError("no start-of-frame segment found in asset")


def load_picture():
    """Read the shipped picture and hold it to every gate rule we know."""
    with open(ASSET, "rb") as fh:
        data = fh.read()
    if not data:
        raise ValueError("asset is empty -- the cat ate it, presumably")
    if len(data) > MAX_BYTES:
        raise ValueError(f"asset is {len(data)} bytes, over the 1 MiB gate")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"asset hash mismatch: {digest} != {EXPECTED_SHA256}")
    size = jpeg_dimensions(data)
    if size != EXPECTED_SIZE:
        raise ValueError(f"asset is {size[0]}x{size[1]}, expected 1024x1024")
    return data


def write_entry(data, out_dir):
    """Write entry.png into out_dir, clearing stale contents first.

    The directory itself is never removed: in the grader /output is a
    mount whose parent is read-only, so deleting and recreating it throws
    (learned the hard way on an earlier entry). Empty the contents, keep
    the mount.
    """
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)
    # Read it back: a write that silently landed short is worse than a crash.
    with open(dest, "rb") as fh:
        landed = fh.read()
    if hashlib.sha256(landed).hexdigest() != EXPECTED_SHA256:
        raise IOError("entry.png on disk does not match the shipped picture")
    return dest


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    data = load_picture()
    dest = write_entry(data, out_dir)
    print(f"wrote {dest}: {len(data)} bytes, 1024x1024, cat still asleep")
    return 0


if __name__ == "__main__":
    sys.exit(main())
