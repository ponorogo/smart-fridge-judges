#!/usr/bin/env python3
"""Smart-fridge group-chat line for the make.fun bounty.

Writes one sentence to entry.txt in $MAKEFUN_OUTPUT_DIR (default /output):
the message the fridge sends the family group chat after the fourth
2 AM door opening.
"""

import os
from pathlib import Path

LINE = (
    "Fourth 2 AM visit: he just drank straight from the milk carton again — "
    "the clean glasses have unionized."
)


def validate(line: str) -> None:
    """Fail loudly rather than submit an entry the gate would reject."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line is {len(line)} characters, cap is 180")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-empty sentence")
    if "2 AM" not in line or "fourth" not in line.lower():
        raise ValueError("line must keep the fourth-opening 2 AM premise")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
