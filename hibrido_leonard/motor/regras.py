"""hibrido_leonard: faithful copy of qwen14/projeto_093a6d8/src/rule_engine.py (Loop 6). Changed: the
catalogue path and the Collatinus import (see motor/regras.py header). Corrections are recorded in DECISOES.md."""
"""A rule-based system: no language model. The sound changes of tools/rules.csv, written as
code and applied in chronological order to the Latin form given by latin_form.

    python -m src.rule_engine cantare bonitate        prints the derivations
    config {"agent": "rules", "provider": "none"}     a run like the others (run.py)

How it works
    - The Latin form comes from latin_form (Collatinus): its first analysis. Its vowel
      lengths are kept apart (Seg.q) so that later rules can use them; the forms written in
      the steps carry no lengths (the evaluation accepts an omitted length).
    - A form is a list of segments (Seg). Helpers find the stressed vowel, open/closed
      syllables, word-initial and word-final position, intervocalic consonants...
    - Every rule of rules.csv with code here is applied once, in the order of its start date
      (then the order of the table). A rule that changes the form is one step of the answer,
      dated by the rule. A few rules write two steps (e.g. Bartsch: á > ẹ́ > íẹ).

Choices where the table's wording leaves room (see also SKIPPED):
    - groupe_3c: the middle consonant is kept when the third is r or l (ndr) or when the last
      two are an affricate (nts).
    - u_long_palat: only the u from Latin ū, not the first element of a diphthong (úǫ).
    - syncope_pen is split by its own conditions: early contexts (between l/r and a consonant,
      m-n, n-consonant, or creating consonant + l/r) at the table's start date, the others in
      the 5th century, as the conditions column says.
    - kt_ps: only ps > ss. "kt > tt" contradicts kg_preconson (factum > fait) in the same table.
    - kg_preconson: not inside a geminate (kk), which is one long consonant.
    - A vowel whose length latin_form leaves unknown (hidden quantity) is taken as short.
    - n before k or g is the velar ṅ (as the jury writes it).
    - The dental and assibilation steps of a geminate k (kk̮ > tt̮) change both halves.
    - s_final, t_final_apres_C: the consonant is dropped (the jury sometimes writes (s), (t)).
These rules were written from rules.csv.
"""

import csv
import json
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path



def latin_form(etymon):  # hibrido_leonard: no Collatinus; the Latin form comes from fichas/latim.json (D-13)
    raise ValueError(f"forma latina não dada para {etymon!r}: use fichas/latim.json")

RULES_CSV = Path(__file__).resolve().parent / "rules.csv"   # hibrido_leonard: own copy of the Loop 6 catalogue
TABLE = {r["id"]: r for r in csv.DictReader(open(RULES_CSV, encoding="utf-8-sig"))}

ACUTE, MACRON, BREVE, TILDE = "\u0301", "\u0304", "\u0306", "\u0303"
DOT_BELOW, OGONEK, RING, DIAER = "\u0323", "\u0328", "\u0325", "\u0308"
PAL, NONSYL, DOT_ABOVE, TIE = "\u032e", "\u032f", "\u0307", "\u035c"
PROSODY = {ACUTE, MACRON, BREVE}

VOWEL_BASES = set("aeiouœ")
STOPS = set("pbtdkg")
VOICELESS = {"p": "b", "t": "d", "k": "g", "f": "β", "s": "z"}
DEVOICE = {"b": "p", "d": "t", "g": "k", "δ": "θ", "v": "f", "z": "s"}


@dataclass
class Seg:
    base: str                       # a letter, or an affricate written with its tie (t͜š)
    marks: set = field(default_factory=set)
    q: str = ""                     # Latin length: "long", "short" or "" (unknown)
    src: str = ""                   # where the sound comes from, when a later rule needs it
    dur: str = ""                   # hibrido_leonard (D-14): length after the bouleversement quantitatif

    def copy(self, **kw):
        s = Seg(self.base, set(self.marks), self.q, self.src, self.dur)
        for k, v in kw.items():
            setattr(s, k, v)
        return s

    @property
    def vowel(self):
        return self.base in VOWEL_BASES and NONSYL not in self.marks

    @property
    def glide(self):                # i̯ u̯ ẹ̯: second element of a diphthong
        return self.base in VOWEL_BASES and NONSYL in self.marks

    @property
    def cons(self):
        return not self.vowel and not self.glide

    @property
    def stressed(self):
        return ACUTE in self.marks

    def quality(self):
        """'ẹ', 'ę', 'e̥', 'e', 'ü'...: the vowel without stress, length or nasality."""
        m = "".join(sorted(self.marks - PROSODY - {TILDE, NONSYL}))
        return unicodedata.normalize("NFC", self.base + m)

    def is_(self, *qualities):
        return self.quality() in {unicodedata.normalize("NFC", q) for q in qualities}

    def text(self):
        order = [DIAER, DOT_BELOW, OGONEK, RING, PAL, NONSYL, DOT_ABOVE, TILDE, ACUTE]
        rest = sorted(self.marks - set(order) - {MACRON, BREVE})
        return self.base + "".join(m for m in order if m in self.marks) + "".join(rest)


def V(quality: str, stressed=False, **kw) -> Seg:
    """A vowel from its written quality, e.g. V('ę', True)."""
    q = unicodedata.normalize("NFD", quality)
    return Seg(q[0], set(q[1:]) | ({ACUTE} if stressed else set()), **kw)


CARON = "\u030c"


def _letter(base: str, marks: set):
    """š and ž are letters of their own, not s and z with a mark."""
    if CARON in marks and base in "sz":
        return {"s": "š", "z": "ž"}[base], marks - {CARON}
    return base, marks


def C(text: str, **kw) -> Seg:
    t = unicodedata.normalize("NFD", text)
    if TIE in t:
        return Seg(unicodedata.normalize("NFC", t), set(), **kw)
    base, marks = _letter(t[0], set(t[1:]))
    return Seg(base, marks, **kw)


# ---------------- reading and writing forms ----------------

def parse(form: str) -> list:
    text = unicodedata.normalize("NFD", form.strip().strip("[]"))
    segs = []
    for ch in text:
        if unicodedata.combining(ch) and segs:
            segs[-1].marks.add(ch)
        elif ch in "()":
            continue
        else:
            segs.append(Seg(ch.lower() if ch != "R" else "R"))
    out = []
    for s in segs:  # ties: t + ͜ + š -> one affricate
        if out and TIE in out[-1].marks:
            prev = out.pop()
            prev.marks.discard(TIE)
            out.append(Seg(unicodedata.normalize("NFC", prev.base + TIE + s.base), set()))
        else:
            out.append(s)
    for s in out:
        s.base, s.marks = _letter(s.base, s.marks)
    for s in out:
        if s.base in VOWEL_BASES:
            s.q = "long" if MACRON in s.marks else "short" if BREVE in s.marks else ""
            if s.base == "u" and NONSYL in s.marks:
                s.q = ""
    # Latin: a u after a with no mark is the diphthong au̯; n before a velar is ṅ
    for i, s in enumerate(out):
        if s.base == "u" and i and out[i - 1].base == "a" and not (s.marks - PROSODY) and not s.stressed \
                and (i + 1 == len(out) or not out[i + 1].vowel):
            s.marks.add(NONSYL)
        if s.base == "n" and i + 1 < len(out) and out[i + 1].base in ("k", "g") and not s.marks:
            s.marks.add(DOT_ABOVE)
    return out


