"""Convert IPA transcriptions into the Bourciez notation used by the jury.

Used by run.py when a config has "convert_ipa": true. Only forms that contain at
least one IPA-only symbol are converted, so forms already in Bourciez are left as
they are (checked on the whole gold dataset: python -m src.convert).

Rules:
  - symbols:  ʃ > š, ʒ > ž, j > y, ɲ > n̮, ʎ > l̮, ŋ > ṅ, ʁ/ʀ > R, ɾ > r, ð > δ, ɛ > ę, ɔ > ǫ,
              ə > e̥, ø > œ̣, y > ü, ɑ/ɐ > a, ɪ > i, ʊ > u, ɡ > g, t͡ʃ > t͜š, d͡ʒ > ǆ
  - stress:   ˈ is removed and an acute accent goes on the next vowel. If the form
              has no ˈ at all, the accent goes on the last full vowel (not e̥, not
              a non-syllabic i̯ / u̯), as in French. A stressed e / o becomes ẹ / ọ
              (IPA e, o are closed vowels)
  - length:   ː becomes a macron on the vowel before it
  - palatal:  ʲ becomes the breve below on the consonant before it (kʲ > k̮)
  - removed:  syllable dots, spaces, ‿, ˌ and the unreleased mark ̚
"""

import json
import sys
import unicodedata
from pathlib import Path

ACUTE, MACRON, PALATAL, TIE_BELOW, TIE_ABOVE = "\u0301", "\u0304", "\u032e", "\u035c", "\u0361"
DOT_BELOW, OGONEK, RING_BELOW, NON_SYLLABIC = "\u0323", "\u0328", "\u0325", "\u032f"

# symbols that never appear in Bourciez: a form containing one of them is IPA
IPA_ONLY = set("ʃʒjɲʎŋʁʀɾðɛɔəƏɑɐɪʊøɡɥʲˈˌːʧʤʦʣ‿")

SYMBOLS = {
    "ʃ": "š", "ʒ": "ž", "j": "y", "ɲ": "n̮", "ʎ": "l̮", "ŋ": "ṅ", "ʁ": "R", "ʀ": "R", "ɾ": "r", "ð": "δ",
    "ɛ": "ę", "ɔ": "ǫ", "ə": "e̥", "Ə": "e̥", "ø": "œ̣", "y": "ü", "ɥ": "ü̯",
    "ɑ": "a", "ɐ": "a", "ɪ": "i", "ʊ": "u", "ɡ": "g",
    "ʧ": "t͜š", "ʤ": "ǆ", "ʦ": "ts", "ʣ": "dz",
}
VOWELS = set("aeiouyøœɛɔəƏɑɐɪʊ")
REMOVED = set(". \u203f\u02cc\u031a")  # syllable dot, space, ‿, ˌ, unreleased mark
FULL_VOWELS = set("aeiouüœ")  # after conversion


def _units(text: str) -> list:
    """'t͡ʃɑ̃' -> [['t', ['͡']], ['ʃ', []], ['ɑ', ['̃']]]"""
    out = []
    for ch in unicodedata.normalize("NFD", text):
        if unicodedata.combining(ch) and out:
            out[-1][1].append(ch)
        else:
            out.append([ch, []])
    return out


def is_ipa(form: str) -> bool:
    return any(ch in IPA_ONLY for ch in unicodedata.normalize("NFD", form))


def convert_form(form: str) -> str:
    if not form or not is_ipa(form):
        return form
    units, out, stress_next = _units(form), [], False
    i = 0
    while i < len(units):
        base, marks = units[i]
        marks = [m for m in marks if m not in REMOVED]
        if base in REMOVED:
            pass
        elif base == "ˈ":
            stress_next = True
        elif base == "ː" and out:
            out[-1][1].append(MACRON)
        elif base == "ʲ" and out:
            out[-1][1].append(PALATAL)
        elif base == "d" and TIE_ABOVE in marks and i + 1 < len(units) and units[i + 1][0] == "ʒ":
            out.append(["ǆ", units[i + 1][1]])  # d͡ʒ > ǆ, as in the jury's reports
            i += 1
        else:
            if stress_next and base in VOWELS:
                marks.append(ACUTE)
                stress_next = False
                if base in "eo":
                    marks.append(DOT_BELOW)  # stressed e / o > ẹ / ọ
            marks = [TIE_BELOW if m == TIE_ABOVE else m for m in marks]
            new = unicodedata.normalize("NFD", SYMBOLS.get(base, base))
            out.append([new[0], list(new[1:]) + marks])
        i += 1
    if not any(ACUTE in m for _, m in out):
        # no stress mark: accent on the last full vowel
        for base, marks in reversed(out):
            if base in FULL_VOWELS and RING_BELOW not in marks and NON_SYLLABIC not in marks:
                marks.append(ACUTE)
                if base in "eo" and OGONEK not in marks and DOT_BELOW not in marks:
                    marks.append(DOT_BELOW)
                break
    return unicodedata.normalize("NFC", "".join(b + "".join(m) for b, m in out))


def convert_prediction(pred: dict) -> dict:
    """Converts latin_form, every step's form and final_form; keeps the originals as *_raw."""
    pred = dict(pred)
    for key in ("latin_form", "final_form"):
        if key in pred:
            pred[f"{key}_raw"], pred[key] = pred[key], convert_form(pred[key])
    pred["steps"] = [{**s, "form_raw": s["form"], "form": convert_form(s["form"])} for s in pred.get("steps", [])]
    return pred


def leftover_symbols(preds: list, gold: list) -> dict:
    """Symbols in the (converted) predictions that never appear in the gold data, with counts."""
    def forms(e):
        return [e.get("latin_form", ""), e.get("final_form", "")] + \
               [f for s in e.get("steps", []) for f in (s.get("forms") or [s.get("form", "")])]
    known = {ch for e in gold for f in forms(e) for ch in unicodedata.normalize("NFD", f)}
    counts = {}
    for e in preds:
        for f in forms(e):
            for ch in unicodedata.normalize("NFD", f):
                if ch not in known:
                    counts[ch] = counts.get(ch, 0) + 1
    return counts


if __name__ == "__main__":
    # check that no gold form is changed by the conversion
    root = Path(__file__).resolve().parents[1]
    changed = []
    for path in sorted((root / "data/dataset/phonetics").glob("*.json")):
        for e in json.loads(path.read_text(encoding="utf-8")):
            for f in [e["latin_form"], e["final_form"]] + [f for s in e["steps"] for f in s["forms"]]:
                if convert_form(f) != f:
                    changed.append((e["id"], f, convert_form(f)))
    print(f"gold forms changed by the conversion: {len(changed)}")
    for c in changed:
        print("  ", *c)
    for form in sys.argv[1:]:
        print(f"{form}  ->  {convert_form(form)}")
