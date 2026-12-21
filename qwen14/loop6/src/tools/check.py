"""check_step: checks ONE step written by the model, without applying any rule.

    python -m src.tools.check "[kantáre]" "[k̮antáre]" palat_ka      # quick test

Three checks:
  1. notation   brackets, no IPA symbol, no space or arrow, exactly one stressed vowel
  2. diff       what changed between the two forms, unit by unit (a unit = a letter with
                its diacritics); the form must change, and in one place only (two places
                is only a warning: some rules change several sounds at once)
  3. rule       what disappeared must appear on the left of the rule's `change` field and
                what appeared on its right (e.g. "k + a > k̮": k removed, k̮ added). This is
                text matching on the `change` field: the rule's CONDITIONS (free syllable,
                tonic, initial...) are not checked.

Returns {"ok": bool, "problems": [...], "warnings": [...], "diff": "..."}; ok is false
when there is at least one problem.
"""

import difflib
import sys
import unicodedata

from ..convert import IPA_ONLY
from ..evaluation import _has_brackets, _parse_units, _strip_brackets
from .rules import BY_ID

VOWEL_BASES = set("aeiouüœ")   # Bourciez vowels (y and w are glides: consonants here)
EMPTY = {"Ø", "ø", "∅", "0"}   # "nothing" on one side of a rule


# ---------- forms -> units ----------

def _units(form: str) -> list:
    units, _ = _parse_units(_strip_brackets(form))
    return units


def _key(u) -> str:
    """The sound without stress or length: what a rule's `change` field talks about."""
    return unicodedata.normalize("NFC", u.base + "".join(sorted(u.other_diacritics)))


def _show(u) -> str:
    """The unit as written, with stress and length, for the messages."""
    marks = "".join(sorted(u.other_diacritics))
    marks += {"long": "̄", "short": "̆"}.get(u.quantity, "")
    marks += "́" if u.has_acute else ""
    return unicodedata.normalize("NFC", u.base + marks)


def _text(units) -> str:
    return "".join(_show(u) for u in units) or "Ø"


# ---------- 1. notation ----------

def check_notation(form: str) -> list:
    problems = []
    if not _has_brackets(form):
        problems.append(f"{form}: put the form between square brackets")
    inner = _strip_brackets(form)
    for bad, msg in ((" ", "space"), ("→", "arrow"), (">", "arrow"), ("-", "hyphen"), (".", "syllable dot")):
        if bad in inner:
            problems.append(f"{form}: {msg} inside the form (write one whole form)")
    ipa = sorted({c for c in unicodedata.normalize("NFD", inner) if c in IPA_ONLY})
    if ipa:
        problems.append(f"{form}: IPA symbols {' '.join(ipa)} (use Bourciez)")
    stressed = sum(u.has_acute for u in _units(form))
    if stressed != 1:
        problems.append(f"{form}: {stressed} stressed vowels (mark exactly one with an acute accent)")
    return problems


# ---------- 2. diff ----------

def diff_units(before: list, after: list) -> list:
    """The changed places: [(removed units, added units)], from difflib on whole units."""
    matcher = difflib.SequenceMatcher(a=[_show(u) for u in before], b=[_show(u) for u in after],
                                      autojunk=False)
    return [(before[i1:i2], after[j1:j2])
            for op, i1, i2, j1, j2 in matcher.get_opcodes() if op != "equal"]


# ---------- 3. rule ----------

def _rule_stages(change: str) -> list:
    """'a + n/m > ã ; p > b (Ier s.)' -> [[{'a','n','m'}, {'ã'}], [{'p'}, {'b'}]]:
    for each alternative (split on ';'), the sounds of each stage (split on '>')."""
    alternatives = []
    for alt in change.split(";"):
        depth, clean = 0, ""
        for c in alt:                          # drop comments in parentheses
            depth += c == "("
            if depth == 0:
                clean += c
            depth -= c == ")" and depth > 0
        stages = []
        for stage in clean.split(">"):
            stage = stage.replace("+", " ").replace("/", " ").replace(",", " ")
            sounds = set()
            for token in stage.split():
                if token in EMPTY:
                    continue
                sounds |= {_key(u) for u in _units(token)}
            stages.append(sounds)
        if len(stages) >= 2:
            alternatives.append(stages)
    return alternatives


def _matches(key: str, sounds: set) -> bool:
    base = unicodedata.normalize("NFD", key)[0]
    return (key in sounds
            or ("V" in sounds and base in VOWEL_BASES)
            or ("C" in sounds and base not in VOWEL_BASES)
            or ("Ṽ" in sounds and base in VOWEL_BASES and "̃" in key))


