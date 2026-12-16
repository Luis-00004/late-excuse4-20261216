#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — Luis's entry.

Mechanism: waiting-room politeness. The speaker was actually on time —
just at the wrong link. Rather than interrupt or admit the mistake, they
sat politely in the wrong waiting room for 20 minutes, muted and nodding
along, precisely so nobody would think they were late. The politeness
meant to protect their punctual image is what made them late: the more
courteously they waited in the wrong place, the later they became to the
right one.

Writes the single entry line plus a trailing newline, UTF-8, to
/output/entry.txt (override with the OUTPUT environment variable).
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — I sat in the wrong waiting room for 20 minutes, "
    "muted and nodding, so nobody would think I was late."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 characters, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    data = (LINE + "\n").encode("utf-8")
    data.decode("utf-8")  # round-trip: output is valid UTF-8
    out = Path(os.environ.get("OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)


if __name__ == "__main__":
    main()
