"""latin_form for V3 only: drops the 'long by position' macrons of Collatinus stem columns.

The stem columns of lemmes.la put a macron on every vowel before two consonants, even
before occlusive + r (nĭger=nĭgĕr|pulcher|nīgr) and on hidden quantities (gens|gēnt).
src/tools/latin.py strips these marks only from stems built by pycollatinus, and V1, V2
and V3 all use it, so the fix lives here: changing latin.py would change V2's input.

Such a macron is replaced by the lemma's own mark for that vowel (left of '=': nĭger
gives ĭ), or removed when the lemma has none: the quantity is then unknown, and
latin_form flags it as a hidden quantity.
"""

import threading

from . import latin

_LOCK = threading.Lock()
_SHARED_STEM_QUANTITIES = latin.stem_quantities


def _stem_quantities(key, stem):
    """latin.stem_quantities without the macrons that only mark length by position."""
    letters = _SHARED_STEM_QUANTITIES(key, stem)
    if letters is None:
        return None
    lemma = latin._letters(latin.LEXICON[key][0])
    fixed = list(letters)
    for index, (base, marks) in enumerate(fixed):
        following = [letter for letter, _ in fixed[index + 1:index + 3]]
        if (base.lower() in latin.VOW and latin.MACRON in marks and len(following) == 2
                and all(letter.lower() not in latin.VOW for letter in following)):
            own = lemma[index][1] if index < len(lemma) and lemma[index][0].lower() == base.lower() else ""
            fixed[index] = (base, own if own else marks.replace(latin.MACRON, ""))
    return fixed


def latin_form(word):
    """Same analyses as latin.latin_form, with the stem quantities above.

    latin.analyses looks stem_quantities up in its module, so it is swapped for the
    duration of one call; the lock keeps concurrent words (--workers) from seeing it.
    """
    with _LOCK:
        latin.stem_quantities = _stem_quantities
        try:
            return latin.latin_form(word)
        finally:
            latin.stem_quantities = _SHARED_STEM_QUANTITIES