def show(segs: list) -> str:
    return "[" + unicodedata.normalize("NFC", "".join(s.text() for s in segs)) + "]"


# ---------------- positions ----------------

def nuclei(w):
    """[(start, end)] of each syllable nucleus: a vowel with the vowels and glides that
    follow it directly (diphthongs, triphthongs)."""
    out, i = [], 0
    while i < len(w):
        if w[i].vowel:
            j = i
            while j + 1 < len(w) and (w[j + 1].vowel or w[j + 1].glide):
                j += 1
            out.append((i, j))
            i = j + 1
        else:
            i += 1
    return out


def stress_nucleus(w):
    for k, (s, e) in enumerate(nuclei(w)):
        if any(w[x].stressed for x in range(s, e + 1)):
            return k
    return None


def nucleus_of(w, i):
    for k, (s, e) in enumerate(nuclei(w)):
        if s <= i <= e:
            return k
    return None


def is_open(w, k):
    """Is nucleus k in an open (free) syllable?"""
    nuc = nuclei(w)
    s, e = nuc[k]
    nxt = nuc[k + 1][0] if k + 1 < len(nuc) else None
    cons = [x for x in w[e + 1:nxt if nxt is not None else len(w)]]
    if nxt is None:
        return len(cons) == 0
    if len(cons) <= 1:
        return True
    return len(cons) == 2 and cons[0].base in STOPS | {"f"} and cons[1].base in "rl"


def proparoxytone(w):
    k = stress_nucleus(w)
    return k is not None and k == len(nuclei(w)) - 3


def is_palatal(seg):
    return (PAL in seg.marks or seg.base in ("y", "š", "ž") or "š" in seg.base or "ž" in seg.base)


def intervocalic(w, i):
    return 0 < i < len(w) - 1 and (w[i - 1].vowel or w[i - 1].glide) and w[i + 1].vowel


def strong(w, i):
    """initial, or after a consonant"""
    return i == 0 or w[i - 1].cons


def last_vowel(w):
    nuc = nuclei(w)
    return nuc[-1][0] if nuc else None


def front(seg):
    return seg.vowel and seg.base in "ei" and not seg.is_("e̥")


# ---------------- the rules ----------------
# Each takes the form (a list of Seg) and returns a new list, or a list of lists for a rule
# that writes several steps, or None when it does not apply.

def subst(w, i, new):
    return w[:i] + new + w[i + 1:]


def each(w, test, change):
    """Applies change(w, i) -> list of new segments at every i where test(w, i) holds,
    from the end, so that indices stay valid."""
    out, done = list(w), False
    for i in range(len(w) - 1, -1, -1):
        if test(out, i):
            out = out[:i] + change(out, i) + out[i + 1:]
            done = True
    return out if done else None


def r_amuis_m_final(w):
    if len(nuclei(w)) > 1 and w[-1].base == "m":
        return w[:-1]


# Per-word input that is not in the Latin form (C2): the prefix mark from fichas/prefixos.json and
# the notes the rules leave in the trace. derive() sets and clears it.
CONTEXTO = {"prefixo": None, "notas": []}
PREFIXO_DUVIDOSO = ("ins", "kons", "koms")


def r_amuis_n_s(w):
    """ns > s before the 1st c. AD; the n of the prefixes in-, con-, com- stays by analogy (ch01 l. 41,
    l. 59). n before f never falls. The prefix comes from a mark, never from the letters (INSULA > île)."""
    guarda = None
    if CONTEXTO.get("prefixo"):
        guarda = next((i for i in range(min(3, len(w))) if w[i].base == "n"), None)
    elif "".join(s.base for s in w).startswith(PREFIXO_DUVIDOSO):
        nota = "INCERTO amuis_n_s: início ins-/cons-/coms- sem marca de prefixo; aplicada a regra geral"
        if nota not in CONTEXTO["notas"]:
            CONTEXTO["notas"].append(nota)
    return each(w, lambda w, i: i != guarda and w[i].base == "n" and i + 1 < len(w) and w[i + 1].base == "s",
                lambda w, i: [])


def r_amuis_h(w):
    return each(w, lambda w, i: w[i].base == "h", lambda w, i: [])


def r_hiatus_y_w(w):
    def test(w, i):
        s = w[i]
        return (s.vowel and not s.stressed and s.q != "long" and s.base in "eiu" and i + 1 < len(w)
                and w[i + 1].vowel)
    return each(w, test, lambda w, i: [C("w" if w[i].base == "u" else "y")])


def r_hiatus_accent(w):
    """MULĬ́ĔRE > [mulyére]: stressed ĭ/ĕ in hiatus of a proparoxytone; a paroxytone keeps its accent (VĬ́A > voie)
    (ch01 l. 40). A hiatus is two syllables (ch01 l. 51), so the syllables are counted vowel by vowel here:
    nuclei() joins two adjacent vowels into one nucleus, and the hiatus íe never looked proparoxytone (D-15)."""
    vogais = [i for i, s in enumerate(w) if s.vowel]
    tonica = next((n for n, i in enumerate(vogais) if w[i].stressed), None)
    if tonica is None or tonica != len(vogais) - 3:
        return None
    for i, s in enumerate(w):
        if s.stressed and s.base in "ei" and s.q != "long" and i + 1 < len(w) and w[i + 1].vowel:
            nxt = w[i + 1].copy()
            nxt.marks.add(ACUTE)
            return w[:i] + [C("y"), nxt] + w[i + 2:]


def r_b_w_spirant(w):
    def test(w, i):
        if w[i].base not in "bw" or i == 0 or not (w[i - 1].vowel or w[i - 1].glide):
            return False
        return i + 1 < len(w) and (w[i + 1].vowel or (w[i + 1].base == "r" and i + 2 < len(w) and w[i + 2].vowel))
    return each(w, test, lambda w, i: [C("β")])


def r_w_init_beta(w):
    if w and w[0].base in "wv":
        return [C("β")] + w[1:]


def r_prothese(w):
    if len(w) > 1 and w[0].base == "s" and w[1].base in STOPS:
        return [V("i", q="short")] + w


