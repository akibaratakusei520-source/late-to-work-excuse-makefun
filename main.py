#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to work."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my alarm and I are in a toxic relationship: "
    "it screams, I hit snooze, and today it finally filed for divorce and left."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, "excuse must fit on one short line"
    assert "\n" not in EXCUSE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
