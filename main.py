#!/usr/bin/env python3
"""Write a short, polite note left after deleting production."""

import os
import stat

ENTRY = (
    "Dear team, I deleted production at 2:14 a.m. — 2.3 million rows. "
    "Please forgive me; I watered the ficus and left my badge by the kettle."
)
MAX_LENGTH = 160


def validate(entry: str) -> None:
    """Raise ValueError unless entry is one clean line within the limit."""
    if not entry:
        raise ValueError("ENTRY must not be empty")
    if any(character in entry for character in "\n\r\t"):
        raise ValueError("ENTRY must be a single clean line")
    if entry != entry.strip():
        raise ValueError("ENTRY must not have leading or trailing whitespace")
    if "  " in entry:
        raise ValueError("ENTRY must not contain double spaces")
    if len(entry) > MAX_LENGTH:
        raise ValueError("ENTRY exceeds the character limit")
    if len(entry.encode("utf-8")) > MAX_LENGTH:
        raise ValueError("ENTRY exceeds the UTF-8 byte limit")
    # The brief is a polite apology, not just any short line: keep the
    # explicit plea and a finished sentence so a future edit cannot
    # quietly turn the note into a bare incident report.
    if "Please forgive me" not in entry:
        raise ValueError("ENTRY must keep its polite apology")
    if not entry.endswith("."):
        raise ValueError("ENTRY must end with a full stop")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
