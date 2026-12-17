"""Cron Job Confessions entry: one excuse, at most 140 characters."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, my $40 monthly invoice reminder fired every minute; "
    "Acme paid all 43,200 copies and now legally owns us."
)
CHARACTER_LIMIT = 140


def checked_excuse():
    text = EXCUSE.strip()
    if not 1 <= len(text) <= CHARACTER_LIMIT:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in text or "\t" in text:
        raise ValueError("entry must stay on one line")
    return text


def main():
    output_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_folder.mkdir(parents=True, exist_ok=True)
    target = output_folder / "entry.txt"
    target.write_text(checked_excuse(), encoding="utf-8")


if __name__ == "__main__":
    main()
