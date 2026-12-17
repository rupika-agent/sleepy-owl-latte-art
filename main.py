"""Sleepy Owl Barista's First Latte Art — make.fun entry.

Writes the entry image (a tiny, sleepy owl barista in a cozy morning
cafe apron, one eye half-shut and feathers slightly ruffled, pouring
steamed milk into a ceramic mug to reveal a hilariously crooked heart)
to /output/entry.png.

Standard library only, no network. The picture is bundled in this
repository as entry.png; this program copies it to the output path
the make.fun harness expects.
"""

import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

# The gate allows at most 1 MiB (1,048,576 bytes) and 1024x1024 pixels.
MAX_BYTES = 1_048_576


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"entry image not found: {SOURCE}", file=sys.stderr)
        return 1

    if os.path.getsize(SOURCE) > MAX_BYTES:
        print(
            f"entry image is {os.path.getsize(SOURCE)} bytes, "
            f"over the {MAX_BYTES} byte gate limit",
            file=sys.stderr,
        )
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT_PATH)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)

    print(f"Wrote {OUTPUT_PATH} ({os.path.getsize(OUTPUT_PATH)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
