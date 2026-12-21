#!/usr/bin/env python3
"""Reproduz, sem modelo de linguagem, os numeros relatados sobre o motor de regras do Loop 6.

    python verificar_motor.py CAMINHO_DO_PROJETO        (ex.: ..\\projeto_093a6d8)

Somente leitura: importa o projeto, altera o motor apenas na memoria e nao grava nada nele.
Precisa de numpy e scipy (o avaliador do projeto usa scipy). Nao usa o conjunto test.

Partes
  1  corrida de cantare: quantas regras da lista eram aplicaveis em cada consulta
  2  submit sem etapas
  3  recall no dev: motor original e cada correcao, isolada e acumulada
  4  teto: melhor recall possivel escolhendo livremente entre as regras atuais (busca em feixe)
  5  percurso por seculo com filtro: numero de decisoes e tamanho das listas
  6  palavras de Leonard FORA de dev/test: forma final antes e depois das correcoes
  7  correcoes tiradas so da fonte (Leonard), sem olhar o gabarito do dev
"""
import copy
import dataclasses
import json
import sys
import types
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else "../projeto_093a6d8").resolve()
sys.path.insert(0, str(ROOT))
# latin_form depende do pycollatinus; aqui as formas latinas sao dadas, entao basta um substituto
_latin = types.ModuleType("src.tools.latin")
_latin.latin_form = lambda w: [{"latin_form": "[kantā́rĕ]"}]
sys.modules["src.tools.latin"] = _latin

import numpy as np  # noqa: E402
from src import evaluation as V  # noqa: E402
from src import rule_engine as E  # noqa: E402
from src.tools.derivation import SERIES, Derivation, run_rule, show  # noqa: E402
from src.tools.rules import RULES, rules_in_period  # noqa: E402

GOLD = json.loads((ROOT / "data/dataset/phonetics/dev.json").read_text(encoding="utf-8"))
LATIN = {p["id"]: p["latin_form"] for p in json.loads(
    (ROOT / "runs/baselines/rules/dev_predictions.json").read_text(encoding="utf-8"))}


def title(t):
    print(f"\n=== {t}")


def valid(d, rules):
    """Regras que mudam a forma atual; cada teste usa uma copia da derivacao."""
    out = []
    for r in rules:
        if r["id"] not in E.SKIPPED and copy.deepcopy(d).apply({"rule_id": r["id"]}).get("status") == "applied":
            out.append(r["id"])
    return out


def started(form="[kantā́rĕ]", etymon="cantare"):
    d = Derivation(rebuilt=True)
    d.word, d.latin, d.etymon = E.parse(form), form, etymon
    return d


def part1():
    title("1. Corrida de cantare (qwen3:8b, 16384): regras aplicaveis em cada lista")
    d = started()
    rs = d.rules_in_period({"date_from": 500, "date_to": 1200})
    print(f"turno 4, 500-1200: {len(rs)} regras, aplicaveis {valid(d, rs)}")
    d.apply({"rule_id": "diph_fr_a"})
    for y in (700, 800, 900, 1000):
        rs = d.rules_in_period({"date_from": y, "date_to": y})
        print(f"{y}-{y}: {len(rs)} regras, aplicaveis {valid(d, rs)}")


def part2():
    title("2. submit logo apos fixar a forma latina")
    print(started().submit({}))


def derive(order, latin, etymon=""):
    w, out = E.parse(latin), []
    for rid, _, _, _ in order:
        fn = getattr(E, "r_" + rid, None)
        if fn is None:
            continue
        work = [s.copy() for s in w]
        res = fn(work, etymon) if rid == "retab_fin" else fn(work)
        if res is None:
            if rid in ("boulev_quant", "amuis_fin"):
                w = work
            continue
        for f in (res if res and isinstance(res[0], list) else [res]):
            if E.show(f) != E.show(w):
                w = f
                out.append(E.show(w))
    return out


def refs(g):
    return [s["forms"] for s in V.merge_repeated_steps(g["steps"])]


