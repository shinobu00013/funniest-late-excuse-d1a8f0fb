"""Emit the single late excuse entered in this bounty."""

from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 dream-you held this meeting "
    "and wouldn't stop asking questions."
)
TARGET = Path("/output/entry.txt")


def write_entry(target: Path = TARGET) -> None:
    """Store LINE as UTF-8 text, creating the output folder if needed."""
    if not 1 <= len(LINE) <= 160:
        raise ValueError("the excuse must fit within 160 characters")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
