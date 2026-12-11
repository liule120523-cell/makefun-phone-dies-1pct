"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single 140-characters-or-less joke, in the voice of the phone
itself, about the moment it dies at 1% battery.

The line follows the pattern behind the winning one-liners on similar
make.fun bounties (leaderboard titles/snippets of The Printer Excuse Open
and The One-Sentence Dev Horror Story, plus this bounty's judge brief):
a personified object with agency, a concrete number and detail, and an
ironic twist ending. Here: the phone stretches 1% for six hours while its
owner begs it, the charger and the wall socket, then dies one letter
short of the most important message — the hurried goodbye text the
judge brief names, warm and self-recognising rather than mocking.
"""

import os
from pathlib import Path

MAX_CHARS = 140

LINE = (
    "You begged me, the charger, the wall socket — "
    "I stretched 1% for six hours, then died one letter short of 'I love you too.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "entry must be 1 to 140 characters"
    assert "\n" not in LINE, "entry must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
