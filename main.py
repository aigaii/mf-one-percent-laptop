"""One-percent excuse entry: the laptop speaks, at most 200 characters."""

import os

MAX_CHARS = 200

ENTRY_LINE = (
    "I survived on one percent for an hour while you opened seventeen "
    "more tabs, so this is a resignation, not a battery failure."
)


def emit_entry() -> None:
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
