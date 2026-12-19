"""The V3 rule catalog, kept separate from the original rules.csv."""

import csv
import hashlib
import io
from pathlib import Path

from .check import _units
from .rule_filter import _ends, _patterns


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


# Rules that only the origin of their sound separates from another rule: each one
# needs the rule that made that sound, named in its `after` column, to have been applied.
# - k̮ > t̮: dental_ke (k̮ < k + e, i) and dental_ka (k̮ < k + a);
# - u̯ of vocalised ł (XIe s.) against ǫ of latin au̯ (Ve s.): ǫ́u̯ > ú (fous) or ẹ́u̯ (peu).
NEEDS_ORIGIN = frozenset({
    "dental_ke", "dental_ka",
    "au_l_o", "o_l_u", "iu_l_i", "eau_transition", "au_u_coalesc",
})


def origin_applied(rule_id: str, used: set[str]) -> bool:
    """False only when a rule told apart by its origin comes before that origin."""
    return rule_id not in NEEDS_ORIGIN or BY_ID[rule_id]["after"] in used


def order_chosen(rule_ids: list[str]) -> list[str]:
    """Order a century's chosen rules by start date, then after the rule each one follows.

    Ties keep the classifier's order: a rule moves only behind an earlier date
    or behind the chosen rule named in its `after` column.
    """
    remaining = sorted(rule_ids, key=lambda rule_id: _year(BY_ID[rule_id]["date_start"]) or 0)
    ordered: list[str] = []
    while remaining:
        ready = next((rule_id for rule_id in remaining if BY_ID[rule_id]["after"] not in remaining),
                     remaining[0])
        ordered.append(ready)
        remaining.remove(ready)
    return ordered


def can_apply(rule_id: str, form: str) -> bool:
    """Keep a rule unless its sounds are certainly absent from the form.

    Unreadable changes are kept, so an unknown notation never hides a rule.
    """
    patterns = _patterns(BY_ID[rule_id]["change"])
    if patterns is None:
        return True
    units = _units(form)
    return any(_ends(units, index, pattern) for pattern in patterns for index in range(len(units)))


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