def r_dy_gy(w):
    """d + y in every position and intervocalic g + y > yy, Ier s. (ch11 l. 14–15, l. 64–65: HÓRDEU, EXÁGĬU).
    g + y after a consonant or initial has no rule in the source: left as it is, INCERTA in the trace (D-15)."""
    def test(w, i):
        if w[i].marks or i + 1 >= len(w) or w[i + 1].base != "y":
            return False
        if w[i].base == "d":
            return True
        if w[i].base == "g":
            if i and (w[i - 1].vowel or w[i - 1].glide):
                return True
            nota = "INCERTA dy_gy: g + y em posição forte (sem regra na fonte); não mudou"
            if nota not in CONTEXTO["notas"]:
                CONTEXTO["notas"].append(nota)
        return False
    return each(w, test, lambda w, i: [C("y")])


def r_mny_mmy(w):
    """mny > mmy before the IIe s., before n + y palatalizes (ch11 l. 20, l. 53, l. 68: SÓMNĬU > songe) (D-15)."""
    return each(w, lambda w, i: w[i].base == "n" and not w[i].marks and 0 < i < len(w) - 1
                and w[i - 1].base == "m" and w[i + 1].base == "y", lambda w, i: [C("m")])


def r_lw_rw(w):
    return each(w, lambda w, i: w[i].base == "w" and i and w[i - 1].base in "lr", lambda w, i: [C("b")])


def r_kt_ps(w):
    """kty > tty, IIe s., before t + y palatalizes: kty then takes the strong way (ch10 l. 45, l. 72, l. 89:
    LECTIÓNE > leçon). ps > ss had no Léonard source (V3: 'Straka seul'): removed, INCERTA (D-15)."""
    return each(w, lambda w, i: w[i].base == "k" and not w[i].marks and i + 2 < len(w) and w[i + 1].base == "t"
                and w[i + 2].base == "y", lambda w, i: [C("t")])


def r_boulev_quant(w):
    # changes only lengths, which the steps do not write: kept for the record, no step.
    # hibrido_leonard (D-14): the new length goes to .dur; .q keeps the Latin length, which the
    # changement vocalique still needs (ch01 pp. 9–11: "o primeiro fixa o timbre pela duração
    # clássica"); before, ī atonic became "short" and then ẹ, and ĭ tonic free became "long".
    k = stress_nucleus(w)
    for kk, (s, e) in enumerate(nuclei(w)):
        w[s].dur = "long" if kk == k and is_open(w, kk) else "short"
    return None


def r_boulev_voc_e_o(w):
    """The changement vocalique of the IIe s. (ch01 l. 31, l. 76–80). A final atonic e or o is left without a
    timbre mark (D-4: VOLERE [vọlẹ́re], CASTELLOS [kastę́llos], OCULOS [ǫ́klos]; D-15)."""
    table = {("e", "short"): "ę", ("e", ""): "ę", ("o", "short"): "ǫ", ("o", ""): "ǫ",
             ("e", "long"): "ẹ", ("o", "long"): "ọ"}
    lv = last_vowel(w)
    def test(w, i):
        s = w[i]
        if i == lv and not s.stressed and s.base in "eo" and len(nuclei(w)) > 1:
            return False
        return s.vowel and not (s.marks - PROSODY) and ((s.base, s.q) in table or s.base == "a" and s.q)
    def change(w, i):
        s = w[i]
        new = V(table.get((s.base, s.q), "a"), s.stressed, q=s.q, src=s.base + s.q)
        return [new]
    return each(w, test, change)


def r_boulev_voc_i(w):
    return each(w, lambda w, i: w[i].vowel and w[i].base == "i" and not (w[i].marks - PROSODY) and w[i].q != "long",
                lambda w, i: [V("ẹ", w[i].stressed, q=w[i].q)])


def _u_short(w, i):
    return w[i].vowel and w[i].base == "u" and not (w[i].marks - PROSODY) and w[i].q != "long"


def r_boulev_voc_u(w):
    lv = last_vowel(w)
    return each(w, lambda w, i: _u_short(w, i) and i != lv, lambda w, i: [V("ọ", w[i].stressed, q=w[i].q)])


def r_boulev_voc_u_final(w):
    lv = last_vowel(w)
    return each(w, lambda w, i: _u_short(w, i) and i == lv, lambda w, i: [V("ọ", w[i].stressed, q=w[i].q)])


def _diph_latin(first, new):
    """The Latin diphthong first + e̯ (written with the glide, as fichas/latim.json and the skill write it,
    PÓE̯NA, CÁE̯LU) becomes one vowel; an unmarked ae/oe would be a hiatus and is left alone."""
    def rule(w):
        out, done = list(w), False
        for i in range(len(out) - 2, -1, -1):
            if out[i].base == first and not (out[i].marks - PROSODY) and out[i + 1].base == "e" and out[i + 1].glide:
                out = out[:i] + [V(new, out[i].stressed or out[i + 1].stressed)] + out[i + 2:]
                done = True
        return out if done else None
    return rule


# ae_oe: oe > ẹ, Ier s. (ch01 l. 82, PÓE̯NA > peine). The ae > ẹ of some words (PRÁE̯DA, ch01 l. 83) is lexical:
# INCERTA, no code. ae_ouv: the other ae > ę, IIe s. (ch01 l. 84; GRÁECOS > grieus, ch05 l. 25). One function
# did both before, ae at the 1st c. and never on the glide the inputs write (D-15).
r_ae_oe = _diph_latin("o", "ẹ")
r_ae_ouv = _diph_latin("a", "ę")


def r_au_monoph(w):
    def test(w, i):
        return w[i].base == "a" and i + 1 < len(w) and w[i + 1].base == "u" and NONSYL in w[i + 1].marks
    out = list(w)
    for i in range(len(out) - 2, -1, -1):
        if test(out, i):
            out = out[:i] + [V("ǫ", out[i].stressed)] + out[i + 2:]
    return out if out != w else None


def r_u_long_palat(w):
    # only the u that comes from Latin ū (ŭ became ọ): not the u of a diphthong such as úǫ
    return each(w, lambda w, i: w[i].vowel and w[i].base == "u" and w[i].q == "long"
                and not (w[i].marks - PROSODY - {TILDE}),
                lambda w, i: [w[i].copy(marks=w[i].marks | {DIAER})])


def _syncope(w, early: bool):
    if not proparoxytone(w):
        return None
    nuc = nuclei(w)
    s, e = nuc[-2]
    if s != e:
        return None
    before = w[s - 1] if s else None
    after = w[e + 1] if e + 1 < len(w) else None
    if before is None or after is None or not before.cons or not after.cons:
        return None
    pair = (before.base, after.base)
    is_early = (before.base in "lr" or pair == ("m", "n") or before.base == "n"
                or after.base in "lr")
    if is_early != early:
        return None
    return w[:s] + w[s + 1:]


def r_syncope_pen_early(w):
    return _syncope(w, True)


def r_syncope_pen_late(w):
    return _syncope(w, False)


