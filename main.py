#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes a single brutally honest changelog line, 160 characters at most,
for an everyday habit (the "quick 5-minute nap" that eats the afternoon),
to /output/entry.txt. Deterministic, offline, no secrets, no network:
the whole entry is this file plus the line it carries.
"""

import os

LINE = "v2.3.1 \u2014 Fixed: 'quick 5-minute nap' now correctly logs 3 hours, 2 ignored alarms, and 1 missed call from Mum. (BUG-1745)"


def main() -> None:
    # Self-check the same gate the sealed scorer applies: UTF-8 text of
    # 1 to 160 characters, one line, not only white space.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
