#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile — one-line entry writer (v2).

Revision from v1: added the specific evidence image ("one slice of
cheese like evidence") and replaced the soft "he is nice" ending with
the dating-profile punchline landing on the last word: "trainable".
"""
import os
from pathlib import Path

ENTRY = (
    "I beep when he leaves me open too long, and he apologizes to me out loud, "
    "holding one slice of cheese like evidence. Swipe right: he's trainable."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-200 gate")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
