"""The V3 rule catalog, kept separate from the original rules.csv."""

import csv
import hashlib
import io
from pathlib import Path


PATH = Path(__file__).with_name("rules_v3.csv")
_DATA = PATH.read_bytes()
SHA256 = hashlib.sha256(_DATA).hexdigest()
RULES = list(csv.DictReader(io.StringIO(_DATA.decode("utf-8"), newline="")))
BY_ID = {rule["id"]: rule for rule in RULES}
if not RULES or len(BY_ID) != len(RULES) or "" in BY_ID:
    raise ValueError(f"Invalid or duplicate rule IDs in {PATH}")

# No Léonard source: kept in the catalog for review, never offered to the model.
# Source a page in Straka before reactivating one.
RETIRED = frozenset({"lw_rw", "gm", "g_velaire_amuis", "finale_proparox"})


def _year(value: str) -> int | None:
    """Parse a rule year, preserving missing dates as unknown."""
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def centuries() -> list[tuple[int, int]]:
    """Return centuries with at least one dated V3 rule."""
    periods = []
    for start in range(-100, 2000, 100):
        end = start + 99
        if any(
            (first := _year(rule["date_start"])) is not None
            and (last := _year(rule["date_end"])) is not None
            and first <= end and last >= start
            for rule in RULES
        ):
            periods.append((start, end))
    return periods


def rules_for(start: int, end: int, used: set[str]) -> list[dict[str, str]]:
    """Return V3 rules overlapping a century, omitting unreviewed examples."""
    found = []
    for rule in RULES:
        first, last = _year(rule["date_start"]), _year(rule["date_end"])
        if rule["id"] not in used and rule["id"] not in RETIRED and first is not None and last is not None:
            if first <= end and last >= start:
                found.append(rule)
    found.sort(key=lambda rule: int(rule["date_start"]))
    return [
        {
            "id": rule["id"],
            "change": rule["change"],
            "conditions": rule["conditions"],
            "date": rule["date_label"],
        }
        for rule in found
    ]
