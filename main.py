"""One-line entry for the make.fun bounty "The Pettiest Line a Program Ever Delivered" — up to 140 characters."""

import os

MAX_CHARS = 140
ENTRY_LINE = 'My laptop waited until 3% battery, then announced the update could only install by restarting immediately, mid-sentence.'


def emit_entry():
    """Write the entry line to /output/entry.txt with no trailing newline."""
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
