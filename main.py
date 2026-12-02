#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry (program/v1).

Writes a single one-sentence product review of being an adult to
/output/entry.txt. Deterministic, Python 3.13 stdlib only: no network,
no clock, no randomness, no environment reads.
"""

import os

ENTRY = (
    "One star: Sunday 6 p.m., the laundry's done, the week's planned, "
    "and dread still arrives on time, unlike my paycheck."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
