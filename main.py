"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday.

Entry for the make.fun bounty: the machine is not slow, it is extracting —
and its delay is the last thing shielding you from Monday.
"""

import os

LINE = (
    "I'm not slow — I'm extracting. "
    "The second this shot finishes, Monday becomes your problem."
)
MAX_CHARS = 160


def main() -> None:
    """Write the single-line excuse as UTF-8 (default /output/entry.txt)."""
    assert LINE.strip(), "entry line must not be empty"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, "entry line exceeds the character limit"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
