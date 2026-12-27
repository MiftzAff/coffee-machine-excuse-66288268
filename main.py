"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday.

Entry for the make.fun bounty: the coffee machine explains that its
Monday slowness is not slowness at all, but a reckoning for Friday.
"""

import os

LINE = (
    "You left me all weekend sitting in Friday's grounds. "
    "I'm not slow — I'm making you sit with what you did."
)
MAX_CHARS = 160
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    """Write the single-line excuse to /output/entry.txt as UTF-8."""
    assert LINE.strip(), "entry line must not be empty"
    assert len(LINE) <= MAX_CHARS, "entry line exceeds the character limit"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
