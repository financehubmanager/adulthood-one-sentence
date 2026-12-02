#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry (program/v1).

Writes a single one-sentence product review of being an adult to
/output/entry.txt. Deterministic, Python 3.13 stdlib only: no network,
no clock, no randomness, no environment reads.

Gate (RULES.txt, sealed scorer): the output file must be UTF-8, 1-160
characters, and not whitespace-only, or the entry scores Valid 0 and
is never judged. This module enforces that gate itself before writing:
`validate_entry` rejects text that is empty/whitespace-only, longer
than 160 characters, over the 25-word budget, or not a single line, so
a future edit to the sentence cannot silently produce an invalid entry.
"""

import os

# The sentence is assembled from three beats so each structural part
# stays visible and editable on its own: the store-review marker, the
# Sunday-evening scene, and the punchline twist. Joined with single
# spaces; the result is one line with no trailing newline.
_REVIEW_MARKER = "One star:"
_SCENE = (
    "Sunday 6 p.m., the laundry's done, the week's planned, "
    "and dread still arrives on time,"
)
_PUNCHLINE = "unlike my paycheck."

ENTRY = " ".join((_REVIEW_MARKER, _SCENE, _PUNCHLINE))

MAX_CHARS = 160
MAX_WORDS = 25


def validate_entry(text: str) -> str:
    """Enforce the bounty gate on `text` before it is written.

    Raises ValueError when the text is empty or whitespace-only, longer
    than MAX_CHARS characters, over the MAX_WORDS word budget, or spans
    more than one line. Returns `text` unchanged so callers can chain it.
    """
    if not text or text.isspace():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate"
        )
    if len(text.split()) > MAX_WORDS:
        raise ValueError(
            f"entry is {len(text.split())} words, over the "
            f"{MAX_WORDS}-word budget"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
