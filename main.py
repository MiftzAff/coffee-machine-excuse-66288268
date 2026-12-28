"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow.

The machine refuses the charge outright. It is not slow, it is extracting —
a barista's word, chosen on purpose, because dawdling can be argued
with and extraction cannot. Then the excuse turns: the unfinished
shot is the last thing standing between you and Monday, so the
delay is protection, and the second the shot finishes, Monday
becomes your problem again. That hand-back is the punchline, and
it lands on the final word.

Writes exactly that one line, UTF-8 with a trailing newline, to
entry.txt in the output directory (/output by default, or
$MAKEFUN_OUTPUT_DIR when set). The line stays a single line of at
most 160 characters.
"""

import os
import sys

MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

LINE = (
    "I'm not slow — I'm extracting. "
    "The second this shot finishes, Monday becomes your problem."
)


def validated_line() -> str:
    """Return the excuse after checking caps and both joke beats.

    Beat one is the denial up front; beat two is Monday handed
    back at the end. Both are checked so an edit cannot quietly
    blunt either end of the line.
    """
    line = LINE.strip()
    assert line, "excuse line must not be empty"
    assert "\n" not in line, "excuse must be one line"
    assert len(line) <= MAX_CHARS, "excuse line exceeds the cap"
    assert line.startswith("I'm not slow"), "denial must open the line"
    assert line.endswith("your problem."), "Monday must close the line"
    return line


def output_path() -> str:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR or /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, OUTPUT_FILENAME)


def main() -> int:
    """Write the one-line excuse as UTF-8 and report success."""
    line = validated_line()
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
