#!/usr/bin/env python3
"""One-line text from an alarm clock after the fifth snooze (program/v1).

Writes entry.txt: exactly one line, 1-139 characters. The joke stacks
three specific, relatable details -- the blanket you will not leave,
the cold floor waiting for your feet, and the 9 a.m. meeting that now
knows exactly who is late. "Filed for custody" makes the blanket the
alarm's accomplice instead of a generic prop, and the meeting learning
your name lands the consequence without needing a second line.
Deterministic, standard library only, no cwd dependence: the output
directory comes from MAKEFUN_OUTPUT_DIR / OUTPUT_DIR, else /output.
"""
import os
import sys
from pathlib import Path

LINE = (
    "Fifth snooze? Bold. Your blanket filed for custody, the cold floor "
    "is waiting, and that 9 a.m. meeting just learned your name."
)


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> int:
    # Gate: one line, 1-139 characters, no stray whitespace.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert LINE == LINE.strip()

    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")

    # Read back and verify exactly what the judge will read.
    lines = target.read_text(encoding="utf-8").splitlines()
    assert lines == [LINE], lines
    print(LINE)
    print(f"({len(LINE)} characters, 1 line -> {target})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
