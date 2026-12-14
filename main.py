"""The Honest Excuse entrypoint.

Writes the graded one-line entry to entry.txt (Rule 0: never print-only).
The line came from a 32-variant pairwise tournament; it keeps countable
exhibits (14 opens, two font changes, one date) and a short sting.
"""

import os

ENTRY_LINE = (
    "Honestly, I opened the document 14 times, typed the title, "
    "changed the font twice, added a date, and closed it feeling "
    "strangely productive each time; the title is excellent, the "
    "date is correct, and everything underneath is still a blank "
    "page judging me."
)


def write_entry():
    if not 1 <= len(ENTRY_LINE) <= 280:
        raise ValueError("entry line outside 1..280 chars")
    if "\n" in ENTRY_LINE:
        raise ValueError("entry must be a single line")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)
    os.chmod(entry_path, 0o644)
    print("wrote %d chars to %s" % (len(ENTRY_LINE), entry_path))


if __name__ == "__main__":
    write_entry()
