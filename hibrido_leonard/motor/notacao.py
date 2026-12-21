"""Writing forms: the skill's notation and the IPA, both turned into the project's notation.

These are general conversions, applied the same way to every word (DECISOES.md D-5).
The project's notation is the one rule_engine.py of Loop 6 reads and writes:
palatal mark U+032E (l̮), glide U+032F (i̯), tie U+035C on affricates (t͜s), R, e̥ for ə.
"""

import itertools
import re
import unicodedata

ACUTE, MACRON, BREVE, TILDE = "\u0301", "\u0304", "\u0306", "\u0303"
COMMA_BELOW, DOT_BELOW, OGONEK, RING = "\u0326", "\u0323", "\u0328", "\u0325"
PAL, NONSYL, TIE = "\u032e", "\u032f", "\u035c"
CARON = "\u030c"

VOWELS = set("aeiouœ")
BASES = {"ð": "δ", "ʀ": "R"}


def _units(text):
    """[base, [marks]] for each letter of an NFD string; other signs stay as units without marks."""
    out = []
    for ch in unicodedata.normalize("NFD", text):
        if unicodedata.combining(ch) and out:
            out[-1][1].append(ch)
        else:
            out.append([ch, []])
    return out


def _join(units):
    return unicodedata.normalize("NFC", "".join(b + "".join(m) for b, m in units))


def _is_vowel(u):
    return u[0] in VOWELS and NONSYL not in u[1]


def _is_schwa(u):
    return u[0] == "e" and RING in u[1]


def skill_para_projeto(forma: str, latim: bool = False) -> str:
    """One form of the skill (ch01, l. 4 notation) in the project's notation.

    latim=True for the Latin form at the head of a derivation: there a stressed vowel
    before another vowel is a hiatus, so no glide is added.
    """
    units = _units(forma)
    for u in units:
        b, marks = u
        if b in BASES:
            u[0] = BASES[b]
        if b == "ə":
            u[0], marks = "e", marks + [RING]
        new = []
        for m in marks:
            if m == COMMA_BELOW:
                new.append(PAL)
            elif m == DOT_BELOW and u[0] not in VOWELS:
                new.append(PAL)
            elif m == DOT_BELOW and u[0] == "i":
                continue
            elif m == OGONEK and u[0] in "iu":
                new.append(NONSYL)
            else:
                new.append(m)
        u[1] = list(dict.fromkeys(new))
    for i, u in enumerate(units[:-1]):          # affricates: t, d + s, z, š, ž
        nxt = units[i + 1]
        if u[0] in "td" and TIE not in u[1] and nxt[0] in "sz":
            u[1].append(TIE)
    if not latim:                               # stressed vowel + plain full vowel: 2nd is the glide
        for i, u in enumerate(units[:-1]):
            nxt = units[i + 1]
            if _is_vowel(u) and ACUTE in u[1] and _is_vowel(nxt) and ACUTE not in nxt[1] \
                    and not _is_schwa(nxt):
                nxt[1].append(NONSYL)
    return _join(units)


def variantes(forma: str) -> list:
    """Every reading of a form with optional parts: [pẅí(z)] -> [pẅí], [pẅíz]."""
    parts = re.split(r"(\([^()]*\))", unicodedata.normalize("NFC", forma))
    options = [[p[1:-1], ""] if p.startswith("(") else [p] for p in parts if p]
    return list(dict.fromkeys("".join(c) for c in itertools.product(*options)))


# Liaison consonant: the skill writes the final z of the modern form as optional ([pẅí(z)],
# [šatọ́(z)]) and calls it liaison (reference-guide.md:361 PALOS "s > Ø / z liaison", :386 USTIUM).
# The rule is general: a final z after a vowel is optional in an isolated form (D-12).
LIGACAO = "z"


def sem_ligacao(forma: str) -> str:
    """[wazọ́z] -> [wazọ́]; any other form comes back unchanged."""
    s = unicodedata.normalize("NFC", forma)
    units = _units(s.strip("[]"))
    if len(units) >= 2 and units[-1] == [LIGACAO, []] and _is_vowel(units[-2]):
        return "[" + _join(units[:-1]) + "]"
    return s


def ligacao_opcional(formas: list) -> list:
    """Each form, then the same form without its final liaison z when it has one."""
    return list(dict.fromkeys(x for f in formas for x in (unicodedata.normalize("NFC", f), sem_ligacao(f))))


# IPA -> project. Nasal vowels first (two code points), then one sign at a time, in one pass.
API_NASAIS = {"ɑ̃": "ã", "ɛ̃": "ę̃", "ɔ̃": "ǫ̃", "œ̃": "œ̨̃"}
API = {
    "ɛ": "ę", "e": "ẹ", "ɔ": "ǫ", "o": "ọ", "ø": "œ̣", "œ": "œ̨", "y": "ü", "j": "y",
    "ɥ": "ẅ", "ʃ": "š", "ʒ": "ž", "ɲ": "n̮", "ʁ": "R", "ŋ": "ṅ", "ə": "e̥", "ɑ": "â",
    "ɡ": "g", "a": "a", "i": "i", "u": "u", "w": "w",
    **{c: c for c in "bdfgklmnpstvz"},
}
API_IGNORADOS = set(".‿ˈˌː ")


def api_para_projeto(api: str) -> str:
    """A modern pronunciation in IPA (Wiktionnaire \\...\\ or /.../) in the project's notation.

    Stress goes on the last full vowel, not on e̥ (reference-guide §1.4, item 4).
    An IPA sign with no entry raises ValueError: no guessing.
    """
    s = unicodedata.normalize("NFC", api.strip()).strip("\\/[]")
    out, i = [], 0
    while i < len(s):
        two = s[i:i + 2]
        if two in API_NASAIS:
            out.append(API_NASAIS[two])
            i += 2
            continue
        ch = s[i]
        if ch in API_IGNORADOS:
            pass
        elif ch in API:
            out.append(API[ch])
        else:
            raise ValueError(f"sinal API sem conversão: {ch!r} em {api!r}")
        i += 1
    for k in range(len(out) - 1, -1, -1):
        base = unicodedata.normalize("NFD", out[k])[0]
        if base in VOWELS and out[k] != "e̥":
            out[k] = out[k] + ACUTE
            break
    return "[" + unicodedata.normalize("NFC", "".join(out)) + "]"
