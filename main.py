#!/usr/bin/env python3
"""The Alarm Clock Believed It — make.fun entry.

Writes one line of comedy to /output/entry.txt: an excuse so plausible,
so ridiculous, that an alarm clock would accept it and go quiet.

The joke: an alarm clock knows only time, schedules and the snooze
button. It has no calendar and no window, so when its owner tells it
"it's Sunday", it has no way to check — and it trusts its owner
completely. The premise is the clock's own logic; the turn is the
clock's blind faith.
"""

import os

ENTRY = "I told the alarm it was Sunday. It has no calendar, no windows, and complete faith in me."

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """The gate: UTF-8 text of 1 to 140 characters, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be empty or only whitespace")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} chars, got {len(stripped)}")
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    stripped.encode("utf-8")  # raises if not valid UTF-8 text
    return stripped


def write_entry(text: str, path: str = OUTPUT_PATH) -> str:
    """Validate, write, and read back the entry; return what was written."""
    valid = validate(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(valid + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == valid + "\n", "read-back mismatch"
    return written


def main() -> None:
    written = write_entry(ENTRY)
    print(f"Wrote {len(written.rstrip(chr(10)))} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
