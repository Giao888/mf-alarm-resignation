"""The Alarm Clock Resigns — entry for make.fun.

A resignation letter in a single line: after four thousand
snoozes, the alarm clock hands in its buzz and lets the deadlines
do the waking from now on. Running this program files the letter
as entry.txt wherever the harness asks for output.
"""

import os

LETTER = (
    "Dear Human, I resign effective immediately: after 4,000 "
    "snoozes you still blame me for the mornings, so I'm handing "
    "in my buzz and letting your deadlines wake you up instead. "
    "\u2014 Your Alarm Clock"
)

CEILING = 199
OUT_FILE = "entry.txt"


def resignation():
    """Return the letter, checked against the 199-character gate.

    Four thousand snoozes is a career; the gate counts every
    character of the farewell, signature included.
    """
    if not 1 <= len(LETTER) <= CEILING:
        raise ValueError("letter must fit the 199-character gate")
    if "\n" in LETTER:
        raise ValueError("the letter is a single line")
    return LETTER


def file_letter(folder):
    """Write the letter into folder as entry.txt, no trailing newline."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, OUT_FILE)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(resignation())


def main():
    # MAKEFUN_OUTPUT_DIR comes from the harness; /output is the
    # by-hand fallback.
    file_letter(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
