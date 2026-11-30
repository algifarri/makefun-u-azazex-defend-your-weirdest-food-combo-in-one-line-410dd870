#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single defense line for a strange food combination to
/output/entry.txt. Deterministic, standard library only, no input,
no network.
"""

import os

LINE = (
    "Vanilla ice cream drowned in olive oil and flaky salt isn't a "
    "mistake: cold cream, peppery fat, and a salty crunch were always "
    "meant to share one spoon."
)


def main() -> None:
    # Gate: the entry must be 1-199 characters of UTF-8 text, one line.
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Self-check: what the grader reads back must be exactly this line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    main()
