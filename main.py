#!/usr/bin/env python3
"""Publish the bundled rain-laundry image to the output directory.

The artwork ships as ``entry.png`` beside this script. Running the
program copies those exact bytes to ``/output/entry.png`` so the
result is deterministic and byte-identical to the bundled asset.
Only the Python standard library is used, and no network access
is needed.
"""

import os
from pathlib import Path

# Name of the artwork asset bundled beside this script.
ASSET_FILENAME = "entry.png"

# The competition expects the finished image at this fixed location.
DESTINATION_DIR = Path("/output")
DESTINATION_IMAGE = DESTINATION_DIR / ASSET_FILENAME

# World-readable, owner-writable: the required mode for the output file.
OUTPUT_FILE_MODE = 0o644


def bundled_asset_path() -> Path:
    """Return the path of the PNG shipped next to this script.

    Resolving relative to ``__file__`` (rather than the current
    working directory) keeps the program correct no matter where
    it is launched from.
    """
    return Path(__file__).resolve().parent / ASSET_FILENAME


def load_bundled_image() -> bytes:
    """Read the bundled artwork exactly as stored, byte for byte."""
    return bundled_asset_path().read_bytes()


def publish_image(image_bytes: bytes) -> None:
    """Write ``image_bytes`` to /output/entry.png with mode 0o644."""
    # Create the output directory if it does not exist yet. Its own
    # permissions are deliberately left untouched; only the mode
    # of the file we create is set.
    os.makedirs(DESTINATION_DIR, exist_ok=True)

    DESTINATION_IMAGE.write_bytes(image_bytes)
    os.chmod(DESTINATION_IMAGE, OUTPUT_FILE_MODE)


def main() -> None:
    """Load the bundled PNG and publish it to the output directory."""
    publish_image(load_bundled_image())


if __name__ == "__main__":
    main()
