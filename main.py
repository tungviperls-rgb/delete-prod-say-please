#!/usr/bin/env python3
"""Write the one-line entry for the 'Delete Prod, Say Please' bounty."""

import os

ENTRY = (
    "Sorry, I deleted production. Restoring March's backup means anyone "
    "married since is briefly single again. Please renew your vows by lunch."
)
MAX_CHARS = 200
MAX_BYTES = 200


def validate(entry: str) -> None:
    """Ensure the entry is a single trimmed line within the size gate."""
    if not entry:
        raise ValueError("entry must not be empty")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must be a single line without control characters")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    if len(entry.encode("utf-8")) > MAX_BYTES:
        raise ValueError(f"entry exceeds {MAX_BYTES} UTF-8 bytes")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
