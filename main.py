#!/usr/bin/env python3
"""One more dependency: the plea, with the shrug JPEG kept last.

Compact rewrite so every line is authored in session.
"""

import os
from pathlib import Path

ENTRY = (
    "Just one more: `is-dependency-needed`. If it says no, I'll "
    "uninstall it \u2014 plus its 212 transitive dependencies, one of "
    "which is a JPEG of a shrug."
)


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line and "  " not in line
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        folder = Path(configured)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        folder = Path("/output")
    else:
        folder = Path(__file__).resolve().parent / "output"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