STRICT = V._units_match
QUAL = {"\u0323", "\u0328"}


def tolerant(u1, u2, strip_tie=False):
    """Como o avaliador, mas e/o ATONO sem marca de timbre combina com fechado ou aberto."""
    if len(u1) != len(u2):
        return False
    a, b = [], []
    for x, y in zip(u1, u2):
        if (x.base == y.base and x.base in "eo" and not x.has_acute and not y.has_acute
                and (not x.other_diacritics & QUAL or not y.other_diacritics & QUAL)):
            x = dataclasses.replace(x, other_diacritics=x.other_diacritics - QUAL)
            y = dataclasses.replace(y, other_diacritics=y.other_diacritics - QUAL)
        a.append(x)
        b.append(y)
    return STRICT(a, b, strip_tie)


def evaluate(order):
    out = {}
    for name, fn in (("estrito", STRICT), ("tolerante", tolerant)):
        V._units_match = fn
        rs = [V.score_transformations(derive(order, LATIN[g["id"]], g["etymon"]), refs(g), g["final_form"]) for g in GOLD]
        out[name] = [r.exact_recall for r in rs]
        out["finais"] = sum(r.final_form == 1 for r in rs) if name == "estrito" else out["finais"]
    V._units_match = STRICT
    return out


def line(label, order):
    r = evaluate(order)
    print(f"{label:46s} estrito {np.mean(r['estrito']):.3f} | tolerante {np.mean(r['tolerante']):.3f} | finais {r['finais']}/8 | "
          + " ".join(f"{x:.2f}" for x in r["estrito"]))


# ----- correcoes -----
TIL, DOT, OG, AC, NS = E.TILDE, E.DOT_BELOW, E.OGONEK, E.ACUTE, E.NONSYL


def seg(base, marks):
    return E.V(base).copy(marks=set(marks))


def nasal_pair(w, first, second):
    for s, e in E.nuclei(w):
        if (e == s + 1 and w[s].stressed and TIL in w[s].marks and TIL in w[e].marks
                and w[s].base == first and w[e].base == second):
            return s, e


def r_oin_1(w):  # ọ̃́ĩ > ọ̃́ẹ̃
    p = nasal_pair(w, "o", "i")
    return p and w[:p[1]] + [seg("e", {DOT, TIL})] + w[p[1] + 1:]


def r_oin_2(w):  # ọ̃́ẹ̃ > ṹẹ̃
    p = nasal_pair(w, "o", "e")
    return p and w[:p[0]] + [seg("u", {TIL, AC})] + w[p[0] + 1:]


def r_oin_3(w):  # ṹẹ̃ > ũẹ̃́
    p = nasal_pair(w, "u", "e")
    return p and w[:p[0]] + [seg("u", {TIL}), seg("e", {DOT, TIL, AC})] + w[p[1] + 1:]


def r_oin_4(w):  # ũẹ̃́ > wẹ̃́
    for i in range(len(w) - 1):
        if w[i].base == "u" and TIL in w[i].marks and w[i + 1].base == "e" and TIL in w[i + 1].marks and w[i + 1].stressed:
            return w[:i] + [E.C("w")] + w[i + 1:]


def r_oin_5(w):  # wẹ̃́ > wę̃́
    for i in range(1, len(w)):
        if w[i - 1].base == "w" and w[i].base == "e" and {TIL, DOT} <= w[i].marks:
            return w[:i] + [seg("e", {OG, TIL, AC})] + w[i + 1:]


def r_ts_s(w):  # -ts final > -s
    if len(w) > 2 and w[-1].base == "s" and w[-2].base == "t":
        return w[:-2] + [w[-1]]


def r_dent_s(w):  # -θs > -ts
    if len(w) > 1 and w[-1].base == "s" and w[-2].base == "θ":
        return w[:-2] + [E.C("t"), w[-1]]


def r_aul_1(w):  # au̯ > aọ
    for i in range(len(w) - 1):
        if w[i].base == "a" and w[i + 1].base == "u" and NS in w[i + 1].marks:
            return w[:i + 1] + [seg("o", {DOT})] + w[i + 2:]


