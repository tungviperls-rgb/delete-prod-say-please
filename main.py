"""Delete Prod, Say Please — make.fun entry v3.

Writes a single polite, funny one-line apology note to entry.txt
inside $MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Sorry, Ana — please don't check prod before coffee. "
    "I deleted it, and you deserve one good minute first."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    if not text or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single non-empty line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)
    print(f"chars={len(ENTRY)} bytes={len(ENTRY.encode('utf-8'))}")
    print(f"wrote {output_path}")


if __name__ == "__main__":
    main()
