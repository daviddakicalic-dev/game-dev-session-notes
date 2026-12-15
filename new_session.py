#!/usr/bin/env python3
"""Create a dated Markdown development-session note without overwriting files."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
import re


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", default=date.today().isoformat(), help="note date in YYYY-MM-DD format (default: today)")
    parser.add_argument("--title", default="Game development session", help="short heading for the note")
    parser.add_argument("--notes-dir", type=Path, default=Path(__file__).parent / "notes", help="folder where notes are created")
    args = parser.parse_args()
    try:
        note_date = date.fromisoformat(args.date)
    except ValueError:
        parser.error("--date must be a real date in YYYY-MM-DD format")
    if not args.title.strip():
        parser.error("--title cannot be empty")

    safe_title = re.sub(r"[^a-z0-9]+", "-", args.title.lower()).strip("-")[:48] or "session"
    destination = args.notes_dir / f"{note_date.isoformat()}-{safe_title}.md"
    destination.parent.mkdir(parents=True, exist_ok=True)
    content = f"""# {args.title.strip()} — {note_date.isoformat()}

## Goal

What do I want to finish in this session?

## Changes made

-

## Decisions

-

## Blockers or questions

- None

## Next step

- [ ]
"""
    try:
        with destination.open("x", encoding="utf-8", newline="\n") as note:
            note.write(content)
    except FileExistsError:
        print(f"Note already exists; left it unchanged: {destination}")
        return 1
    print(f"Created: {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
