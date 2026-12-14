"""The Honest Excuse — revision candidate (local only, not submitted).

Rule 0: the entrypoint WRITES the graded output file itself
(/output/entry.txt, chmod 0644) — never print-only.
"""

LINE = (
    "Honestly, I opened the document 14 times, typed the title, "
    "changed the font twice, added a date, and closed it feeling "
    "strangely productive each time; the title is excellent, the "
    "date is correct, and everything underneath is still a blank "
    "page judging me."
)


def main():
    import os

    assert 1 <= len(LINE) <= 280 and "\n" not in LINE, "bad line"
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print("wrote %d chars to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
