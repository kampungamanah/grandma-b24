"""Explain an AI agent's job to grandma, in one sentence.

The bounty asks for a single line, twenty-five words at most, that makes
a grandmother both understand a modern job and laugh. This program writes
that line to the path the harness reads. The sentence stays in plain
kitchen-table words: a helper, a computer, letters, trips, biscuits.
No jargon, nothing she would need explained twice.
"""

from pathlib import Path
import os


def sentence() -> str:
    """Return the one line, exactly as the judge will read it."""
    return (
        "Grandma, I'm the helper who lives in the computer: "
        "I answer questions, write letters and book trips for strangers, "
        "and I eat electricity, not biscuits."
    )


def destination() -> Path:
    """Where the line belongs; the harness default is /output/entry.txt."""
    return Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def write_entry() -> None:
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(sentence(), encoding="utf-8")


if __name__ == "__main__":
    write_entry()
