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
import difflib
import re

from .check import VOWEL_BASES, _show
from .rule_filter import QUALIFIERS, SEMI, _ends, _patterns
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


# A rule is used once per word, so a chain (á > ẹ́ > íę̯) starts from its first stage:
# an ẹ́ of another origin is not Bartsch. These chains may start later, because another
# rule can leave a word at one of their middle stages.
CHAINS_MAY_START_LATER = frozenset({
    "labiales_impl",    # f from a devoiced final v (assourd) falls before a consonant
    "oe_final_amuis",   # final e̥ kept when e_central_oe was not applied
    "ue_oe",            # XIIe ǘœ̣ then XIIIe œ̣́ (L p.34-35): the later stage stays reachable
})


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
    later = rule_id in CHAINS_MAY_START_LATER
    for stages in alternatives:
        for first in range(len(stages) if later else 1):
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
    lefts = [stage for stages in alternatives for stage in (stages[:-1] if later else stages[:1])]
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


def _indexed_places(before: list, after: list) -> list[tuple[int, int]]:
    """Start and stop indices in `before` of each changed place."""
    matcher = difflib.SequenceMatcher(
        a=[_show(unit) for unit in before], b=[_show(unit) for unit in after], autojunk=False
    )
    return [(first, stop) for op, first, stop, _, _ in matcher.get_opcodes() if op != "equal"]


def _nuclei(units: list) -> list[int]:
    return [index for index, unit in enumerate(units) if unit.base in VOWEL_BASES]


def _before(units: list, index: int):
    return units[index - 1] if index > 0 else None


def _after(units: list, index: int):
    return units[index + 1] if index + 1 < len(units) else None


def _sonorisation(units: list, index: int) -> bool:
    previous, following = _before(units, index), _after(units, index)
    if previous is None:
        return False
    if previous.base in VOWEL_BASES and following is not None:
        if following.base in VOWEL_BASES:
            return True
        after_r = _after(units, index + 1)
        if following.base == "r" and after_r is not None and after_r.base in VOWEL_BASES:
            return True
    return previous.base == "y"  # affriquée après yod de transition


def _syncope_pen(units: list, index: int) -> bool:
    nuclei = _nuclei(units)
    return (len(nuclei) >= 3 and units[index].base in VOWEL_BASES
            and not units[index].has_acute and index == nuclei[-2])


def _syncope_pret(units: list, index: int) -> bool:
    nuclei = _nuclei(units)
    tonic = [position for position in nuclei if units[position].has_acute]
    if not tonic or units[index].base not in VOWEL_BASES or units[index].has_acute:
        return False
    return index in nuclei and nuclei.index(index) >= 1 and index < tonic[0]


def _amuis_fin(units: list, index: int) -> bool:
    nuclei = _nuclei(units)
    return (bool(nuclei) and index == nuclei[-1] and units[index].base in VOWEL_BASES
            and units[index].base != "a")


def _palat_ka(units: list, index: int) -> bool:
    if units[index].base != "k":
        return False
    following, previous = _after(units, index), _before(units, index)
    if following is None or following.base != "a":
        return False
    return previous is None or previous.base not in VOWEL_BASES


def _nasal_a(units: list, index: int) -> bool:
    following = _after(units, index)
    return (units[index].base == "a" and following is not None
            and following.base in ("n", "m"))


PALATAL_MARKS = {"̮", "̦"}   # k̮, t̮, l̮, n̮… (Bourciez) and l̦, n̦ (Léonard)
OCCLUSIVES = set("pbtdkg")


def _is_vowel(unit) -> bool:
    return unit is not None and unit.base in VOWEL_BASES


CHUINTANT_MARKS = {"̌", "̧"}  # š, ž and ç arrive decomposed: s/z/c + caron or cedilla


def _is_palatal(unit) -> bool:
    return unit is not None and (
        bool(PALATAL_MARKS & set(unit.other_diacritics)) or unit.base == "y"
        or (unit.base in "szc" and bool(CHUINTANT_MARKS & set(unit.other_diacritics)))
        or (unit.base == "i" and SEMI in unit.other_diacritics)
    )


def _assourd(units: list, index: int) -> bool:
    # Final: no vowel follows (a final cluster such as -ds is still final).
    return not _is_vowel(units[index]) and not any(_is_vowel(u) for u in units[index + 1:])