def r_syncope_pret(w):
    k = stress_nucleus(w)
    nuc = nuclei(w)
    if k is None or k < 2:
        return None
    out = list(w)
    for kk in range(k - 1, 0, -1):
        s, e = nuc[kk]
        if s != e or out[s].base == "a":
            continue
        if is_open(out, kk):
            out = out[:s] + out[s + 1:]
        else:
            out[s] = V("ẹ", False)
    return out if [x.text() for x in out] != [x.text() for x in w] else None


def r_epenthese(w):
    pairs = {("n", "r"): "d", ("m", "r"): "b", ("m", "l"): "b", ("l", "r"): "d", ("s", "r"): "t", ("z", "r"): "d"}
    return each(w, lambda w, i: i + 1 < len(w) and (w[i].base, w[i + 1].base) in pairs and not w[i].marks,
                lambda w, i: [w[i], C(pairs[(w[i].base, w[i + 1].base)])])


def r_init_fermeture(w):
    nuc = nuclei(w)
    if not nuc or w[nuc[0][0]].stressed:
        return None
    i = nuc[0][0]
    if w[i].is_("ę"):
        return subst(w, i, [V("ẹ")])
    if w[i].is_("ǫ"):
        return subst(w, i, [V("ọ")])


def r_velar_l(w):
    """l > ł before a consonant (ch07 l. 74). Not inside ll (the geminate simplifies first) and not before y
    (l + y > l̮, ch10 l. 39); l̮ carries a mark and is not l."""
    return each(w, lambda w, i: w[i].base == "l" and not w[i].marks and i + 1 < len(w) and w[i + 1].cons
                and w[i + 1].base not in ("l", "y"),
                lambda w, i: [C("ł")])


def _diph(w, quality, new, need_open=True, test_extra=None):
    k = stress_nucleus(w)
    if k is None:
        return None
    s, e = nuclei(w)[k]
    if s != e or not w[s].is_(quality) or (need_open and not is_open(w, k)):
        return None
    if test_extra and not test_extra(w, s):
        return None
    return w[:s] + new + w[s + 1:]


def r_diph_romane_e(w):
    return _diph(w, "ę", [V("i", True), V("ę")])


def r_diph_romane_o(w):
    return _diph(w, "ǫ", [V("u", True), V("ǫ")])


def r_diph_cond_e(w):
    def palatal_after(w, s):
        return s + 1 < len(w) and (w[s + 1].base == "y" or w[s + 1].is_("l̮", "n̮"))
    return _diph(w, "ę", [V("i", True), V("ę")], need_open=False, test_extra=palatal_after)


def _palat_y(base, new):
    def rule(w):
        def test(w, i):
            return w[i].base == base and not w[i].marks and i + 1 < len(w) and w[i + 1].base == "y"
        out = list(w)
        changed = False
        for i in range(len(out) - 2, -1, -1):
            if test(out, i):
                out = out[:i] + [C(new)] + out[i + 2:]
                changed = True
        return out if changed else None
    return rule


def _antes_vogal(w, i):
    return i > 0 and (w[i - 1].vowel or w[i - 1].glide)


def _ky_lugares(w):
    return [i for i in range(len(w) - 1) if w[i].base == "k" and not w[i].marks and w[i + 1].base == "y"]


def r_palat_ky(w):
    """k + y > k̮ > t̮ > t͜s, IIe s., in every position; between vowels the k doubles, kk̮ > tt̮ > tt͜s, with no
    transition yod (ch10 l. 18, l. 69, l. 79). Three steps, as the chain is written (D-15)."""
    lugares = _ky_lugares(w)
    if not lugares:
        return None
    out = list(w)
    for i in reversed(lugares):
        out = out[:i] + ([C("k")] if _antes_vogal(out, i) else []) + [C("k̮")] + out[i + 2:]
    f1 = out
    f2 = [C("t̮") if s.is_("k̮") else s for s in f1]
    f2 = [C("t") if s.base == "k" and not s.marks and j + 1 < len(f2) and f2[j + 1].is_("t̮") else s
          for j, s in enumerate(f2)]
    f3 = [C("t͜s") if s.is_("t̮") else s for s in f2]
    return [f1, f2, f3]


def r_palat_ty(w):
    """t + y > t̮ > t͜s, IIe s. Strong (initial, after a consonant, tt from kty): no transition yod. Between vowels:
    t̮ > yt̮ > yt͜s, the yod coming at the t̮ stage (ch10 l. 45–46, l. 89–90; D-15)."""
    lugares = [i for i in range(len(w) - 1) if w[i].base == "t" and not w[i].marks and w[i + 1].base == "y"]
    if not lugares:
        return None
    f1, interv = list(w), []
    for i in reversed(lugares):
        if _antes_vogal(f1, i):
            interv.append(i)
        f1 = f1[:i] + [C("t̮")] + f1[i + 2:]
    forms = [f1]
    if interv:
        f = list(f1)
        for i in sorted(interv, reverse=True):
            f = f[:i] + [C("y")] + f[i:]
        forms.append(f)
    forms.append([C("t͜s") if s.is_("t̮") else s for s in forms[-1]])
    return forms


def r_palat_ny(w):
    """n + y > n̮, IIe s., no transition yod; nn + y > n̮n̮ (ch10 l. 29–30; D-15)."""
    lugares = [i for i in range(len(w) - 1) if w[i].base == "n" and not w[i].marks and w[i + 1].base == "y"]
    if not lugares:
        return None
    out = list(w)
    for i in reversed(lugares):
        dupla = i > 0 and out[i - 1].base == "n" and not out[i - 1].marks
        out = out[:i - 1] + [C("n̮"), C("n̮")] + out[i + 2:] if dupla else out[:i] + [C("n̮")] + out[i + 2:]
    return out


r_palat_ly = _palat_y("l", "l̮")
r_palat_sy = _palat_y("s", "s̮")


def r_palat_ssy(w):
    """ss + y: after palat_sy gave sș, the geminate palatalizes whole, sș > șș, IIe s.; the transition yod comes
    from yod_transition, and șș is never voiced (ch10 l. 48, l. 92: MESSIÓNE > moisson) (D-15)."""
    return each(w, lambda w, i: w[i].base == "s" and not w[i].marks and i + 1 < len(w) and w[i + 1].is_("s̮"),
                lambda w, i: [C("s̮")])
r_palat_ry = _palat_y("r", "r̮")


def r_palat_ngn(w):
    for i in range(len(w) - 1):
        if w[i].is_("ṅ") and w[i + 1].base == "n":
            return w[:i] + [C("y"), C("n̮"), C("n̮")] + w[i + 2:]


