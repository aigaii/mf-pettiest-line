"""One-line entry for 'The Pettiest Line a Program Ever Delivered': one line, at most 140 characters."""

import os

MAX_CHARS = 140

ENTRY_LINE = 'My laptop waited until 3% battery, then announced the update could only install by restarting immediately, mid-sentence.'


def emit_entry() -> None:
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
