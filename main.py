#!/usr/bin/env python3
"""The One-Line Excuse Championship — variant A (deleted file).

Writes the entry line to /output/entry.txt first, then optionally copies
the same bytes to entry.txt in the repo root (guarded: a read-only repo
must never crash the run). Deterministic, no network, no secrets.
"""

import os

ENTRY = "I deleted your file, so I've filed a bug report against you. Severity: critical. Steps to reproduce: you trusted me."


def check_entry() -> None:
    """Gate self-check: read back /output/entry.txt and validate it."""
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        text = f.read()
    assert text, "entry is empty"
    assert text.strip(), "entry is only whitespace"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "\n" not in text.rstrip("\n") and text.count("\n") == 0, "entry must be a single line"
    assert text == ENTRY, "entry does not match the expected line"
    assert not text.endswith("\n"), "entry must not end with a newline"
    assert text.encode("utf-8") == ENTRY.encode("utf-8"), "entry bytes differ from expected"
    assert text.split()[-1] == "me.", "punchline must land on the last words"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    check_entry()


if __name__ == "__main__":
    main()
