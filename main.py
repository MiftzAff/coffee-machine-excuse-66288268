"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday.

Entry for the make.fun bounty: the machine is not slow, it is extracting —
and its delay is the last thing shielding you from Monday. The joke pairs a
barista's precision ("extracting", not dawdling) with that extraction-shield
twist: the slow shot is framed as protection, so finishing it hands Monday
back to you. Output is exactly that one line (plus a trailing newline),
written as UTF-8 to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

LINE = (
    "I'm not slow — I'm extracting. "
    "The second this shot finishes, Monday becomes your problem."
)
MAX_CHARS = 160
DEFAULT_OUTPUT_DIR = Path("/output")
OUTPUT_FILENAME = "entry.txt"


# The printed line stays a single sentence on purpose: it is the whole
# entry, so any extractor that lifts one sentence still gets it intact.
def validated_line() -> str:
    """Return LINE after checking it is one non-empty line within the cap."""
    line = LINE.strip()
    assert line, "entry line must not be empty"
    assert "\n" not in line, "entry must be one line"
    assert len(line) <= MAX_CHARS, "entry line exceeds the character limit"
    return line


def main() -> None:
    """Write the single-line excuse as UTF-8 (default /output/entry.txt)."""
    line = validated_line()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_FILENAME
    with output_path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


# Running the module writes that single line, unchanged, to the
# output file under MAKEFUN_OUTPUT_DIR.
if __name__ == "__main__":
    main()
