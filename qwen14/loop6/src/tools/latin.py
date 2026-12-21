"""Prototype `latin_form` tool built on Collatinus data.

- pycollatinus parses the word (lemma, stem, ending; the ending comes with its vowel lengths).
- Stem vowel lengths are read from Collatinus' lexicon (lemmes.la) ourselves, because
  pycollatinus mangles some of them (calidus -> cālīd).
- In lemmes.la, the form left of '=' marks only lengths that are known. The form right of '='
  also puts a macron on every vowel before two consonants ("long by position"), which says
  nothing about the vowel itself (pugnus=pūgnus, but the vowel is ŭ). So vowels in closed
  syllables are left unmarked = "hidden quantity, unknown" and flagged.
- Stress is computed in Python from syllable weight (which does not need hidden quantities).

Needs pycollatinus (in pixi.toml). The package predates Python 3.10 and imports
collections.Callable, which no longer exists: it is put back below before the import.
"""
import json, os, sys, unicodedata, warnings
warnings.filterwarnings("ignore")
import collections, collections.abc
collections.Callable = collections.abc.Callable  # for pycollatinus (see docstring)
from pathlib import Path
import pycollatinus
from pycollatinus import Lemmatiseur

MACRON, BREVE, ACUTE = "̄", "̆", "́"
VOW = set("aeiouy")
LEX = os.path.join(os.path.dirname(pycollatinus.__file__), "data", "lemmes.la")


def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))


# lemma key -> (quantity-marked lemma, [quantity-marked stems from the stem columns])
LEXICON = {}
for line in open(LEX, encoding="utf-8"):
    if line.startswith("!") or "|" not in line:
        continue
    cols = line.rstrip("\n").split("|")
    left = cols[0].split("=")[0]
    stems = [s for c in cols[2:4] for s in c.split(",") if s]
    LEXICON.setdefault(strip(left), (unicodedata.normalize("NFC", left), stems))

L = Lemmatiseur()
_orig = Lemmatiseur.format_result
def _fmt(form, lemma, morphos=None, with_pos=False, raw_obj=False, radical=None, desinence=None):
    r = _orig(form, lemma, morphos, with_pos, raw_obj, radical, desinence)
    r["key"] = strip(lemma.gr())
    r["stem"] = radical.gr() if radical else None
    r["ending_q"] = desinence.grq() if desinence else ""
    r["stem_q"] = radical.grq() if radical else None
    return r
Lemmatiseur.format_result = staticmethod(_fmt)


def _letters(s):
    """'cĭnĕr' -> [('c',''), ('i','̆'), ...] (base letter, marks)"""
    out = []
    for ch in unicodedata.normalize("NFD", s):
        if unicodedata.combining(ch) and out:
            out[-1] = (out[-1][0], out[-1][1] + ch)
        else:
            out.append((ch, ""))
    return out


def stem_quantities(key, stem):
    """Find `stem` (unmarked) inside the lexicon's marked lemma or stem columns."""
    if key not in LEXICON or stem is None:
        return None
    lemma_q, stems = LEXICON[key]
    for cand in stems + [lemma_q]:
        cand_l = _letters(cand)
        if "".join(b for b, _ in cand_l).lower().startswith(stem.lower()):
            return cand_l[:len(stem)]
    return None


def analyses(word):
    out, seen = [], set()
    for r in L.lemmatise(word.lower()):
        sq = stem_quantities(r["key"], r["stem"])
        if sq is None and r.get("stem_q") and strip(r["stem_q"]).lower() == (r["stem"] or "").lower():
            # stem built by the inflection model (e.g. participle peccat-): use pycollatinus'
            # marks, but drop those on vowels before two consonants (length by position)
            sq = _letters(r["stem_q"])
            for i, (b, m) in enumerate(sq):
                nxt = [x for x, _ in sq[i + 1:i + 3]]
                if b.lower() in VOW and len(nxt) == 2 and all(x.lower() not in VOW for x in nxt):
                    sq[i] = (b, m.replace(MACRON, ""))
        if sq is None:
            continue  # pycollatinus produced a stem it can't justify: drop it
        units = sq + _letters(r["ending_q"])
        if "".join(b for b, _ in units).lower() != word.lower():
            continue
        q = unicodedata.normalize("NFC", "".join(b + m for b, m in units))
        if (r["key"], q) not in seen:
            seen.add((r["key"], q))
            out.append({"lemma": r["key"], "morph": r["morph"], "units": units})
    return out


