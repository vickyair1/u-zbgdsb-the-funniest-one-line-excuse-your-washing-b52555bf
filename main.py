#!/usr/bin/env python3
"""Write the washing machine's one-line excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Fourteen years of coins rattling in my drum, a lint filter "
    "you've never cleaned, and you want the striped sock back? "
    "Consider it back pay."
)


def main() -> None:
    data = ENTRY.encode("utf-8")
    if len(data) != 138 or b"\n" in data:
        raise ValueError(f"entry must be exactly 138 bytes with no newline, got {len(data)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
