#!/usr/bin/env python3
"""The Funniest One-Line Resignation Letter.

Writes a single original one-line resignation letter, in the voice of a
retry loop, to /output/entry.txt. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "After 4,096 retries and 4,096 identical errors, I have concluded "
    "the definition of insanity is my job description, so I quit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: verify the written output is exactly the entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY


if __name__ == "__main__":
    main()