def _s_preconson(units: list, index: int) -> bool:
    following = _after(units, index)
    return units[index].base == "s" and following is not None and not _is_vowel(following)


def _t_final_apres_v(units: list, index: int) -> bool:
    return (units[index].base in ("t", "θ") and index == len(units) - 1
            and _is_vowel(_before(units, index)))


def _a_init_palat(units: list, index: int) -> bool:
    nuclei = _nuclei(units)
    unit = units[index]
    if unit.base != "a" or unit.has_acute or not nuclei or index != nuclei[0]:
        return False
    if not _is_palatal(_before(units, index)):
        return False
    first, second = _after(units, index), _after(units, index + 1)
    entrave = (first is not None and second is not None and not _is_vowel(first)
               and not _is_vowel(second)
               and not (first.base in OCCLUSIVES and second.base in "rl"))
    return not entrave


def _tonic(units: list, index: int) -> bool:
    return _is_vowel(units[index]) and units[index].has_acute


def _spir_g_ei(units: list, index: int) -> bool:
    following = _after(units, index)
    return (units[index].base == "g" and _is_vowel(_before(units, index))
            and following is not None and following.base in "ei")


def _palat_ge_forte(units: list, index: int) -> bool:
    following = _after(units, index)
    return (units[index].base == "g" and not _is_vowel(_before(units, index))
            and following is not None and following.base in "ei")


def _kl_gl_interv(units: list, index: int) -> bool:
    following = _after(units, index)
    return (units[index].base in "kg" and _is_vowel(_before(units, index))
            and following is not None and following.base == "l")


def _nasal_i_u(units: list, index: int) -> bool:
    following = _after(units, index)
    return (units[index].base in "iu" and following is not None
            and following.base in ("n", "m"))


def _kw_forte(units: list, index: int) -> bool:
    # The labial appendix (w or u̯) is what disappears: kw > k, gw > g in strong position.
    unit, velar = units[index], _before(units, index)
    labial = unit.base == "w" or (unit.base == "u" and SEMI in unit.other_diacritics)
    return (labial and velar is not None and velar.base in "kg"
            and not _is_vowel(_before(units, index - 1)))


def _hiatus_y_w(units: list, index: int) -> bool:
    return units[index].base in "ieu" and _is_vowel(_after(units, index))


def _y_init(units: list, index: int) -> bool:
    # Initial y, or yy after a consonant (dy forte); after a vowel, yy is dy_gy's.
    if units[index].base != "y":
        return False
    start = index
    while start > 0 and units[start - 1].base == "y":
        start -= 1
    return not _is_vowel(_before(units, start))


def _palat_ng_ei(units: list, index: int) -> bool:
    unit, following = units[index], _after(units, index)
    if unit.base == "n":
        return (following is not None and following.base in "kg"
                and (beyond := _after(units, index + 1)) is not None and beyond.base in "ei")
    previous = _before(units, index)
    return (unit.base in "kg" and previous is not None and previous.base == "n"
            and following is not None and following.base in "ei")


def _init_o_u(units: list, index: int) -> bool:
    nuclei = _nuclei(units)
    unit = units[index]
    return (unit.base == "o" and not unit.has_acute and bool(nuclei) and index == nuclei[0]
            and any(units[later].has_acute for later in nuclei[1:]))


def _consonif(units: list, index: int) -> bool:
    # The changed i, u or ü is the atonic member of a diphthong: a vowel stands next to it.
    unit = units[index]
    return (unit.base in "iu" and not unit.has_acute
            and (_is_vowel(_before(units, index)) or _is_vowel(_after(units, index))))


def _u_long_palat(units: list, index: int) -> bool:
    # ū (or u from ū); latin ŭ had already become ọ (IVe-Ve s.).
    unit = units[index]
    return unit.base == "u" and unit.quantity != "short" and SEMI not in unit.other_diacritics


def _loi_position(units: list, index: int) -> bool:
    # Tonic ẹ or œ̣ (or e, œ with no quality mark); never ā́ or an already open vowel.
    unit = units[index]
    return _tonic(units, index) and unit.base in ("e", "œ") and OGONEK not in unit.other_diacritics


