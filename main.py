"""The GPS Has No Idea Where You Are -- make.fun entry.

Writes the competition's one-line entry to /output/entry.txt.
The line is a single joke in the voice of a GPS unit speaking to a
driver who is completely lost: calm, chirpy, confident, and wrong.
"""

import os

ENTRY = (
    "Recalculating... and honestly, I'm just guessing too now -- "
    "but turn left at the cow, and we'll pretend this was the scenic "
    "route all along."
)

MAX_CHARS = 200


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
