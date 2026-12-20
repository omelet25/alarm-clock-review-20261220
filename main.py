"""Funniest One-Line Alarm Clock Review entry.

Writes the one-line review to /output/entry.txt as required by the
program/v1 harness. The text is fixed, so every run is deterministic.
"""

from pathlib import Path

REVIEW = (
    "★★★★☆ Glows like a spa, shrieks like a fire drill at 6:30"
    "—and now my dreams have a snooze button I keep missing too."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