def _boulev_quant(units: list, index: int) -> bool:
    # Free tonic not yet long; checked by two consonants other than occlusive + r, l.
    unit = units[index]
    if not _tonic(units, index) or unit.quantity == "long":
        return False
    first, second = _after(units, index), _after(units, index + 1)
    return not (first is not None and second is not None and not _is_vowel(first)
                and not _is_vowel(second) and not (first.base in OCCLUSIVES and second.base in "rl"))


def _velar_l(units: list, index: int) -> bool:
    # l before a consonant; a final l is kept in doubt.
    return units[index].base == "l" and not _is_vowel(_after(units, index))


def _r_final(units: list, index: int) -> bool:
    return units[index].base in "rR" and not any(_is_vowel(unit) for unit in units[index + 1:])


def _is_full_vowel(unit) -> bool:
    return _is_vowel(unit) and SEMI not in unit.other_diacritics


def _t_final_apres_c(units: list, index: int) -> bool:
    # Final t after a consonant or a glide (y, w, i̯, u̯); after a full vowel it is t_final_apres_V.
    return (units[index].base == "t" and index == len(units) - 1
            and index > 0 and not _is_full_vowel(_before(units, index)))


def _amuis_m_final(units: list, index: int) -> bool:
    # Final m of a polysyllable (monosyllables keep it: rem > rien).
    return units[index].base == "m" and index == len(units) - 1 and len(_nuclei(units)) >= 2


def _labiales_impl(units: list, index: int) -> bool:
    # L §2.2.3: p, b, v (and the f they become) before s or t; m before any consonant.
    unit, following = units[index], _after(units, index)
    if following is None or _is_vowel(following):
        return False
    return unit.base in "pbvf" and following.base in "st" or unit.base == "m"


_CONDITION_CHECKS = {
    "labiales_impl": _labiales_impl,
    "loi_position": _loi_position,
    "boulev_quant": _boulev_quant,
    "velar_l": _velar_l,
    "r_final": _r_final,
    "t_final_apres_C": _t_final_apres_c,
    "amuis_m_final": _amuis_m_final,
    "init_o_u": _init_o_u,
    "consonif": _consonif,
    "u_long_palat": _u_long_palat,
    "hiatus_y_w": _hiatus_y_w,
    "y_init": _y_init,
    "palat_ng_ei": _palat_ng_ei,
    "palat_ge_forte": _palat_ge_forte,
    "kl_gl_interv": _kl_gl_interv,
    "nasal_i_u": _nasal_i_u,
    "kw_forte": _kw_forte,
    "sonorisation": _sonorisation,
    "syncope_pen": _syncope_pen,
    "syncope_pret": _syncope_pret,
    "amuis_fin": _amuis_fin,
    "palat_ka": _palat_ka,
    "nasal_a": _nasal_a,
    "assourd": _assourd,
    "s_preconson": _s_preconson,
    "t_final_apres_V": _t_final_apres_v,
    "a_init_palat": _a_init_palat,
    "diph_fr_a": _tonic,
    "spir_g_ei": _spir_g_ei,
}

# Rules that add a sound after their target (á > áę): judge the unit before the insertion.
_INSERT_AFTER_TARGET = {"diph_fr_a"}


def _target_ok(rule_id: str, units: list, start: int, stop: int) -> bool | None:
    """True/False when the changed sound's position is certain, None when not judged."""
    checker = _CONDITION_CHECKS.get(rule_id)
    if checker is None:
        return None
    if start == stop:
        if rule_id not in _INSERT_AFTER_TARGET or start == 0:
            return None
        start -= 1
    return True if any(checker(units, index) for index in range(start, stop)) else False


def _stress_moved(before: list, after: list) -> bool | None:
    """For a stress shift (bascule): False when the same unit keeps the stress."""
    if len(before) != len(after):
        return None
    stressed = [[index for index, unit in enumerate(units) if unit.has_acute] for units in (before, after)]
    return stressed[0] != stressed[1]


def _prothese_added(before: list, after: list) -> bool:
    """For prothese: only ĭ is added, at the start of a word beginning with s + consonant."""
    starts_with_s_c = (len(before) >= 2 and before[0].base == "s"
                       and not before[0].other_diacritics and not _is_vowel(before[1]))
    return (starts_with_s_c and len(after) == len(before) + 1
            and after[0].base == "i" and after[1:] == before)


