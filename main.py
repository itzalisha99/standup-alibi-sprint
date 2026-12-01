#!/usr/bin/env python3
"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

The entry is a single sentence: a slapstick chase scene instead of the
usual alarm/traffic excuse. The twist lands mid-sentence and the payoff
(one sock) closes it in the same breath.
"""

import os

ENTRY = (
    "I missed standup because my office chair rolled away and I spent "
    "the whole meeting chasing it around the flat in one sock."
)


def validate(text: str) -> None:
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry is {len(text)} chars, must be 1-180")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text.strip():
        raise ValueError("entry must be one line")
    if text.count(".") != 1:
        raise ValueError("entry must be one sentence")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Re-read and verify: the file must hold exactly the validated text.
    with open(os.path.join(out_dir, "entry.txt"), "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry does not match the validated text")


if __name__ == "__main__":
    main()