def r_yod_transition(w):
    def test(w, i):
        s = w[i]
        if not (PAL in s.marks or s.base in ("t͜s",)) or i == 0 or not w[i - 1].vowel:
            return False
        if s.is_("l̮", "n̮"):
            return False  # no transition yod before l̮ or n̮, simple or double, in the IIe s. (ch10 l. 118; D-15)
        geminate = i + 1 < len(w) and w[i + 1].base == s.base
        return geminate or (i + 1 < len(w) and w[i + 1].vowel)
    return each(w, test, lambda w, i: [C("y"), w[i]])


def r_palat_ke(w):
    return each(w, lambda w, i: w[i].base == "k" and not w[i].marks and strong(w, i) and i + 1 < len(w)
                and front(w[i + 1]), lambda w, i: [C("k̮")])


def _chain(src, dst):
    def rule(w):
        def test(w, i):
            return w[i].is_(src)
        def change(w, i):
            return [C(dst)]
        out = each(w, test, change)
        if out and src == "k̮":  # a geminate kk̮ > tt̮: both halves
            out = [C("t") if s.base == "k" and not s.marks and j + 1 < len(out) and out[j + 1].is_("t̮") else s
                   for j, s in enumerate(out)]
        return out
    return rule


r_dental_ke = _chain("k̮", "t̮")
r_assib_ke = _chain("t̮", "t͜s")


def r_palat_ke_interv(w):
    return each(w, lambda w, i: w[i].base == "k" and not w[i].marks and intervocalic(w, i) and front(w[i + 1]),
                lambda w, i: [C("y"), C("t͜s")])


def r_spir_g_ei(w):
    return each(w, lambda w, i: w[i].base == "g" and not w[i].marks and intervocalic(w, i) and front(w[i + 1]),
                lambda w, i: [C("y"), C("y")])


def r_y_init(w):
    if w and w[0].base == "y":
        rest = w[2:] if len(w) > 1 and w[1].base == "y" else w[1:]
        return [C("d͜ž")] + rest


def r_beta_v(w):
    def test(w, i):
        if w[i].base != "β":
            return False
        before = i and w[i - 1].vowel and front(w[i - 1])
        after = i + 1 < len(w) and (front(w[i + 1]) or w[i + 1].base == "r")
        return (before and after) or (i + 1 < len(w) and w[i + 1].base == "r")
    return each(w, test, lambda w, i: [C("v")])


def r_beta_amuis(w):
    def back(s):
        return s.vowel and s.base in "ou"
    return each(w, lambda w, i: w[i].base == "β" and ((i and back(w[i - 1])) or (i + 1 < len(w) and back(w[i + 1]))),
                lambda w, i: [])


def r_g_velaire_amuis(w):
    def back(s):
        return s.vowel and s.base in "ou"
    return each(w, lambda w, i: w[i].base == "g" and not w[i].marks and intervocalic(w, i)
                and (back(w[i - 1]) or back(w[i + 1])), lambda w, i: [])


def r_kg_preconson(w):
    """k, g > y before a consonant: k + s, t implosive (ch11 l. 32, l. 74), kr/gr intervocalic (ch11 l. 31,
    l. 73), kl/gl intervocalic (ch10 l. 40). Never in a word-initial group (kl, kr, gl, gr: CLARITATEM)."""
    return each(w, lambda w, i: w[i].base in "kg" and not w[i].marks and i + 1 < len(w) and w[i + 1].cons
                and w[i + 1].base != w[i].base and not (i and w[i - 1].base == w[i].base)
                and not all(s.cons for s in w[:i]),
                lambda w, i: [C("y")])


def r_gm(w):
    return each(w, lambda w, i: w[i].base == "g" and i + 1 < len(w) and w[i + 1].base == "m",
                lambda w, i: [V("u", **{}).copy(marks={NONSYL})])


def r_finale_proparox(w):
    if not proparoxytone(w):
        return None
    i = last_vowel(w)
    if w[i].is_("e̥"):
        return None
    return subst(w, i, [V("e̥")])


def r_sonorisation(w):
    def test(w, i):
        s = w[i]
        if s.marks or s.base not in VOICELESS:
            return False
        if i == 0 or not (w[i - 1].vowel or w[i - 1].glide):
            return False
        return i + 1 < len(w) and (w[i + 1].vowel or (w[i + 1].base == "r" and i + 2 < len(w) and w[i + 2].vowel))
    out = each(w, test, lambda w, i: [C(VOICELESS[w[i].base], src=w[i].base)])
    # affricates after a transition yod: yt͜s > yd͜z
    out2 = each(out or w, lambda w, i: w[i].base == "t͜s" and i and w[i - 1].base == "y" and i + 1 < len(w)
                and w[i + 1].vowel, lambda w, i: [C("d͜z")])
    return out2 or out


def r_g_ou_amuis(w):
    return each(w, lambda w, i: w[i].base == "g" and w[i].src == "k" and intervocalic(w, i)
                and w[i + 1].base in "ou", lambda w, i: [])


def r_b_v(w):
    return each(w, lambda w, i: w[i].base == "b" and w[i].src == "p" and intervocalic(w, i), lambda w, i: [C("v")])


def r_g_a_y(w):
    return each(w, lambda w, i: w[i].base == "g" and w[i].src == "k" and intervocalic(w, i)
                and w[i - 1].base in "aei" and w[i + 1].base == "a", lambda w, i: [C("y")])


def r_palat_ka(w):
    return each(w, lambda w, i: w[i].base == "k" and not w[i].marks and strong(w, i) and i + 1 < len(w)
                and w[i + 1].vowel and w[i + 1].base == "a", lambda w, i: [C("k̮")])


r_dental_ka = _chain("k̮", "t̮")
r_assib_ka = _chain("t̮", "t͜š")


def r_palat_ga(w):
    return each(w, lambda w, i: w[i].base == "g" and not w[i].marks and strong(w, i) and i + 1 < len(w)
                and w[i + 1].vowel and w[i + 1].base == "a", lambda w, i: [C("d͜ž")])


def r_spir_d(w):
    return each(w, lambda w, i: w[i].base == "d" and not w[i].marks and intervocalic(w, i), lambda w, i: [C("δ")])


def _after_palatal(w, s):
    return s > 0 and is_palatal(w[s - 1])


def r_diph_fr_a(w):
    return _diph(w, "a", [V("a", True), V("ę")], test_extra=lambda w, s: not _after_palatal(w, s))


def r_diph_fr_e(w):
    return _diph(w, "ẹ", [V("ẹ", True), V("i").copy(marks={NONSYL})])


def r_diph_fr_o(w):
    return _diph(w, "ọ", [V("ọ", True), V("u").copy(marks={NONSYL})])


def r_bartsch_1(w):
    first = _diph(w, "a", [V("ẹ", True)], test_extra=_after_palatal)
    if first is None:
        return None
    k = stress_nucleus(first)
    s = nuclei(first)[k][0]
    second = first[:s] + [V("i", True), V("ẹ")] + first[s + 1:]
    return [first, second]


