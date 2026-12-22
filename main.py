"""One line from the mosquito that found you at 3 a.m.

Writes a single line (at most 100 characters) to entry.txt in
MAKEFUN_OUTPUT_DIR, falling back to /output. The line names the time,
the place in the room, and the bite spot, in the mosquito's own voice.
"""

import os

LINE = (
    "3:07 a.m., on your phone charger, "
    "I bit the ankle dangling off the bed. Rent's due."
)


def checked_line(line):
    """Validate the entry against the gate and the brief; return it."""
    assert 1 <= len(line) <= 100, "line must be 1-100 characters"
    assert "\n" not in line and "\r" not in line, "one line only"
    assert line.strip() == line and line.strip(), "no padding, not blank"
    assert "3:07 a.m." in line, "must name the time"
    assert "charger" in line, "must name the place in the room"
    assert "ankle" in line, "must name the bite spot"
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(checked_line(LINE))


if __name__ == "__main__":
    main()
