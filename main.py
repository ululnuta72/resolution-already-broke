#!/usr/bin/env python3
"""Write one funny line about a New Year's resolution already broken."""

import os
from pathlib import Path

LINE = (
    "I resolved to stop eating in bed; four minutes into the new year, "
    "I apologized to a croissant for crumbs on the sheets."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single line without tabs")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if not line.isascii():
        raise ValueError("line must be ASCII only")
    # isascii() still allows control characters (\x00, \x07, \x1b, ...);
    # only printable ASCII (space through "~") may reach the output file.
    bad = [c for c in line if not " " <= c <= "~"]
    if bad:
        raise ValueError(
            f"line must be printable ASCII only, found {bad[0]!r} "
            f"(U+{ord(bad[0]):04X})"
        )


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
