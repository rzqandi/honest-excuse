"""The excuse given to a boss for missing a deadline, slightly too honest.

Writes the line to /output/entry.txt (created if needed). Rule 0:
the entrypoint must WRITE the graded output file itself, chmod 0644 —
never print-only, or the gate scorer marks it failed.
"""

LINE = (
    "Honestly? I underestimated it by exactly the amount of time I spent "
    "telling people it was nearly done \u2014 three standups, two 'just "
    "polishing it now' messages, and one confident nod in the corridor. "
    "Added up, that's most of the time it would have taken to actually "
    "finish it."
)


def main():
    import os

    assert 1 <= len(LINE) <= 280 and LINE.strip(), "bad line"
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print("wrote %d chars to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
