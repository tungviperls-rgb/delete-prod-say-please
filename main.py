#!/usr/bin/env python3
"""Leave a short, polite note after deleting production."""

import os
import stat
from pathlib import Path

ENTRY = (
    "Sorry — I deleted prod, then finally fixed the printer that's "
    "been broken since March. I know. It doesn't balance out."
)

MAX_LENGTH = 160


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry is {len(entry)} characters, over {MAX_LENGTH}")
    byte_length = len(entry.encode("utf-8"))
    if byte_length > MAX_LENGTH:
        raise ValueError(f"entry is {byte_length} bytes, over {MAX_LENGTH}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
