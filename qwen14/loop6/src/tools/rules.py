"""The sound changes of rules.csv, with their conditions and dates.

    python -m src.tools.rules 400 499                # every rule of the 5th century
"""

import csv
import sys
from pathlib import Path

RULES = list(csv.DictReader(open(Path(__file__).with_name("rules.csv"), encoding="utf-8-sig")))
BY_ID = {r["id"]: r for r in RULES}


def _year(s):
    try:
        return int(s)
    except (TypeError, ValueError):
        return None


def _overlaps(r, date_from, date_to) -> bool:
    start, end = _year(r["date_start"]), _year(r["date_end"])
    if date_from is not None and end is not None and end < date_from:
        return False
    if date_to is not None and start is not None and start > date_to:
        return False
    return True


def _by_date(r):
    start = _year(r["date_start"])
    return (start is None, start or 0)


def rules_in_period(date_from: int, date_to: int) -> list:
    """Every rule whose dates overlap [date_from, date_to], by date, with its conditions
    (no limit), plus the undated rules, which can apply at any time."""
    found = sorted((r for r in RULES if _overlaps(r, date_from, date_to)), key=_by_date)
    keys = ["id", "name", "change", "conditions", "date_label", "after"]
    return [{k: r[k] for k in keys if r[k]} for r in found]


if __name__ == "__main__":
    # python -m src.tools.rules 400 499
    args = sys.argv[1:]
    if len(args) != 2:
        sys.exit("usage: python -m src.tools.rules <year from> <year to>")
    for hit in rules_in_period(int(args[0]), int(args[1])):
        print(hit)

