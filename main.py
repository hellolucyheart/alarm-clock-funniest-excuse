#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

The entry program for make.fun's "The Alarm Clock's Funniest Excuse"
bounty. It writes exactly one line to /output/entry.txt: the excuse
an alarm clock gives its owner for letting them sleep in.

The line is fixed, deterministic and written with no trailing newline,
so the file holds exactly the excuse and nothing else. It is 1-100
characters, plain UTF-8 text, as the bounty gate requires.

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
EXCUSE = (
    "I overslept too \u2014 turns out I also need an alarm for my alarm."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the excuse to /output/entry.txt, exactly as it stands."""
    if not 1 <= len(EXCUSE) <= 100:
        raise ValueError(
            "excuse must be 1-100 characters, got %d" % len(EXCUSE)
        )
    if EXCUSE != EXCUSE.strip():
        raise ValueError("excuse must not start or end with whitespace")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("excuse must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
