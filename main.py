"""A resignation letter, filed by the alarm clock itself.

After thousands of snoozes the clock stops arguing, hands in
its buzz, and leaves the waking-up to the deadlines. Running
this module writes that one-line letter to entry.txt.
"""

import os
from pathlib import Path

RESIGNATION = "Dear Human, I resign effective immediately: after 4,000 snoozes you still blame me for the mornings, so I'm handing in my buzz and letting your deadlines wake you up instead. — Your Alarm Clock"
MAX_CHARS = 199


class ResignationLetter:
    """Holds the letter text and knows how to file it."""

    def __init__(self, text: str) -> None:
        self.text = text

    def file_it(self, folder: Path) -> Path:
        """Write the letter to entry.txt inside *folder* (no trailing newline)."""
        assert len(self.text) <= MAX_CHARS, "letter exceeds 199 characters"
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / "entry.txt"
        target.write_text(self.text, encoding="utf-8")
        return target


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    letter = ResignationLetter(RESIGNATION)
    letter.file_it(out_dir)


if __name__ == "__main__":
    main()
