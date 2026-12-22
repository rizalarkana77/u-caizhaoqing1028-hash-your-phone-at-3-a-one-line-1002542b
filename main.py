"""A phone at 3% dictating its last wishes.

Finisher pass, 22 Dec 2026. The dying phone still spends its
last percent on three beats in one breath: love for the
charger, a confession that the 2 a.m. texts to your ex were
really it, and the screenshot-as-will punchline to close.
First person, instantly clear, no setup needed -- the comedy
is that a battery warning turns into a deathbed scene.

What this pass rebuilds is the guarding around the line: each
beat is checked by name and in order before writing, the file
is staged and renamed into place atomically, and the result is
read back byte-exact, so the entry the judges see is exactly
the entry that was validated.
"""

import os
import sys

LIMIT = 140

LINE = (
    "I'm at 3%: tell my charger I loved it, tell your ex the 2 a.m. "
    "texts were me, and screenshot this - I'm the will now."
)


# The last-wishes structure, in delivery order: the battery
# reading that sets the scene, the charger farewell, the 2 a.m.
# confession, and the will punchline. The punchline only works
# last, so order is validated, not just presence.
BEATS = ("I'm at 3%", "tell my charger I loved it",
         "2 a.m. texts were me", "I'm the will now")


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if text != text.strip():
        raise ValueError("no leading or trailing whitespace")
    position = -1
    for beat in BEATS:
        found = text.find(beat)
        if found < 0:
            raise ValueError(f"missing last-wish beat: {beat!r}")
        if found < position:
            raise ValueError(f"last-wish beat out of order: {beat!r}")
        position = found
    return text


def write_entry(line, folder):
    """Stage entry.txt, rename it into place, read it back.

    A phone at 3% does not get a second attempt, and neither
    does this write: the staging file plus atomic rename means
    entry.txt only ever appears complete, and the byte-exact
    read-back proves the apostrophes survived encoding intact
    before success is reported.
    """
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    staging = path + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.replace(staging, path)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != line + "\n":
            raise ValueError("entry.txt read-back mismatch")
    return path


def main():
    line = validate(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = write_entry(line, folder)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
