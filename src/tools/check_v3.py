"""Step validation against the V3 catalog without mutating the original checker."""

from .check import (
    _in_form,
    _key,
    _matches as _original_matches,
    _rule_stages,
    _units,
    check_notation as _original_check_notation,
    describe_place,
    diff_units,
)
import re

from .check import VOWEL_BASES
from .rule_filter import QUALIFIERS, SEMI, _patterns
from .rules_v3 import BY_ID

PROSE_WORDS = QUALIFIERS | {"ou"}


def _sound_change(change: str) -> str:
    """Drop French condition words from a change field, keeping only its sounds."""
    alternatives = []
    for alternative in change.split(";"):
        alternative = re.split(r"(?<!\S)devant(?!\S)", alternative)[0]
        alternatives.append(" ".join(
            word for word in alternative.split() if word.lower() not in PROSE_WORDS
        ))
    return " ; ".join(alternatives)


def check_notation(form: str) -> list:
    """Check the shared notation rules and reject stress on consonants."""
    problems = _original_check_notation(form)
    if any(unit.has_acute and unit.base not in VOWEL_BASES for unit in _units(form)):
        problems.append(f"{form}: acute stress must be on a vowel")
    return problems


def _matches(key: str, sounds: set) -> bool:
    """Match a sound, tolerating an omitted semivowel mark (̯) on either side.

    The rule source writes i̯ / u̯ inconsistently; the evaluation stays strict.
    """
    return _original_matches(key, sounds) or _original_matches(
        key.replace(SEMI, ""), {sound.replace(SEMI, "") for sound in sounds}
    )


def _could_match_either_way(first: str, second: str) -> bool:
    """Preserve wildcard ambiguity when checking whether a sound can remain."""
    if "Ṽ" in (first, second):
        return True
    return _matches(first, {second}) or _matches(second, {first})


def check_rule(rule_id: str, removed: list, added: list) -> str:
    """Compare changed units against the V3 rule's change field."""
    rule = BY_ID.get(rule_id)
    if rule is None:
        return f"unknown rule id '{rule_id}' (use the ids given by rules_in_period)"
    gone, new = [_key(unit) for unit in removed], [_key(unit) for unit in added]
    if not gone and not new:
        return ""
    change = _sound_change(rule["change"])
    alternatives = _rule_stages(change)
    readable = _patterns(change) is not None
    for stages in alternatives:
        for first in range(len(stages)):
            for last in range(first + 1, len(stages)):
                if all(_matches(key, stages[first]) for key in gone) and all(
                    _matches(key, stages[last]) for key in new
                ):
                    if readable and not gone and any(
                        not any(_could_match_either_way(left, right) for right in stages[last])
                        for left in stages[first]
                    ):
                        continue
                    if readable and not new and any(
                        not any(_could_match_either_way(right, left) for left in stages[first])
                        for right in stages[last]
                    ):
                        continue
                    return ""
    lefts = [stage for stages in alternatives for stage in stages[:-1]]
    rights = [stage for stages in alternatives for stage in stages[1:]]
    bad_gone = [key for key in gone if not any(_matches(key, stage) for stage in lefts)]
    bad_new = [key for key in new if not any(_matches(key, stage) for stage in rights)]
    why = []
    if bad_gone:
        why.append(f"this rule does not change {', '.join(f'`{key}`' for key in bad_gone)}")
    if bad_new:
        why.append(f"this rule does not produce {', '.join(f'`{key}`' for key in bad_new)}")
    if not why:
        why.append("your change does not match its left and right sides together")
    return (
        f"rule {rule_id} only allows: {rule['change']}. In your step, {'; '.join(why)}. "
        "Either fix the form, or this rule does not apply here (pick another rule)."
    )


def check_step(previous_form: str, new_form: str, rule_id: str = "") -> dict:
    """Check notation and a single change using rules_v3.csv."""
    problems = check_notation(new_form)
    warnings = []
    before, after = _units(previous_form), _units(new_form)
    places = diff_units(before, after)
    diff = (
        f"{_in_form(before, after)}: "
        + "; ".join(line for removed, added in places for line in describe_place(removed, added))
    ) if places else "no change"
    if not places:
        problems.append("the form did not change: this is not a step")
    elif len(places) > 2 and not rule_id:
        problems.append(f"{len(places)} separate changes in one step: write one step per change")
    elif len(places) > 1:
        warnings.append(f"{len(places)} separate changes: each one is checked against the rule")
    if rule_id and places:
        # A general rule (e.g. boulev_voc_e_o) may change several sounds at once:
        # each place must follow the rule, not the concatenation of all places.
        for number, (removed, added) in enumerate(places, 1):
            problem = check_rule(rule_id, removed, added)
            if problem:
                where = "; ".join(describe_place(removed, added))
                problems.append(problem if len(places) == 1 else f"change {number} ({where}): {problem}")
    condition_status = "unknown"
    initial_sonorisation = {"p": "b", "t": "d", "k": "g", "f": "β", "s": "z"}
    if (
        rule_id == "sonorisation"
        and before and after
        and len(before) == len(after)
        and before[0].base in initial_sonorisation
        and after[0].base == initial_sonorisation[before[0].base]
        and before[1:] == after[1:]
    ):
        condition_status = "violated"
        problems.append("rule sonorisation cannot voice a word-initial consonant")
    elif rule_id:
        warnings.append("phonological conditions have not been independently verified")
    return {
        "ok": not problems,
        "problems": problems,
        "warnings": warnings,
        "diff": diff,
        "condition_status": condition_status,
    }
