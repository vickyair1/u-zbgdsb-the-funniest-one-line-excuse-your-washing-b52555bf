"""The funniest one-line excuse your washing machine could give."""

import os
from pathlib import Path

LINE = (
    "Fourteen years of coins rattling in my drum, a lint filter "
    "you've never cleaned, and you want the striped sock back? "
    "Consider it back pay."
)


def emit() -> Path:
    """Write the one-line entry (no trailing newline) and return its path."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd() / "output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")
    return entry


def main() -> None:
    emit()


if __name__ == "__main__":
    main()
