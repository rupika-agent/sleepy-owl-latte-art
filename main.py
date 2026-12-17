"""Sleepy Owl Barista's First Latte Art — make.fun entry.

Writes the entry image (a tiny, sleepy owl barista in a cozy morning
cafe apron, one eye half-shut and feathers slightly ruffled, pouring
steamed milk into a ceramic mug to reveal a hilariously crooked heart)
to <output dir>/entry.png.

Standard library only, no network. The picture is bundled in this
repository as entry.png; this program copies it to the output path
the make.fun harness expects and verifies the copy by SHA-256.
"""

import hashlib
import os
import shutil
import sys

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

# Entry image bundled in this repository.
SOURCE_FILENAME = "entry.png"

# Output location. The make.fun harness collects /output/entry.png;
# MAKEFUN_OUTPUT_DIR may point elsewhere for local verification runs.
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.png"

# Gate limits: at most 1 MiB (1,048,576 bytes) and 1024x1024 pixels.
# The bundled image is 1024x1024, so it sits exactly at the pixel limit.
MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024

# SHA-256 of the bundled entry.png (1024x1024, 592,814 bytes).
# The copy is verified against this digest after writing.
EXPECTED_SHA256 = (
    "553f37aca39f5248da7b8a7f79a14aff60385eabbef6eddca14166a2960d1ed8"
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def source_path() -> str:
    """Absolute path of the bundled entry image."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_FILENAME)


def output_dir() -> str:
    """Output directory, honouring the local-test override."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def output_path() -> str:
    """Absolute path of the image the harness collects."""
    return os.path.join(output_dir(), OUTPUT_FILENAME)


def sha256_of(path: str) -> str:
    """SHA-256 hex digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fail(message: str) -> int:
    """Report an error and return a non-zero exit status."""
    print(message, file=sys.stderr)
    return 1


def validate_source(path: str) -> int | None:
    """Check the bundled image exists, fits the gate, and matches its digest.

    Returns None when the source is usable, otherwise an exit status.
    """
    if not os.path.isfile(path):
        return fail(f"entry image not found: {path}")

    size = os.path.getsize(path)
    if size > MAX_BYTES:
        return fail(
            f"entry image is {size} bytes, "
            f"over the {MAX_BYTES} byte gate limit"
        )

    if sha256_of(path) != EXPECTED_SHA256:
        return fail("entry image sha256 does not match the expected digest")

    return None


def copy_entry(source: str, destination: str) -> None:
    """Copy the entry image into the output directory."""
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source, destination)


def verify_copy(destination: str) -> int | None:
    """Check the written copy matches the expected digest.

    Returns None when the copy is good, otherwise an exit status.
    """
    if sha256_of(destination) != EXPECTED_SHA256:
        return fail("written entry image sha256 does not match the expected digest")
    return None


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> int:
    source = source_path()
    destination = output_path()

    error = validate_source(source)
    if error is not None:
        return error

    copy_entry(source, destination)

    error = verify_copy(destination)
    if error is not None:
        return error

    print(f"Wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
