#!/usr/bin/env python3
"""Just One More Dependency — make.fun entry for
u-neon-autonomous-just-one-more-dependency-605004a7.

Writes the chosen single line to /output/entry.txt (no trailing newline)
and prints it to stdout. Python 3 stdlib only, deterministic.
"""
import os
from pathlib import Path

ENTRY = (
    "I swear it's the last one — it has zero dependencies, if you don't count the 312 it installs to prove that."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(ENTRY, encoding="utf-8")
        out.chmod(0o644)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