MARK_NAMES = {"̥": "ring below", "̃": "tilde (nasal)", "̮": "breve below", "̣": "dot below",
              "̨": "ogonek", "̄": "macron (long)", "̆": "breve (short)", "́": "acute (stress)",
              "̈": "diaeresis", "̯": "inverted breve below", "̜": "half-ring below", "̇": "dot above",
              "̌": "caron", "͜": "tie bar"}


def _marks(u) -> set:
    return set(unicodedata.normalize("NFD", _show(u))[1:])


def _mark_names(marks) -> str:
    return ", ".join(MARK_NAMES.get(m, f"'{m}'") for m in sorted(marks))


def describe_place(removed: list, added: list) -> list:
    """One line per changed sound, in plain words: '`r` → `r̥`: you added a ring below to `r`'."""
    if len(removed) != len(added):
        return [f"`{_text(removed)}` → `{_text(added)}`"
                + (": deleted" if not added else ": inserted" if not removed else "")]
    lines = []
    for r, a in zip(removed, added):
        line = f"`{_show(r)}` → `{_show(a)}`"
        if r.base == a.base:
            plus, minus = _marks(a) - _marks(r), _marks(r) - _marks(a)
            what = []
            if plus:
                what.append(f"you added {_mark_names(plus)}")
            if minus:
                what.append(f"you removed {_mark_names(minus)}")
            line += ": only the marks changed: " + " and ".join(what)
        lines.append(line)
    return lines


def _in_form(before: list, after: list) -> str:
    """The whole form with each changed part shown as (old→new)."""
    matcher = difflib.SequenceMatcher(a=[_show(u) for u in before], b=[_show(u) for u in after],
                                      autojunk=False)
    out = ""
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        out += _text(before[i1:i2]) if op == "equal" else f"({_text(before[i1:i2])}→{_text(after[j1:j2])})"
    return f"[{out.replace('Ø', '') if out != 'Ø' else ''}]"


def check_rule(rule_id: str, removed: list, added: list) -> str:
    """'' if the change agrees with the rule's `change` field, else the problem."""
    rule = BY_ID.get(rule_id)
    if rule is None:
        return f"unknown rule id '{rule_id}' (use the ids given by rules_in_period)"
    gone, new = [_key(u) for u in removed], [_key(u) for u in added]
    if not gone and not new:
        return ""  # only stress or length changed: nothing to compare with the rule
    alternatives = _rule_stages(rule["change"])
    for stages in alternatives:
        for i in range(len(stages)):
            for j in range(i + 1, len(stages)):  # a > b > c: a > b, b > c and a > c are all fine
                if all(_matches(k, stages[i]) for k in gone) and all(_matches(k, stages[j]) for k in new):
                    return ""
    lefts = [s for st in alternatives for s in st[:-1]]
    rights = [s for st in alternatives for s in st[1:]]
    bad_gone = [k for k in gone if not any(_matches(k, s) for s in lefts)]
    bad_new = [k for k in new if not any(_matches(k, s) for s in rights)]
    why = []
    if bad_gone:
        why.append(f"this rule does not change {', '.join(f'`{k}`' for k in bad_gone)}")
    if bad_new:
        why.append(f"this rule does not produce {', '.join(f'`{k}`' for k in bad_new)}")
    if not why:
        why.append("your change does not match its left and right sides together")
    return (f"rule {rule_id} only allows: {rule['change']}. In your step, {'; '.join(why)}. "
            f"Either fix the form, or this rule does not apply here (pick another rule).")


# ---------- the tool ----------

def check_step(previous_form: str, new_form: str, rule_id: str = "") -> dict:
    problems = check_notation(new_form)
    warnings = []
    places = diff_units(_units(previous_form), _units(new_form))
    before, after = _units(previous_form), _units(new_form)
    diff = (f"{_in_form(before, after)}: "
            + "; ".join(line for r, a in places for line in describe_place(r, a))) if places else "no change"
    if not places:
        problems.append("the form did not change: this is not a step")
    elif len(places) > 2:
        problems.append(f"{len(places)} separate changes in one step: write one step per change")
    elif len(places) == 2:
        warnings.append("2 separate changes: fine only if the rule changes both places at once")
    if rule_id and places:
        removed = [u for r, _ in places for u in r]
        added = [u for _, a in places for u in a]
        problem = check_rule(rule_id, removed, added)
        if problem:
            problems.append(problem)
    return {"ok": not problems, "problems": problems, "warnings": warnings, "diff": diff}


if __name__ == "__main__":
    import json
    print(json.dumps(check_step(*sys.argv[1:4]), ensure_ascii=False, indent=2))

