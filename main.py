#!/usr/bin/env python3
"""Santa's funniest excuse for the wrong gift: one line, first person,
a named mechanism (the reindeer union cap), one concrete number
(2.4 billion names), and a warm pair of socks to end on."""

import os
from pathlib import Path

LINE = (
    "Sorry about the socks: the reindeer union capped my list at "
    "2.4 billion names, your 'drone' autocorrected to 'darning kit,' "
    "and honestly, you look warm in them."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