def r_aul_2(w):  # áọ > ọ́
    for i in range(len(w) - 1):
        if w[i].base == "a" and w[i + 1].base == "o" and DOT in w[i + 1].marks:
            return w[:i] + [seg("o", {DOT, AC} if w[i].stressed else {DOT})] + w[i + 2:]


for _n, _f in list(globals().items()):
    if _n.startswith(("r_oin", "r_ts", "r_dent", "r_aul")):
        setattr(E, _n, _f)
WE_WA = E.r_we_wa


def we_wa_oral(w):
    return None if any(s.vowel and s.stressed and TIL in s.marks for s in w) else WE_WA(w)


def move(order, rid, before=None, after=None):
    item = next(x for x in order if x[0] == rid)
    o = [x for x in order if x[0] != rid]
    k = next(i for i, x in enumerate(o) if x[0] == (before or after))
    o.insert(k if before else k + 1, item)
    return o


def add(order, names, year):
    k = next(i for i, x in enumerate(order) if x[2] >= year)
    return order[:k] + [(n, {"id": n}, year, 0) for n in names] + order[k:]


BASE = list(E.ORDER)
FIXES = [
    ("a  epenth_t antes de depal", lambda o: move(o, "epenth_t", before="depal")),
    ("b  u final depois de assib_ka", lambda o: move(o, "boulev_voc_u_final", after="assib_ka")),
    ("c  au (< a + l) > o, XVIe s.", lambda o: add(o, ["aul_1", "aul_2"], 1500)),
    ("d  ditongo nasal oi + n; ts > s", lambda o: add(add(o, ["oin_1", "oin_2", "oin_3", "oin_4"], 1150), ["ts_s", "oin_5"], 1250)),
    ("e  -ths > -ts", lambda o: add(o, ["dent_s"], 750)),
]


def part3():
    title("3. Recall no dev (ordem: " + ", ".join(g["etymon"] for g in GOLD) + ")")
    line("motor original", BASE)
    print("-- cada correcao sozinha")
    for label, fix in FIXES:
        line(label, fix(BASE))
    E.r_we_wa = we_wa_oral
    line("f  we_wa nao atua em vogal nasal", BASE)
    E.r_we_wa = WE_WA
    print("-- acumuladas")
    o = BASE
    for label, fix in FIXES:
        o = fix(o)
        line("+ " + label, o)
    E.r_we_wa = we_wa_oral
    line("+ f  we_wa nao atua em vogal nasal", o)
    print("-- acumuladas, SEM a correcao b (que nao tem apoio explicito na fonte)")
    o2 = BASE
    for label, fix in FIXES:
        o2 = o2 if label.startswith("b") else fix(o2)
    line("a + c + d + e + f", o2)
    E.r_we_wa = WE_WA
    return o, o2


def part4(beam=400):
    title(f"4. Teto com as regras atuais (busca em feixe, largura {beam}: limite inferior do teto real)")
    res = []
    for g in GOLD:
        gold, cache = refs(g), {}

        def hit(f):
            if f not in cache:
                cache[f] = [j for j, r in enumerate(gold) if V.best_similarity(f, r) == 1.0]
            return cache[f]
        w0 = E.parse(LATIN[g["id"]])
        st = {"0": (0, 0, w0, frozenset(), frozenset(), [])}
        for c in range(-300, 2000, 100):
            rs = [r for r in RULES if r["id"] not in E.SKIPPED and int(r["date_start"]) <= c + 99 and int(r["date_end"]) >= c]
            for r in rs + rs:
                rid, new = r["id"], dict(st)
                for m, n, w, ap, got, path in st.values():
                    if rid in ap or (rid in SERIES and SERIES[rid] not in ap):
                        continue
                    forms, _ = run_rule(rid, w, g["etymon"])
                    for f in forms or []:
                        if show(f) != show(w):
                            t = show(f)
                            free = [j for j in hit(t) if j not in got]
                            got, n, path = (got | {free[0]} if free else got), n + 1, path + [t]
                        w = f
                    if forms:
                        ap2 = ap | {rid}
                        key = (show(w), tuple((x.q, x.src) for x in w), ap2 & frozenset(SERIES.values()))
                        if key not in new or (new[key][0], -new[key][1]) < (len(got), -n):
                            new[key] = (len(got), n, w, ap2, got, path)
                st = new if len(new) <= beam else dict(sorted(new.items(), key=lambda kv: (-kv[1][0], kv[1][1]))[:beam])
        best = max(st.values(), key=lambda v: (v[0], -v[1]))
        r = V.score_transformations(best[5], gold, g["final_form"]).exact_recall
        res.append(r)
        print(f"{g['etymon']:10s} {r:.2f}")
    print(f"media      {np.mean(res):.2f}")


