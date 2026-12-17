"""Pillow alibi entry: jealous of the phone, innocent of the lateness."""

import os
from pathlib import Path

ENTRY = (
    "I didn't make you late; I held your dreams hostage because "
    "you keep abandoning me for a glowing rectangle."
)
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> str:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    return ENTRY


if __name__ == "__main__":
    print(write_entry())
