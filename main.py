"""Writes the coffee machine's one-line excuse to /output/entry.txt.

Picked from 35 variants judged pairwise on the published criteria:
the machine's own Monday excuse, deadpan appliance humour, machine
voice throughout, tight wording, and freshness (Friday's grounds and
revenge, not a stock 'I need coffee too' joke).
"""

import os

LINE = "You left me all weekend sitting in Friday's grounds. I'm not slow — I'm making you sit with what you did."


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
