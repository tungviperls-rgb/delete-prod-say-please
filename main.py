#!/usr/bin/env python3
"""Write the make.fun entry line to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, Linh \u2014 prod is gone as of 11:42; please file this sticky "
    "note under Tables \u2014 it's the only one left."
)


def main() -> None:
    if not ENTRY or ENTRY != ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single non-empty line")
    if len(ENTRY) > 200:
        raise ValueError("ENTRY must be at most 200 characters")
    payload = (ENTRY + "\n").encode("utf-8")
    if len(payload) - 1 > 200:
        raise ValueError("ENTRY must be at most 200 UTF-8 bytes")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # Write bytes explicitly so the newline is never translated.
    output_path.write_bytes(payload)
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
