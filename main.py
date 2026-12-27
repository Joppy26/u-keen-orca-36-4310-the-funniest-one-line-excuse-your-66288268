#!/usr/bin/env python3
"""Write the one-line coffee-machine excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "My grounds for delay: even I need coffee before I can make coffee, "
    "and Monday beat me to it."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
