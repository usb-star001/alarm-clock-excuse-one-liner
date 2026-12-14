"""Alarm-clock excuse entry for make.fun program/v1.

Writes one funny line (at most 200 characters) to /output/entry.txt:
the excuse the alarm clock gave for not waking its owner, in the
clock's own voice. Deterministic: every run writes identical bytes.
"""

import os

# Two deadpan sentences beat one long clause: setup, beat, verdict.
# "I wake no one" widens the joke, "paperwork" adds the bureaucratic
# dread, and 92 bytes helps the fewer-bytes tie-break.
LINE = (
    "My snooze button filed for workers' comp. Legally, I wake "
    "no one until the paperwork clears."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
