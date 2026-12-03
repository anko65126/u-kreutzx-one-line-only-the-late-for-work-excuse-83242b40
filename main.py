"""One Line Only: The Late-for-Work Excuse Contest.

One line, said straight-faced at the office door. The excuse is a
toaster that unionised overnight and held breakfast hostage until I
negotiated: 40 minutes and one apology, and the toast was cold.
"""

import sys
from pathlib import Path

LINE = "My toaster unionised overnight and held my breakfast hostage until I negotiated, which took 40 minutes and one apology."

DESTINATION = Path("/output/entry.txt")


def check_text(text):
    """The gate: 1 to 120 characters, not blank, exactly one line."""
    body = text.strip()
    if not body:
        raise ValueError("entry must not be blank")
    if not 1 <= len(body) <= 120:
        raise ValueError("entry is %d chars, gate allows 1-120" % len(body))
    if "\n" in body:
        raise ValueError("entry must be exactly one line")
    return body


def main(where):
    body = check_text(LINE)
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_text(body + "\n", encoding="utf-8")
    if where.read_text(encoding="utf-8") != body + "\n":
        raise ValueError("round trip mismatch: file does not hold the line")
    print("wrote %s (%d chars)" % (where, len(body)))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINATION)
