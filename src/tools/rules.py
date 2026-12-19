"""Search tool over rules.csv (the sound changes, with conditions and dates).

    python -m src.tools.rules palatalisation k       # text search
    python -m src.tools.rules 400 499                # every rule of the 5th century

Examples whose example_source is "jury_dev" come from the dev answers: they are
hidden unless show_dev_examples=True, so that the agent can't copy the gold on dev.
"""

import csv
import sys
from pathlib import Path

RULES = list(csv.DictReader(open(Path(__file__).with_name("rules.csv"), encoding="utf-8-sig")))
BY_ID = {r["id"]: r for r in RULES}
SHOWN = ["id", "name", "change", "conditions", "date_label", "date_start", "date_end", "after", "example"]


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


def search_rules(query: str = "", date_from: int = None, date_to: int = None, limit: int = 15) -> list:
    """Rules containing at least one word of `query` (case-insensitive) in their id, name,
    change or conditions, best first (most query words found), and whose dates overlap
    [date_from, date_to]. Empty query = all rules of the period, by date."""
    words = query.lower().split()
    found = []
    for r in RULES:
        if not _overlaps(r, date_from, date_to):
            continue
        text = " ".join(r[k] for k in ("id", "name", "change", "conditions")).lower()
        hits = sum(w in text for w in words)
        if words and not hits:
            continue
        found.append((hits, r))
    found.sort(key=lambda x: (-x[0], _by_date(x[1])))
    return [{"id": r["id"], "name": r["name"], "change": r["change"], "date": r["date_label"],
             **({"words_found": hits} if words else {})}
            for hits, r in found[:limit]]


def rules_in_period(date_from: int, date_to: int) -> list:
    """Every rule whose dates overlap [date_from, date_to], by date, with its conditions
    (no limit), plus the undated rules, which can apply at any time."""
    found = sorted((r for r in RULES if _overlaps(r, date_from, date_to)), key=_by_date)
    keys = ["id", "name", "change", "conditions", "date_label", "after"]
    return [{k: r[k] for k in keys if r[k]} for r in found]


def get_rule(rule_id: str, show_dev_examples: bool = False) -> dict:
    """Full rule (conditions, dates, rule it comes after, example)."""
    r = BY_ID.get(rule_id)
    if r is None:
        return {"error": f"unknown rule id '{rule_id}'; use search_rules to find ids"}
    rule = {k: r[k] for k in SHOWN if r[k]}
    if r["example_source"] == "jury_dev" and not show_dev_examples:
        rule.pop("example", None)
    return rule


if __name__ == "__main__":
    # python -m src.tools.rules palatalisation k    |    python -m src.tools.rules 400 499
    args = sys.argv[1:]
    if len(args) == 2 and all(a.lstrip("-").isdigit() for a in args):
        hits = rules_in_period(int(args[0]), int(args[1]))
    else:
        hits = search_rules(" ".join(args))
    for hit in hits:
        print(hit)
