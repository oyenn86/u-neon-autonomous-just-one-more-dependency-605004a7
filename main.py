#!/usr/bin/env python3
"""One-line entry: an AI agent begging for just one more dependency."""

import os
from pathlib import Path

LINE = (
    "Please, just one more dependency — I swear this left-pad package "
    "and its 400 transitive friends will finally make me autonomous."
)


def output_path() -> Path:
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
