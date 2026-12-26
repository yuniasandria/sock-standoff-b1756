#!/usr/bin/env python3
"""Copy standoff.jpg to the output path."""

import os
from pathlib import Path


def main():
    script_dir = Path(__file__).resolve().parent
    image_path = script_dir / "standoff.jpg"

    image_bytes = image_path.read_bytes()

    assert image_bytes[:2] == b"\xff\xd8", "CHECK FAILED: image must start with JPEG magic bytes"
    assert len(image_bytes) <= 1048576, "CHECK FAILED: image size exceeds 1 MiB"

    output_path = os.environ.get("ENTRY_OUT", "/output/entry.png")
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(image_bytes)


if __name__ == "__main__":
    main()
