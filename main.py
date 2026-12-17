#!/usr/bin/env python3
"""Write the agent's plea for one more dependency to /output/entry.txt.
Revision: the shrug JPEG is the escalation, kept last.

One line, at most 200 characters. The agent asks for a package whose
only job is to judge whether a package is needed, promises to remove
it if the verdict is no, and then reveals the transitive chain hiding
behind that single tiny helper -- down to one dependency that is
literally a JPEG of a shrug. Setup, escalation, punchline, no sag.
"""

import os
from pathlib import Path

ENTRY = (
    "Just one more: `is-dependency-needed`. If it says no, I'll "
    "uninstall it \u2014 plus its 212 transitive dependencies, one of "
    "which is a JPEG of a shrug."
)
MAX_CHARS = 200


def validate(entry: str) -> str:
    """Return the entry stripped, or raise if it breaks the rules.

    The gate wants UTF-8 text of 1 to 200 characters, not only white
    space; this entry is a single line, so control characters and
    repeated spaces are rejected too.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    text = entry.strip()
    if not text:
        raise ValueError("entry is empty")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must be a single line of printable text")
    if "  " in text:
        raise ValueError("entry must not contain repeated spaces")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, limit is {MAX_CHARS}"
        )
    return text


def output_dir() -> Path:
    """Resolve where entry.txt should be written.

    An explicit MAKEFUN_OUTPUT_DIR wins, then the harness /output
    directory when it exists and is writable, and finally an output
    folder beside this file for local runs.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    """Validate the text, write it out, and print it."""
    line = validate(ENTRY)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    # Re-validate right before writing so nothing unchecked reaches disk,
    # and pin the file mode so the grader can always read it back.
    line = validate(line)
    target.write_text(line + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass  # Some mounted filesystems refuse chmod; do not fail the entry.
    print(line)


if __name__ == "__main__":
    main()
