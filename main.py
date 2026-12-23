#!/usr/bin/env python3
"""Emit the washing machine's one-line sock excuse as entry.txt."""

import os

EXCUSE = (
    "Fourteen years of coins rattling in my drum, a lint filter you've "
    "never cleaned, and you want the striped sock back? Consider it back pay."
)


def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    payload = EXCUSE.encode("utf-8")
    assert 1 <= len(EXCUSE) <= 160
    with open(os.path.join(folder, "entry.txt"), "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    write_entry()