def r_a_init_palat(w):
    nuc = nuclei(w)
    if len(nuc) < 2:
        return None
    s, e = nuc[0]
    if s == e and w[s].is_("a") and not w[s].stressed and _after_palatal(w, s) and is_open(w, 0):
        return subst(w, s, [V("ẹ")])


def r_e_ferme_palat(w):
    k = stress_nucleus(w)
    if k is None:
        return None
    s, e = nuclei(w)[k]
    if e == s + 1 and w[s].is_("ẹ") and w[e].base == "i" and _after_palatal(w, s):
        return w[:s] + [V("i", True)] + w[e + 1:]


def r_nasal_prefermeture(w):
    def nasal_after(w, j):
        return j < len(w) and (w[j].base in "mn")
    out = list(w)
    for k, (s, e) in reversed(list(enumerate(nuclei(w)))):
        if not nasal_after(out, e + 1):
            continue
        if s == e and out[s].is_("ę"):
            out[s] = V("ẹ", out[s].stressed)
        elif s == e and out[s].is_("ǫ"):
            out[s] = V("ọ", out[s].stressed)
        elif e == s + 1 and out[s].is_("a") and out[e].is_("ę"):
            out[e] = V("i").copy(marks={NONSYL})
    return out if [x.text() for x in out] != [x.text() for x in w] else None


def r_monoph_ae(w):
    k = stress_nucleus(w)
    if k is None:
        return None
    s, e = nuclei(w)[k]
    if e == s + 1 and w[s].is_("a") and w[e].is_("ę"):
        return w[:s] + [V("ę", True, src="ae")] + w[e + 1:]


def _two(first, second, new_second):
    def rule(w):
        for i in range(len(w) - 1):
            if w[i].is_(first) and w[i].stressed and w[i + 1].is_(second):
                return w[:i + 1] + [V(new_second)] + w[i + 2:]
    return rule


r_diph_ie_rappr = _two("i", "ę", "ẹ")
r_diph_uo_rappr = _two("u", "ǫ", "ọ")


def _support(w, i):
    """Is the final vowel at i kept as a support vowel (e̥)?"""
    before = [s for s in w[:i]]
    cons = []
    for s in reversed(before):
        if s.vowel or s.glide:
            break
        cons.insert(0, s)
    b = [s.base for s in cons]
    if len(b) >= 2 and b[-1] in "rl" and b[-2] not in "rl":
        return True
    if b and b[-1] in ("t͜š", "d͜ž") or b[-2:] in (["t", "š"], ["d", "ž"]):
        return True
    if b[-2:] in (["ł", "m"], ["ł", "n"], ["y", "r"], ["m", "n"]):
        return True
    return False


def r_amuis_fin(w):
    i = last_vowel(w)
    if i is None or w[i].stressed or w[i].is_("a") or len(nuclei(w)) < 2:
        return None
    s, e = nuclei(w)[-1]
    if s != e:
        return None
    if _support(w, i):
        w[i].src = "support"
        return None
    return w[:i] + w[i + 1:]


def r_affaib_fin(w):
    i = last_vowel(w)
    if i is None or w[i].stressed or len(nuclei(w)) < 2:
        return None
    if (w[i].is_("a") or w[i].src == "support") and not w[i].is_("e̥"):
        return subst(w, i, [V("e̥")])


def r_depal(w):
    out = []
    changed = False
    for i, s in enumerate(w):
        nxt = w[i + 1] if i + 1 < len(w) else None
        if s.base in ("t͜š", "t͜s", "d͜ž", "d͜z"):
            a, b = s.base.split(TIE) if TIE in s.base else (s.base[0], s.base[-1])
            parts = unicodedata.normalize("NFD", s.base).split(TIE)
            out += [C(parts[0]), C(unicodedata.normalize("NFC", parts[1]))]
            changed = True
        elif s.is_("s̮"):
            out.append(C("s"))
            changed = True
        elif s.is_("n̮") and (nxt is None or nxt.cons) and not (nxt is not None and nxt.is_("n̮")):
            if out and out[-1].is_("n̮"):
                out.pop()  # n̮n̮: one long consonant
            if out and out[-1].base == "y":
                out.pop()
            out += [V("i").copy(marks={NONSYL}), C("n")]
            changed = True
        else:
            out.append(s)
    return out if changed else None


def r_gemin(w):
    out, changed = [], False
    for s in w:
        if out and out[-1].text() == s.text() and s.cons and s.base not in ("r",):
            changed = True
            continue
        out.append(s)
    return out if changed else None


def r_assourd(w):
    out = list(w)
    changed = False
    for i in range(len(out) - 1, -1, -1):
        s = out[i]
        if s.vowel or s.glide:
            break
        if s.base in DEVOICE and not s.marks:
            out[i] = C(DEVOICE[s.base])
            changed = True
    return out if changed else None


def r_epenth_t(w):
    if len(w) >= 2 and w[-2].is_("n̮") and w[-1].base == "s":
        return w[:-1] + [C("t"), C("s")]


def r_groupe_3c(w):
    for i in range(len(w) - 2):
        a, b, c = w[i], w[i + 1], w[i + 2]
        affricate = (b.base, c.base) in (("t", "s"), ("t", "š"), ("d", "z"), ("d", "ž"))
        if a.cons and b.cons and c.cons and "y" not in (a.base, b.base) and c.base not in "rl" and not affricate:
            return w[:i + 1] + w[i + 2:]
    for i in range(len(w) - 1):
        if w[i].base == "t" and not w[i].marks and w[i + 1].base == "t͜š":
            return w[:i] + w[i + 1:]


def r_coalesc_y(w):
    return each(w, lambda w, i: w[i].base == "y" and i and (w[i - 1].vowel or w[i - 1].glide)
                and (i + 1 == len(w) or w[i + 1].cons), lambda w, i: [V("i").copy(marks={NONSYL})])


def r_labiales_impl(w):
    return each(w, lambda w, i: w[i].base in "pbvm" and i + 1 < len(w) and w[i + 1].cons
                and w[i + 1].base not in "rl",
                lambda w, i: [C("n")] if w[i].base == "m" else [])


def r_t_final_apres_V(w):
    if len(w) >= 2 and w[-1].base in ("t", "θ") and (w[-2].vowel or w[-2].glide):
        return w[:-1]


def r_nasal_diph_2(w):
    return each(w, lambda w, i: w[i].glide and w[i].base == "i" and i + 1 < len(w) and w[i + 1].base in "mn"
                and TILDE not in w[i].marks, lambda w, i: [w[i].copy(marks=(w[i].marks - {NONSYL}) | {TILDE})])


def r_nasal_a(w):
    return each(w, lambda w, i: w[i].vowel and w[i].is_("a") and TILDE not in w[i].marks and i + 1 < len(w)
                and w[i + 1].base in "mn" and not w[i + 1].marks,
                lambda w, i: [w[i].copy(marks=w[i].marks | {TILDE})])