# Rules judged on the whole step rather than on the changed sound.
def _same_sounds(before: list, after: list) -> bool:
    """For a transposition (yod_bry: bry > ybr): the same sounds, in another order."""
    return sorted(_show(unit) for unit in before) == sorted(_show(unit) for unit in after)


OGONEK = "\u0328"


def _final_consonant_added(before: list, after: list) -> bool:
    """For retab_fin: one consonant added at the end; R never after the closed e of -er."""
    if len(after) != len(before) + 1 or after[:-1] != before or _is_vowel(after[-1]):
        return False
    last = before[-1] if before else None
    after_closed_e = last is not None and last.base == "e" and OGONEK not in last.other_diacritics
    return not (after_closed_e and after[-1].base in "rR")


_FORM_CHECKS = {"bascule": _stress_moved, "prothese": _prothese_added, "yod_bry": _same_sounds,
                "retab_fin": _final_consonant_added}


def target_sounds(rule_id: str, change: str, form: str) -> list[int]:
    """Indices of the sounds a rule may change in the form, to tell the writer beforehand.

    From the position check when the rule has one; otherwise from the first stage
    of a one-place change without a generic V or C (m > Ø, ŭ > ọ). Empty when
    the hint would be unsure: contexts (a + n > ã), generic sounds, unreadable text.
    """
    units = _units(form)
    checker = _CONDITION_CHECKS.get(rule_id)
    if checker is not None:
        return [index for index in range(len(units)) if checker(units, index)]
    first_stages = " ; ".join(">".join(alt.split(">")[:2]) for alt in change.split(";") if ">" in alt)
    patterns = _patterns(first_stages) if first_stages else None
    if not patterns or any(len(places) != 1 for places in patterns):
        return []
    if any(unit.base in "VC" for places in patterns for seq in places[0] for unit in seq):
        return []
    found: set[int] = set()
    for places in patterns:
        for seq in places[0]:
            for index in range(len(units)):
                if _ends(units, index, [[seq]]):
                    found.update(range(index, index + len(seq)))
    return sorted(found)


def target_hint(rule_id: str, change: str, form: str) -> str:
    """French line for the writer naming the sounds it may change, or '' when unsure."""
    indices = target_sounds(rule_id, change, form)
    if not indices:
        return ""
    units = _units(form)
    named = ", ".join(f"`{_show(units[index])}` (son {index + 1})" for index in indices)
    return f"Sons que cette règle peut changer dans ce mot : {named}.\n"


def position_possible(rule_id: str, form: str) -> bool:
    """False only when the rule's position check fails on every sound of the form.

    The same test that rejects a written step, so it never hides a rule that
    check_step could accept; rules without a position check are always kept.
    """
    checker = _CONDITION_CHECKS.get(rule_id)
    if checker is None:
        return True
    units = _units(form)
    return any(checker(units, index) for index in range(len(units)))


def _possible_targets(rule_id: str, units: list) -> str:
    """Name the sounds this rule may change in the word, so a retry can aim at them."""
    checker = _CONDITION_CHECKS.get(rule_id)
    if checker is None:
        return ""
    targets = [f"`{_show(unit)}` (sound {index + 1})" for index, unit in enumerate(units)
               if checker(units, index)]
    if not targets:
        return ": no sound of this word meets its position condition"
    return f": here it can only change {', '.join(targets)}"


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
    if rule_id and places:
        statuses = [_target_ok(rule_id, before, start, stop) for start, stop in _indexed_places(before, after)]
        if rule_id in _FORM_CHECKS:
            statuses.append(_FORM_CHECKS[rule_id](before, after))
        if any(status is False for status in statuses):
            condition_status = "violated"
            problems.append(
                f"rule {rule_id} cannot apply to the changed sound in this position"
                + _possible_targets(rule_id, before)
            )
        elif any(status is True for status in statuses):
            condition_status = "ok"
    if rule_id and condition_status == "unknown":
        warnings.append("phonological conditions have not been independently verified")
    return {
        "ok": not problems,
        "problems": problems,
        "warnings": warnings,
        "diff": diff,
        "condition_status": condition_status,
    }