def part5():
    title("5. Percurso por seculo, so com regras aplicaveis")
    tot, full, filt = [], [], []
    for g in GOLD:
        d, used, n = started(LATIN[g["id"]], g["etymon"]), set(), 0
        for c in range(-300, 2000, 100):
            rs = rules_in_period(c, c + 99)
            if not rs:
                continue
            full.append(len(json.dumps(rs, ensure_ascii=False)))
            while True:
                ok = set(valid(d, rs)) - used
                v = [r for r in rs if r["id"] in ok]
                if not v:
                    break
                filt.append(len(json.dumps(v, ensure_ascii=False)))
                d.apply({"rule_id": v[0]["id"]})
                used.add(v[0]["id"])
                n += 1
        tot.append(n)
    print(f"decisoes por palavra: {tot} (min {min(tot)}, max {max(tot)}, media {np.mean(tot):.1f})")
    print(f"lista por seculo, em caracteres: sem filtro {np.mean(full):.0f}, com filtro {np.mean(filt):.0f}")


# Etimos de Leonard que NAO estao em dev nem em test. Alvo: pronuncia moderna em Bourciez.
OUTSIDE = [
    ("punctum", "[pŭ́ṅktŭm]", "[pwę̃́]", "oi nasal"), ("cuneum", "[kŭ́nĕŭm]", "[kwę̃́]", "oi nasal"),
    ("*sunniu", "[sŭ́nnĭŭm]", "[swę̃́]", "oi nasal"), ("pungit", "[pŭ́ṅgĭt]", "[pwę̃́]", "oi nasal"),
    ("caballos", "[kabállōs]", "[šœvọ́]", "a + l"), ("talpam", "[tálpam]", "[tọ́p]", "a + l"),
    ("albam", "[álbam]", "[ọ́b]", "a + l"), ("falsum", "[fálsŭm]", "[fọ́]", "a + l"),
    ("causam", "[káu̯sam]", "[šọ́z]", "controle: au latino"), ("clavum", "[klā́wŭm]", "[klú]", "controle: au romanico"),
    ("annos", "[ánnōs]", "[ã́]", "epentese"), ("diurnos", "[dĭŭ́rnōs]", "[žúR]", "epentese"),
    ("mercatum", "[mĕrkā́tŭm]", "[maRšẹ́]", "k + a, u final"), ("claritatem", "[klārĭtā́tĕm]", "[klaRtẹ́]", "controle"),
    ("fidem", "[fĭ́dĕm]", "[fwá]", "controle: we_wa oral"), ("telam", "[tḗlam]", "[twál]", "controle: we_wa oral"),
    ("infantem", "[ĭnfántĕm]", "[ãfã́]", "controle"), ("murum", "[mū́rŭm]", "[mǘR]", "controle"),
    ("petram", "[pĕ́tram]", "[pyę́R]", "controle"), ("noctem", "[nŏ́ktĕm]", "[nẅí]", "controle"),
    ("sanctum", "[sáṅktŭm]", "[sę̃́]", "controle"), ("amicum", "[amī́kŭm]", "[amí]", "controle"),
]


