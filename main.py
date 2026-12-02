#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Entry program for make.fun's "The Alarm Clock's Funniest Excuse"
bounty. Running it writes exactly one line to /output/entry.txt:
the excuse an alarm clock gives its owner for letting them sleep in.

The line is fixed and deterministic, written with no trailing newline,
so the file holds exactly the excuse and nothing else. It is 1-100
characters of plain UTF-8 text, as the bounty gate requires.

The joke is a self-referential twist: the clock itself overslept,
because even an alarm clock needs an alarm for its alarm. It is spoken
in the clock's own first-person voice, it dodges the tired snooze-button
cliche entirely, and the punch lands on the very last word.

Run:  python3 main.py
"""

import os

# The excuse, in the clock's own voice: it overslept just like its
# owner did, because nobody ever set an alarm for the alarm clock.
# The setup is ordinary (oversleeping) and the punchline is the last
# word: the alarm itself needed an alarm. 62 characters, one line,
# no trailing newline, well inside the 100-character gate.
ALARM_CONFESSION = (
    "I overslept too \u2014 turns out I also need an alarm for my alarm."
)

DESTINATION = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 100


def build_excuse() -> str:
    """Return the clock's excuse, exactly as it should be filed."""
    return ALARM_CONFESSION


def check_excuse(text: str) -> None:
    """Enforce the bounty gate: one line, 1-100 characters, no padding."""
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "excuse must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    if text != text.strip():
        raise ValueError("excuse must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")


def file_excuse(text: str, path: str = DESTINATION) -> None:
    """Write the excuse to path with no trailing newline."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main() -> None:
    """Validate the excuse, then file it to /output/entry.txt."""
    excuse = build_excuse()
    check_excuse(excuse)
    file_excuse(excuse)


if __name__ == "__main__":
    main()
