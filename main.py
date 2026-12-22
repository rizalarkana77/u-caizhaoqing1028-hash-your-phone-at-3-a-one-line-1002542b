"""A phone at 3% dictating its last wishes.

Three beats in one breath: love for the charger, a confession about
the 2 a.m. texts, and the screenshot-as-will punchline at the end.
First person, instantly clear, no setup needed.
"""

import os
import sys

LIMIT = 140

LINE = (
    "I'm at 3%: tell my charger I loved it, tell your ex the 2 a.m. "
    "texts were me, and screenshot this - I'm the will now."
)


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    return text


def main():
    line = validate(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
