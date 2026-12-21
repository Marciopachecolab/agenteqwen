"""Builds revisao/plano_fase4.md: the V3 catalog (src/tools/rules_v3.csv, read only) in batches of at most
10 rules, by century, with each rule's state in the engine and its source (DECISOES.md D-14, Phase 4 plan).

Run: python -X utf8 -B revisao/gerar_plano_fase4.py
"""

import csv
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
from motor import regras as R  # noqa: E402

V3 = RAIZ.parent / "src" / "tools" / "rules_v3.csv"
APOSENTADAS = {"lw_rw", "gm", "g_velaire_amuis", "finale_proparox"}
CAMPOS = ["change", "conditions", "date_start", "date_end", "after"]
# skill chapters by Léonard's pages (first lines of each chapter file)
CAPITULOS = [(7, 16, "ch01"), (17, 27, "ch02"), (28, 44, "ch03"), (45, 54, "ch04"), (55, 68, "ch05"),
             (69, 88, "ch06"), (89, 101, "ch07"), (102, 114, "ch08"), (115, 117, "ch09"), (118, 155, "ch10"),
             (156, 175, "ch11"), (176, 181, "ch12")]
CORRIGIDAS = {"boulev_quant": "C1", "amuis_n_s": "C2", "kg_preconson": "C3", "velar_l": "C4"}
V3_GABARITO = {"bartsch_1", "diph_cond_e", "diph_cond_o", "diph_fr_o"}   # V3 D-5: glide removed looking at dev
V3_A_CONFERIR = {"ae_oe": "V3 D-3", "ae_ouv": "V3 D-3", "labiales_impl": "V3 D-4"}
CONTAMINADOS = ["mansion", "regem", "rege", "calid", "bonitat", "pugn", "melior", "ingeni", "canes"]


def capitulos(fonte):
    pags = [int(p) for p in re.findall(r"p\.\s*(\d+)", fonte)]
    caps = [c for p in pags for a, b, c in CAPITULOS if a <= p <= b]
    return ", ".join(dict.fromkeys(caps)) or "—"


def main():
    v3 = [r for r in csv.DictReader(V3.open(encoding="utf-8-sig")) if r["id"] not in APOSENTADAS]
    motor = {r["id"]: r for r in csv.DictReader((RAIZ / "motor" / "rules.csv").open(encoding="utf-8"))}
    codigo = {n[2:] for n in dir(R) if n.startswith("r_")} | {"syncope_pen"}
    linhas = []
    for idx, r in enumerate(v3):
        m = motor.get(r["id"])
        if r["id"] not in codigo:
            sit = "sem código"
        elif m and all(m[k] == r[k] for k in CAMPOS):
            sit = "igual"
        else:
            sit = "mudou: " + ", ".join(k for k in CAMPOS if not m or m[k] != r[k])
        alertas = []
        if r["id"] in CORRIGIDAS:
            alertas.append(f"corrigida na Fase 3 ({CORRIGIDAS[r['id']]})")
        if r["id"] in V3_GABARITO:
            alertas.append("V3 tirou o ̯ olhando o dev: não copiar (D-5)")
        if r["id"] in V3_A_CONFERIR:
            alertas.append(f"mudança da {V3_A_CONFERIR[r['id']]}: conferir na fonte")
        if any(c in r["example"].lower() for c in CONTAMINADOS):
            alertas.append("exemplo contaminado (D-8): trocar")
        if r["to_check"].strip():
            alertas.append("V3 pede conferência")
        linhas.append((int(r["date_start"]), idx, r, sit, alertas))
    linhas.sort(key=lambda x: (x[0], x[1]))

    seculos = {}
    for ln in linhas:
        seculos.setdefault(ln[0] // 100, []).append(ln)
    lotes, atual = [], []
    for s in sorted(seculos):
        g = seculos[s]
        if atual and len(atual) + len(g) > 10:
            lotes.append(atual)
            atual = []
        while len(g) > 10:
            lotes.append(g[:10])
            g = g[10:]
        if atual and len(atual) + len(g) > 10:
            lotes.append(atual)
            atual = []
        atual += g
    if atual:
        lotes.append(atual)

    cont = {}
    for ln in linhas:
        k = ln[3].split(":")[0]
        cont[k] = cont.get(k, 0) + 1
    out = ["# Plano da Fase 4: catálogo em lotes",
           "",
           "Gerado por `revisao/gerar_plano_fase4.py` a partir de `src/tools/rules_v3.csv` (somente leitura), "
           f"comparado com `motor/rules.csv` e o código de `motor/regras.py`. {len(linhas)} regras ativas: "
           + "; ".join(f"{k} {v}" for k, v in sorted(cont.items())) + f". {len(lotes)} lotes de até 10, por século.",
           "",
           "Fonte: a coluna `source` da V3 (L = Léonard, S = skill) e o capítulo da skill que cobre essas páginas. "
           "A página vale só depois da sua conferência no livro (D-1). Regra sem apoio na fonte fica INCERTA.",
           ""]
    for n, lote in enumerate(lotes, 1):
        a = lote[0][2]["date_label"]
        b = lote[-1][2]["date_label"]
        out += [f"## Lote {n} ({a} … {b})", "",
                "| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |",
                "|---|---|---|---|---|---|---|"]
        for _, _, r, sit, al in lote:
            ch = r["change"].replace("|", "\\|")
            out.append(f"| `{r['id']}` | {ch} | {r['date_start']}–{r['date_end']} | {sit} | {r['source']} | "
                       f"{capitulos(r['source'])} | {'; '.join(al) or '—'} |")
        out.append("")
    (RAIZ / "revisao" / "plano_fase4.md").write_bytes(("\n".join(out)).encode("utf-8"))
    print(f"{len(linhas)} regras, {len(lotes)} lotes:", [len(l) for l in lotes], cont)


if __name__ == "__main__":
    main()
