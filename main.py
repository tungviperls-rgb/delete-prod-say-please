#!/usr/bin/env python3
"""Delete Prod, Say Please — entry v5.

Writes one polite, funny line left after accidentally deleting the
production database to entry.txt in $MAKEFUN_OUTPUT_DIR (fallback /output).
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Sorry, Rosa \u2014 I deleted prod at 10:31; please don't refresh "
    "the tab with our 1,904 orders open. Right now, that tab is the company."
)
MAX_CHARS = 200
MAX_BYTES = 200


def validate(text: str) -> None:
    if not text or text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one trimmed, non-empty line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, limit is {MAX_CHARS}")
    size = len(text.encode("utf-8"))
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} UTF-8 bytes, limit is {MAX_BYTES}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