def r_nasal_e(w):
    nuc = nuclei(w)
    k = stress_nucleus(w)
    allowed = {0, k}
    return each(w, lambda w, i: w[i].vowel and w[i].is_("ẹ", "ę") and TILDE not in w[i].marks
                and nucleus_of(w, i) in allowed and i + 1 < len(w) and w[i + 1].base in "mn"
                and nuclei(w)[nucleus_of(w, i)][1] == i,
                lambda w, i: [w[i].copy(marks=w[i].marks | {TILDE})])


def r_nasal_e_ouv(w):
    def change(w, i):
        k = nucleus_of(w, i)
        tonic_free = w[i].stressed and is_open(w, k)
        return [V("ę", w[i].stressed).copy(marks={OGONEK, TILDE} | ({ACUTE} if w[i].stressed else set()))] \
            if tonic_free else [V("a", w[i].stressed).copy(marks={TILDE} | ({ACUTE} if w[i].stressed else set()))]
    return each(w, lambda w, i: w[i].vowel and w[i].is_("ẹ") and TILDE in w[i].marks
                and nuclei(w)[nucleus_of(w, i)][0] == nuclei(w)[nucleus_of(w, i)][1], change)


def r_nasal_diph_1(w):
    for s, e in nuclei(w):
        if e > s and TILDE in w[s + 1].marks and TILDE not in w[s].marks:
            out = list(w)
            out[s] = w[s].copy(marks=w[s].marks | {TILDE})
            return out


def r_vocal_l(w):
    return each(w, lambda w, i: w[i].base == "ł" and i + 1 < len(w) and w[i + 1].cons,
                lambda w, i: [V("u").copy(marks={NONSYL})])


def r_ferm_e_long(w):
    return each(w, lambda w, i: w[i].src == "ae" and w[i].is_("ę"),
                lambda w, i: [V("ẹ", w[i].stressed, src="ae")])


def r_init_centr(w):
    nuc = nuclei(w)
    if len(nuc) < 2:
        return None
    s, e = nuc[0]
    if s == e and w[s].is_("ẹ") and not w[s].stressed and TILDE not in w[s].marks and is_open(w, 0):
        return subst(w, s, [V("e̥")])


r_ou_eu = None  # defined below with _diph_change


def _diph_change(first, second, new_first, new_second=None):
    def rule(w):
        for i in range(len(w) - 1):
            if w[i].is_(first) and w[i].stressed and w[i + 1].is_(second):
                a = V(new_first, True).copy(marks=V(new_first, True).marks | (w[i].marks & {TILDE}))
                b = w[i + 1] if new_second is None else V(new_second).copy(marks=V(new_second).marks | (w[i + 1].marks & {NONSYL, TILDE}))
                return w[:i] + [a, b] + w[i + 2:]
    return rule


r_ou_eu = _diph_change("ọ", "u", "ẹ")
r_uo_ue = _diph_change("u", "ọ", "u", "ę")
r_ei_oi = _diph_change("ẹ", "i", "ǫ")


def r_oi_ue(w):
    for i in range(len(w) - 1):
        if w[i].is_("ǫ") and w[i].stressed and w[i + 1].base == "i" and w[i + 1].glide:
            return w[:i] + [V("u", True), V("ẹ").copy(marks={DOT_BELOW, NONSYL})] + w[i + 2:]


def r_bascule(w):
    rank = {"i": 0, "u": 0, "ü": 0, "ẹ": 1, "ọ": 1, "e": 2, "ę": 2, "ǫ": 2, "a": 3}
    for s, e in nuclei(w):
        if e == s + 1 and w[s].stressed:
            a, b = w[s].quality(), w[e].quality()
            if a in rank and b in rank and rank[b] > rank[a]:
                out = list(w)
                out[s] = w[s].copy(marks=w[s].marks - {ACUTE})
                out[e] = w[e].copy(marks=(w[e].marks - {NONSYL}) | {ACUTE})
                return out


def r_consonif(w):
    for s, e in nuclei(w):
        if e == s + 1 and w[e].stressed and not w[s].stressed and w[s].base in "iu":
            glide = "y" if w[s].base == "i" else ("ẅ" if DIAER in w[s].marks else "w")
            return w[:s] + [C(glide)] + w[e:]


r_eu_oeu = _diph_change("ẹ", "u", "œ̣")


def r_oeu_oe(w):
    for i in range(len(w) - 1):
        if w[i].is_("œ̣") and w[i].stressed and w[i + 1].base == "u" and w[i + 1].glide:
            return w[:i + 1] + w[i + 2:]


def r_init_ouverture(w):
    nuc = nuclei(w)
    if len(nuc) < 2:
        return None
    s, e = nuc[0]
    if s == e and w[s].is_("ẹ") and not w[s].stressed and not is_open(w, 0):
        return subst(w, s, [V("ę")])


def r_ai_e(w):
    for i in range(len(w) - 1):
        if w[i].is_("a") and w[i + 1].base == "i" and (w[i + 1].glide or TILDE in w[i + 1].marks) \
                and not (i + 2 < len(w) and w[i + 2].vowel):
            nas = w[i].marks & {TILDE}
            first = w[:i] + [V("ẹ", w[i].stressed).copy(marks={DOT_BELOW} | nas | (w[i].marks & {ACUTE}))] + w[i + 1:]
            second = w[:i] + [V("ę", w[i].stressed).copy(marks={OGONEK} | nas | (w[i].marks & {ACUTE}))] + w[i + 2:]
            return [first, second]


def r_o_nasal(w):
    return each(w, lambda w, i: w[i].vowel and w[i].is_("ọ") and TILDE not in w[i].marks and i + 1 < len(w)
                and w[i + 1].base in "mn", lambda w, i: [w[i].copy(marks=w[i].marks | {TILDE})])


def r_o_nasal_ouv(w):
    return each(w, lambda w, i: w[i].vowel and w[i].is_("ọ") and TILDE in w[i].marks,
                lambda w, i: [w[i].copy(marks=(w[i].marks - {DOT_BELOW}) | {OGONEK})])


def r_we_ouv(w):
    return each(w, lambda w, i: i and w[i - 1].base == "w" and w[i].is_("ẹ") and w[i].stressed,
                lambda w, i: [w[i].copy(marks=(w[i].marks - {DOT_BELOW}) | {OGONEK})])


def r_reduc_affr(w):
    return each(w, lambda w, i: i + 1 < len(w) and ((w[i].base == "t" and w[i + 1].base in "šs")
                or (w[i].base == "d" and w[i + 1].base in "žz")) and not w[i].marks
                and not w[i + 1].marks - {DIAER}, lambda w, i: [])


def r_s_final(w):
    if len(nuclei(w)) and w[-1].base in "sz" and not w[-1].marks:
        return w[:-1]


def r_t_final_apres_C(w):
    if len(w) >= 2 and w[-1].base == "t" and (w[-2].cons or w[-2].glide or w[-2].base in "yw"):
        return w[:-1]