def part6(order, order_no_b):
    title("6. Etimos de Leonard fora de dev/test: forma final")
    n0 = n1 = n2 = 0
    for et, lat, target, why in OUTSIDE:
        E.r_we_wa = WE_WA
        a = (derive(BASE, lat, et) or ["-"])[-1]
        E.r_we_wa = we_wa_oral
        b = (derive(order, lat, et) or ["-"])[-1]
        c = (derive(order_no_b, lat, et) or ["-"])[-1]
        E.r_we_wa = WE_WA
        s = [V.step_similarity(x, target) == 1.0 for x in (a, b, c)]
        n0, n1, n2 = n0 + s[0], n1 + s[1], n2 + s[2]
        print(f"{et:16s} alvo {target:10s} antes {a:14s} {'ok' if s[0] else '--'}  depois {b:14s} {'ok' if s[1] else '--'}"
              f"  sem b {'ok' if s[2] else '--'}  ({why})")
    print(f"formas finais certas: antes {n0}/{len(OUTSIDE)}, depois {n1}/{len(OUTSIDE)}, depois sem b {n2}/{len(OUTSIDE)}")


# ----- correcoes cuja origem e a fonte, achadas com os etimos fora do dev -----
def fix_source():
    """1) k/g so vira y se for implosivo, nao em kl-, kr- iniciais (cap. 11)
       2) o timbre de i/u breves vem da quantidade classica, que o bouleversement nao apaga (cap. 1)
       3) n cai antes de s, nao antes de f (cap. 1)
       4) l so velariza antes de outra consoante, nao na geminada ll (cap. 7)"""
    old = {n: getattr(E, "r_" + n) for n in ("kg_preconson", "boulev_quant", "amuis_n_s", "velar_l")}

    def kg(w):
        return E.each(w, lambda w, i: i > 0 and w[i].base in "kg" and not w[i].marks and i + 1 < len(w)
                      and w[i + 1].base in "st", lambda w, i: [E.C("y")])

    def quant(w):
        keep = [(s, s.q) for s in w if s.vowel and s.base in "iu" and s.q == "short"]
        old["boulev_quant"](w)
        for s, q in keep:
            s.q = q

    def n_s(w):
        return E.each(w, lambda w, i: w[i].base == "n" and i + 1 < len(w) and w[i + 1].base == "s", lambda w, i: [])

    def velar(w):
        return E.each(w, lambda w, i: w[i].base == "l" and not w[i].marks and i + 1 < len(w) and w[i + 1].cons
                      and w[i + 1].base not in "lł" and w[i + 1].base != "y", lambda w, i: [E.C("ł")])
    E.r_kg_preconson, E.r_boulev_quant, E.r_amuis_n_s, E.r_velar_l = kg, quant, n_s, velar
    return old


def part7(order):
    title("7. Correcoes tiradas so da fonte")
    old = fix_source()
    line("so as 4 da fonte", BASE)
    E.r_we_wa = we_wa_oral
    line("as 4 da fonte + a..f", order)
    E.r_we_wa = WE_WA
    n = [0, 0]
    for et, lat, target, why in OUTSIDE:
        E.r_we_wa = WE_WA
        a = (derive(BASE, lat, et) or ["-"])[-1]
        E.r_we_wa = we_wa_oral
        b = (derive(order, lat, et) or ["-"])[-1]
        E.r_we_wa = WE_WA
        s = [V.step_similarity(x, target) == 1.0 for x in (a, b)]
        n = [n[0] + s[0], n[1] + s[1]]
        print(f"{et:16s} alvo {target:10s} so fonte {a:14s} {'ok' if s[0] else '--'}  fonte + a..f {b:14s} {'ok' if s[1] else '--'}")
    print(f"formas finais certas fora do dev: so fonte {n[0]}/{len(OUTSIDE)}, fonte + a..f {n[1]}/{len(OUTSIDE)}")
    for name, fn in old.items():
        setattr(E, "r_" + name, fn)


if __name__ == "__main__":
    part1()
    part2()
    final, final_no_b = part3()
    part4()
    part5()
    part6(final, final_no_b)
    part7(final)
