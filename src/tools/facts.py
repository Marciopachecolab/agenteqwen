"""word_facts: facts about a form in Bourciez, computed by the code (no model): its sounds, the
stressed vowel and its position, open or closed syllable, what surrounds it, the role of
the other vowels, the consonants between vowels.

    python -m src.tools.facts "[kantā́rĕ]"

Limits: two vowels side by side are read as a diphthong, unless the unstressed one has a
length mark (a Latin vowel in hiatus: [melĭṓre]). Syllables follow the usual rule: a vowel is
free before a single consonant or before stop/fricative + r/l, checked otherwise.
"""

import sys
from dataclasses import dataclass, field

from .check import VOWEL_BASES, _show, _units

TIE, SEMI = "͜", "̯"   # t͜š is one consonant; i̯ is the second half of a diphthong
OBSTRUENTS = set("pbtdkgfvβδγθ")
POSITION = {1: "oxyton (accent sur la dernière syllabe)", 2: "paroxyton (accent sur l'avant-dernière syllabe)",
            3: "proparoxyton (accent sur l'antépénultième syllabe)"}


@dataclass
class Sound:
    units: list = field(default_factory=list)
    nucleus: bool = False

    @property
    def text(self):
        return "".join(_show(u) for u in self.units)

    @property
    def stressed(self):
        return self.nucleus and any(u.has_acute for u in self.units)


def _sounds(form: str) -> list:
    """The form as consonants and vowel nuclei (a diphthong is one nucleus)."""
    out = []
    for u in _units(form):
        prev = out[-1] if out else None
        semi = SEMI in u.other_diacritics
        vowel = u.base in VOWEL_BASES and not semi
        if prev and TIE in prev.units[-1].other_diacritics:
            prev.units.append(u)                         # t͜ + š
        elif semi and prev and prev.nucleus:
            prev.units.append(u)                         # a + u̯
        elif vowel and prev and prev.nucleus and not any(
                v.quantity and not v.has_acute for v in (u, prev.units[-1])):
            prev.units.append(u)                         # í + ę
        else:
            out.append(Sound([u], vowel))
    return out


def _free(after: list, last: bool) -> bool:
    """`after`: the consonants up to the next vowel (or to the end of the word if `last`)."""
    if last:
        return not after
    return len(after) <= 1 or (len(after) == 2 and after[0].units[0].base in OBSTRUENTS
                               and after[1].units[0].base in "rl" and after[0].text != after[1].text)


def word_facts(form: str) -> str:
    sounds = _sounds(form)
    nuclei = [i for i, s in enumerate(sounds) if s.nucleus]
    lines = ["sons, dans l'ordre : " + " · ".join(s.text for s in sounds)]
    tonic = [k for k, i in enumerate(nuclei) if sounds[i].stressed]
    if len(tonic) != 1:
        return "\n".join(f"- {x}" for x in lines + [f"accent : {len(tonic)} voyelle accentuée (il en faut une)"])
    t = tonic[0]
    from_end = len(nuclei) - t

    def syllable(k):
        last = k == len(nuclei) - 1
        after = sounds[nuclei[k] + 1: None if last else nuclei[k + 1]]
        return "libre (syllabe ouverte)" if _free(after, last) else "entravée (syllabe fermée)"

    i = nuclei[t]
    lines.append(f"accent : {POSITION.get(from_end, f'{from_end}e syllabe à partir de la fin')}")
    lines.append(f"voyelle tonique : {sounds[i].text}, {syllable(t)}, "
                 f"précédée de {sounds[i - 1].text if i else 'rien (début du mot)'}, "
                 f"suivie de {sounds[i + 1].text if i + 1 < len(sounds) else 'rien (fin du mot)'}")
    for k, j in enumerate(nuclei):
        if k == t:
            continue
        if k == 0:
            role = "initiale atone"
        elif k < t:
            role = "prétonique interne atone"
        elif k == len(nuclei) - 1:
            role = "finale atone"
        else:
            role = "pénultième atone"
        lines.append(f"voyelle {role} : {sounds[j].text}, {syllable(k)}")
    between = [s.text for n, s in enumerate(sounds) if not s.nucleus and 0 < n < len(sounds) - 1
               and sounds[n - 1].nucleus and sounds[n + 1].nucleus]
    first, last = sounds[0], sounds[-1]
    lines.append("consonne initiale : " + ("aucune" if first.nucleus else
                 first.text + (f", devant {sounds[1].text}" if len(sounds) > 1 else "")))
    lines.append("consonnes intervocaliques : " + (", ".join(between) or "aucune"))
    lines.append("consonne finale : " + ("aucune" if last.nucleus else last.text))
    return "\n".join(f"- {x}" for x in lines)


if __name__ == "__main__":
    for f in sys.argv[1:]:
        print(f"{f}\n{word_facts(f)}\n")
