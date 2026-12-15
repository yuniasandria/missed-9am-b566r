#!/usr/bin/env python3
import os
from pathlib import Path

LINE = "I joined the 9 AM call at 9:00 \u2014 a different one with the same title \u2014 and stayed 10 minutes, too polite to leave."


def target_path():
    """Resolve the output file from ENTRY_OUT, defaulting to /output."""
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        p = Path(entry_out).expanduser()
        if p.is_dir() or entry_out.endswith(("/", os.sep)):
            return p / "entry.txt"
        return p
    return Path("/output/entry.txt")


def main():
    out = target_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