def nuclei_of(u):
    nuc, i = [], 0
    while i < len(u):
        b = u[i][0].lower()
        if b in VOW and not (b == "u" and i > 0 and u[i-1][0].lower() in "qg" and i + 1 < len(u) and u[i+1][0].lower() in VOW):
            if i + 1 < len(u) and b + u[i+1][0].lower() in ("ae", "au", "oe") and not u[i+1][1]:
                nuc.append((i, i + 1)); i += 2; continue
            nuc.append((i, i)); i += 1; continue
        i += 1
    return nuc


def coda(u, nuc, k):
    """consonants between nucleus k and the next one (or the word end)"""
    end = nuc[k + 1][0] if k + 1 < len(nuc) else len(u)
    return [b for b, _ in u[nuc[k][1] + 1:end]]


def latin_form(word):
    results = []
    for a in analyses(word):
        u = list(a["units"])
        nuc = nuclei_of(u)
        notes = []
        # vowels before 2+ consonants (inside the word): hidden quantity -> unknown
        for k, (s, e) in enumerate(nuc):
            c = coda(u, nuc, k)
            mcl = len(c) == 2 and c[0] in "pbtdcg" and c[1] in "lr"
            if k + 1 < len(nuc) and (len(c) >= 2 or c[:1] == ["x"]) and s == e and not mcl:
                if MACRON in u[s][1] or BREVE in u[s][1]:
                    pass  # explicitly marked in the lexicon: keep
                else:
                    notes.append(f"hidden quantity of '{u[s][0]}' in syllable {k + 1} unknown")
        # stress
        if len(nuc) <= 2:
            t = 0 if len(nuc) == 1 else len(nuc) - 2
        else:
            s, e = nuc[-2]
            c = coda(u, nuc, len(nuc) - 2)
            long_v = MACRON in u[e][1] and BREVE not in u[e][1] or s != e
            heavy = long_v or len(c) >= 2 or c[:1] == ["x"]
            if len(c) == 2 and c[0] in "pbtdcg" and c[1] in "lr" and not long_v:
                heavy = False
                notes.append("muta cum liquida before the penult: classical stress on the antepenult, Vulgar Latin moves it to the penult")
            if MACRON in u[e][1] and BREVE in u[e][1]:
                notes.append("penult vowel of common quantity")
            t = len(nuc) - 2 if heavy else len(nuc) - 3
        s, _ = nuc[t]
        u[s] = (u[s][0], u[s][1] + ACUTE)
        form = unicodedata.normalize("NFC", "".join(b + m for b, m in u))
        form = form.replace("qu", "ku̯").replace("c", "k").replace("x", "ks").replace("gn", "ṅn")
        results.append({"lemma": a["lemma"], "morph": a["morph"], "latin_form": f"[{form}]", "notes": notes})
    # common nouns before proper nouns (Rex, Calidus...)
    results.sort(key=lambda r: r["lemma"][:1].isupper())
    return results


if __name__ == "__main__":
    ROOT = Path(__file__).resolve().parents[2]
    gold = json.load(open(ROOT / "data/dataset/phonetics/dev.json", encoding="utf-8"))
    for e in gold:
        print(f"{e['etymon']:10s} jury {e['latin_form']}")
        for r in latin_form(e["etymon"]):
            print(f"{'':10s} tool {r['latin_form']:16s} {r['lemma']:9s} {r['morph'][:28]:28s} {'; '.join(r['notes'])}")
    for w in sys.argv[1:]:
        for r in latin_form(w):
            print(f"{w:10s} tool {r['latin_form']:16s} {r['lemma']:9s} {r['morph'][:28]:28s} {'; '.join(r['notes'])}")
