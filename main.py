#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — entry program.

Writes the plant's single text message to /output/entry.txt.
Standard library only; nothing is read from outside the repo.
"""

from pathlib import Path

LINE = "A week. My leaves are doing that crunchy thing. If I die, the funeral is in this pot. You're invited."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate: one line, 1-140 chars, at most 20 words. Fail loudly here
    # rather than shipping a line the scorer would refuse.
    assert 1 <= len(LINE) <= 140 and len(LINE.split()) <= 20
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
