"""monday-alarm one-liner entry: write the chosen line to entry.txt verbatim."""
import os as _os
from pathlib import Path as _Path

ENTRY_TEXT = 'Monday turned my alarm into a work notification, so I muted it out of instinct and slept through my own meeting.'


def emit_entry():
    target_dir = _Path(_os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit_entry()
