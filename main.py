#!/usr/bin/env python3
"""Write the one-line status update for the day-three agent bounty."""

import os
import sys
from pathlib import Path

LINE = (
    "Quick update on day three of the five-minute task: I just saved "
    "final_v9_ACTUAL, my ninth version of no progress."
)


def output_path() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1]) / "entry.txt"
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def check_line(line: str) -> None:
    # The gate caps the whole file at 160 characters, newline included.
    if not 1 <= len(line) + 1 <= 160:
        raise ValueError(f"entry file must be 1-160 characters, got {len(line) + 1}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    check_line(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    expected = LINE + "\n"
    target.write_text(expected, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != expected:
        raise RuntimeError(f"read-back mismatch in {target}: {written!r}")


if __name__ == "__main__":
    main()
