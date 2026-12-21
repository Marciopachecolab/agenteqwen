"""The writer (DECISOES.md D-5): the text of an engine form, with the 2nd element of a diphthong marked.

The Loop 6 rules write some diphthongs with the glide (ẹ́i̯, ọ́u̯) and others without (íę, úǫ, áę).
The rules are left as they are; the form is written here with the same general rule the targets
follow (motor/notacao.py, skill_para_projeto): a stressed vowel followed by a plain full vowel
without accent makes the 2nd a glide. e̥ (ə) never becomes a glide.
"""

from motor.notacao import ACUTE, NONSYL, _is_schwa, _is_vowel, _join, _units


def escrever(forma: str) -> str:
    units = _units(forma)
    for i, u in enumerate(units[:-1]):
        nxt = units[i + 1]
        if _is_vowel(u) and ACUTE in u[1] and _is_vowel(nxt) and ACUTE not in nxt[1] and not _is_schwa(nxt):
            nxt[1].append(NONSYL)
    return _join(units)
