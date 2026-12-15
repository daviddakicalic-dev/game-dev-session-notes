# Game Dev Session Notes

A tiny Python command-line helper that creates dated Markdown notes for solo game development sessions. It helps capture what changed, decisions, blockers, and the next concrete step while the context is fresh.

## Requirements

Python 3.10 or newer. No third-party packages.

## Usage

```powershell
py new_session.py
py new_session.py --date 2026-12-15 --notes-dir .\notes
py new_session.py --date 2026-12-15 --title "Fishing pass" --notes-dir .\notes
```

The default output folder is `notes/` next to the script. If that date's note already exists, the command stops instead of overwriting it. Use `--notes-dir` to choose where notes belong.

Each note contains prompts for the goal, changes, decisions, blockers, and next step. Edit the Markdown freely in your preferred editor.

## Contributing

Keep the tool dependency-free and the note template useful for projects of different sizes. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

No license has been selected yet. Add one before inviting reuse or accepting contributions.
