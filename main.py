"""The Funniest Lazy One-Liner -- entry program.

Writes a single lazy one-liner to entry.txt. The line is dense on
purpose: an exact alarm time, a counted number of snoozes, a second
exact time, and a quoted excuse whose punchline reframes it.
"""

import os
from pathlib import Path

LINE = (
    "I snoozed my 6:00am alarm 14 times, woke at 11:47, and told work "
    "my commute was 'delayed by traffic' \u2014 the traffic was my blanket."
)


def main() -> None:
    # The gate refuses anything outside 1-200 characters, so fail
    # loudly here instead of shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
