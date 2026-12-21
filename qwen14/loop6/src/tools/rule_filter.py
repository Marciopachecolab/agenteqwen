"""can_apply: False only when a rule is impossible for a form because the sounds it changes are
not in it (no model involved). Used to shorten the list of rules shown to the agents.

    python -m src.tools.rule_filter "[kantā́rĕ]"      # the rules kept and removed for a form

It reads the left side of the rule's `change` field: "k + a > k̮" needs a k directly followed
by an a, "ns > s ; nf > f" needs ns or nf, "á > áę" needs a stressed a.
In doubt, the rule is kept:
  - a `change` the code cannot read (a sentence) always passes;
  - length is ignored, and an e or o without a quality mark may stand for ẹ/ę, ọ/ǫ;
  - the rule's conditions (position, syllable, ...) are not looked at: that is the agents' job.
"""

import re
import sys

from .check import EMPTY, VOWEL_BASES, _units
from .rules import BY_ID, RULES

RING, TILDE, BREVE_BELOW, TIE, SEMI = "̥", "̃", "̮", "͜", "̯"
QUALITY = {"̣", "̨"}                       # closed, open
QUALIFIERS = {"finale", "final", "libre", "tonique", "implosif", "implosive", "explosive", "initial", "en", "hiatus"}


# sounds missing from `change` but used in the rule's own example ([bayz̮íẹr] > [bayzíẹr])
ALSO = {"depal": " ; z̮ > z"}


def _patterns(change: str):
    """The sound sequences the rule can start from, each a list of alternatives per place;
    None if a part of `change` cannot be read, or if the rule inserts a sound (Ø > ...)."""
    out = []
    for alt in change.split(";"):
        stages = re.sub(r"\([^)]*\)", " ", alt).split(">")
        if len(stages) < 2:
            return None
        for n, stage in enumerate(stages[:-1]):  # a > b > c can also start from b
            words = [w for w in re.split(r"\s+", re.sub(r"([+/,])", r" \1 ", stage)) if w and w.lower() not in QUALIFIERS]
            sounds = [w for w in words if w not in "+/,"]
            if not sounds or any(w in EMPTY for w in sounds):
                if n == 0:
                    return None
                continue
            if any(len(_units(w)) > 3 or re.search(r"[\d:]", w) for w in sounds):
                return None
            places = []
            for part in " ".join(words).split("+"):
                places.append([_units(x.replace(" ", "")) for x in re.split(r"[/,]", part) if x.strip()])
            out.append(places)
    return out


def _same(want, have) -> bool:
    """Can the sound `want` of a rule be the sound `have` of the form?"""
    w, h = set(want.other_diacritics), set(have.other_diacritics)
    if want.has_acute and not have.has_acute:
        return False
    vowel = have.base in VOWEL_BASES
    if want.base in "VC":
        return (vowel == (want.base == "V")
                and (TILDE not in w or TILDE in h) and (BREVE_BELOW not in w or BREVE_BELOW in h))
    if want.base != have.base or (TIE in h and TIE not in w):
        return False
    missing = w - h - {SEMI}                        # i̯ and i are often written for each other
    if missing & QUALITY and not h & (QUALITY | {RING}):
        missing -= QUALITY                          # plain e: may be ẹ or ę
    return not missing


def _ends(units: list, at: int, places: list) -> bool:
    """Do the places match the form one after the other, from position `at`?"""
    if not places:
        return True
    for seq in places[0]:
        got = units[at:at + len(seq)]
        if len(got) == len(seq) and all(_same(w, h) for w, h in zip(seq, got)):
            if [w.base for w in seq] == ["C", "C"] and got[0].base != got[1].base:
                continue                            # CC is a double consonant
            if _ends(units, at + len(seq), places[1:]):
                return True
    return False


def can_apply(rule_id: str, form: str) -> bool:
    patterns = _patterns(BY_ID[rule_id]["change"] + ALSO.get(rule_id, ""))
    if patterns is None:
        return True
    units = _units(form)
    return any(_ends(units, i, p) for p in patterns for i in range(len(units)))


if __name__ == "__main__":
    for f in sys.argv[1:]:
        kept = [r["id"] for r in RULES if can_apply(r["id"], f)]
        print(f"{f}: {len(kept)} of {len(RULES)} rules kept\n  kept: {' '.join(kept)}\n"
              f"  removed: {' '.join(r['id'] for r in RULES if r['id'] not in kept)}")