def r_s_preconson(w):
    return each(w, lambda w, i: w[i].base == "s" and not w[i].marks and 0 < i < len(w) - 1 and w[i + 1].cons,
                lambda w, i: [])


def r_y_amuis(w):
    return each(w, lambda w, i: w[i].base == "y" and ((i and is_palatal(w[i - 1]) and w[i - 1].base != "y")
                or (i + 1 < len(w) and is_palatal(w[i + 1]) and w[i + 1].base != "y")), lambda w, i: [])


def r_l_mouille_y(w):
    return each(w, lambda w, i: w[i].is_("l̮"), lambda w, i: [C("y")])


def r_hiatus_e(w):
    return each(w, lambda w, i: w[i].is_("e̥") and i + 1 < len(w) and w[i + 1].vowel, lambda w, i: [])


def r_r_final(w):
    if len(w) > 1 and w[-1].base == "r":
        out = w[:-1]
        if out:
            out[-1] = out[-1].copy(src=(out[-1].src + " r_dropped").strip())
        return out


def r_e_central_oe(w):
    nuc = nuclei(w)
    idx = {nuc[0][0], nuc[-1][0]} if nuc else set()
    return each(w, lambda w, i: w[i].is_("e̥") and i in idx, lambda w, i: [V("œ")])


def r_loi_position(w):
    k = stress_nucleus(w)
    if k is None:
        return None
    s, e = nuclei(w)[k]
    if s != e or is_open(w, k) or TILDE in w[s].marks:
        return None
    if w[s].is_("œ̣"):
        return subst(w, s, [w[s].copy(marks=(w[s].marks - {DOT_BELOW}) | {OGONEK})])
    if w[s].is_("ẹ"):
        return subst(w, s, [w[s].copy(marks=(w[s].marks - {DOT_BELOW}) | {OGONEK})])


def r_denasal(w):
    out, changed = [], False
    for i, s in enumerate(w):
        if s.base in "nm" and not s.marks and out and TILDE in out[-1].marks:
            if i + 1 == len(w) or w[i + 1].cons:      # implosive: the consonant goes
                changed = True
                continue
            out[-1] = out[-1].copy(marks=out[-1].marks - {TILDE})   # explosive: the vowel loses nasality
            changed = True
        out.append(s)
    return out if changed else None


def r_retab_fin(w, etymon=""):
    if w and "r_dropped" in w[-1].src and not etymon.endswith("are"):
        return w + [C("r")]


def r_oe_final_amuis(w):
    if len(nuclei(w)) > 1 and w[-1].is_("œ") and not w[-1].stressed:
        return w[:-1]


def r_r_uvulaire(w):
    return each(w, lambda w, i: w[i].base == "r" and not w[i].marks, lambda w, i: [C("R")])


def r_we_wa(w):
    return each(w, lambda w, i: i and w[i - 1].base == "w" and w[i].is_("ę") and w[i].stressed,
                lambda w, i: [V("a", True).copy(marks={ACUTE} | (w[i].marks & {TILDE}))])


# rules of the table that have no code (their change cannot be written without the word's
# history, or depends on the lexicon)
SKIPPED = {
    "erasme": "lexical: applies to some words only",
}

# extra rows: syncope_pen is applied in two passes, with the table's own conditions
ORDER = []
for idx, (rid, row) in enumerate(TABLE.items()):
    if rid == "syncope_pen":
        ORDER.append(("syncope_pen_early", row, int(row["date_start"]), idx))
        ORDER.append(("syncope_pen_late", row, 400, idx))
    elif rid not in SKIPPED:
        ORDER.append((rid, row, int(row["date_start"]), idx))
ORDER.sort(key=lambda x: (x[2], x[3]))


def derive(etymon: str, latin: str = None, prefixo: str = None) -> dict:
    """The whole derivation of one word: {latin_form, accent_justification, steps, final_form, notas}."""
    CONTEXTO.update(prefixo=prefixo, notas=[])
    try:
        r = _derive(etymon, latin)
        r["notas"] = list(CONTEXTO["notas"])
        return r
    finally:
        CONTEXTO.update(prefixo=None, notas=[])


def _derive(etymon: str, latin: str = None) -> dict:
    analyses = latin_form(etymon) if latin is None else [{"latin_form": latin}]
    if not analyses:
        raise ValueError(f"latin_form knows no analysis of {etymon!r}")
    start = analyses[0]["latin_form"]
    w = parse(start)
    steps = []
    for rid, row, year, _ in ORDER:
        fn = globals().get("r_" + rid)
        if fn is None:
            continue
        work = [s.copy() for s in w]
        res = fn(work, etymon) if rid == "retab_fin" else fn(work)
        if res is None:
            if rid in ("boulev_quant", "amuis_fin"):
                w = work  # rules that only update the segments' bookkeeping
            continue
        forms = res if res and isinstance(res[0], list) else [res]
        for f in forms:
            if show(f) == show(w):
                continue
            w = f
            steps.append({"step": len(steps) + 1, "date": row["date_label"],
                          "period": {"start": int(row["date_start"]) if rid != "syncope_pen_late" else 400,
                                     "end": int(row["date_end"])},
                          "form": show(w), "explanation": f"{row['name']} ({row['id']}) : {row['change']}",
                          "rule_id": row["id"]})
    k = stress_nucleus(parse(start))
    n = len(nuclei(parse(start)))
    place = {n - 1: "dernière", n - 2: "pénultième", n - 3: "antépénultième"}.get(k, "première")
    return {"latin_form": start,
            "accent_justification": f"accent sur la {place} syllabe, selon la quantité de la pénultième (latin_form)",
            "steps": steps, "final_form": show(w)}


def solve(messages, model, base_url, api_key, stream, extra, word: str, **_) -> dict:
    """Same result shape as the agents (run.py): no model call, no tokens."""
    etymon = word.split(" > ")[0]
    try:
        pred = derive(etymon)
    except Exception as ex:  # unknown word for Collatinus...
        return {"prediction": None, "trace": [{"error": f"{type(ex).__name__}: {ex}"}],
                "usage": {"prompt_tokens": 0, "completion_tokens": 0}, "turns": 0, "finish": "error"}
    trace = [{"node": s["rule_id"], "content": f"{s['form']}  ({s['date']})"} for s in pred["steps"]]
    for s in pred["steps"]:
        s.pop("rule_id")
    return {"prediction": pred, "trace": trace, "usage": {"prompt_tokens": 0, "completion_tokens": 0},
            "turns": 0, "finish": "completed"}


if __name__ == "__main__":
    for word in sys.argv[1:]:
        d = derive(word)
        print(f"\n{word}: {d['latin_form']}")
        for s in d["steps"]:
            print(f"  {s['date'][:28]:28s} {s['form']:22s} {s['rule_id']}")
