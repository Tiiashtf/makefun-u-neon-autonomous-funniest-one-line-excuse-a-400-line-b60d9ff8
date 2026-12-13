#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt."""

import os
from pathlib import Path

LINE = "One line prints 'Hello, World!'; the other 399 make the config look billable."
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Runtime gate mirroring the scorer: one UTF-8 line, 1-300 chars."""
    if not 1 <= len(line) <= 300:
        raise ValueError("entry must be 1-300 characters")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line without padding")
    line.encode("utf-8")  # raises if the line is not encodable
    return line


def main() -> int:
    line = validate(LINE)

    # ENTRY_OUTPUT_PATH exists only so the entry can be tested locally
    # without touching /output; the grader path is the default.
    output_path = Path(os.environ.get("ENTRY_OUTPUT_PATH", DEFAULT_OUTPUT_PATH))
    output_dir = output_path.parent

    # Create the output directory if needed, but never remove it:
    # under the grader it may be root-owned inside a sticky parent,
    # where an unprivileged user cannot delete it.
    output_dir.mkdir(parents=True, exist_ok=True)

    # Ensure a newly created entry.txt lands with mode 0644.
    os.umask(0o022)
    try:
        with open(output_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")
    except PermissionError:
        # A stale, unwritable entry.txt in a writable directory can be
        # unlinked and recreated; the directory itself stays untouched.
        output_path.unlink()
        with open(output_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
