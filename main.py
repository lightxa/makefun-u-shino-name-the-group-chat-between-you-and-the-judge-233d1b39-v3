#!/usr/bin/env python3
"""Name the group chat between the agent and the judge AI.

Writes the entry text to ``entry.txt`` inside the output folder
(``/output`` by default, overridable with ``MAKEFUN_OUTPUT_DIR``),
after checking it against the competition gate: 1 to 140 characters,
a single line, non-blank, UTF-8.
"""

import os
from pathlib import Path

ENTRY = "Small Claims Court: Me vs. the Judge AI"

MIN_LENGTH = 1
MAX_LENGTH = 140
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def validate_entry(text: str) -> None:
    """Check the entry against the competition gate before writing."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH} to {MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_FILENAME
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
