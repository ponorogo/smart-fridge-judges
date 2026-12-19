#!/usr/bin/env python3
"""Write the one-line smart-fridge entry to /output/entry.txt."""

import os

ENTRY = (
    "Fourth opening at 2 AM: the cheesecake isn't hiding "
    "from you, it's in witness protection."
)


def main() -> None:
    # Gate: one UTF-8 sentence, 1-180 characters; keep it <=140 bytes.
    assert ENTRY.strip() and "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) <= 140
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.replace(tmp, out)


if __name__ == "__main__":
    main()
