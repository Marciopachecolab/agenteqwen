"""Review table of fichas/latim.json, doubtful cases first. Writes revisao/tabela_latim.md.

Order: (1) skill and dictionary disagree on a length; (2) stress not given by a source, or the
source and the stress rule disagree; (3) a vowel without length in an open syllable (its length
sets the timbre and the stress); (4) a vowel without length only in a closed or final syllable;
(5) everything given by a source.

Run: python -X utf8 -B -I revisao/gerar_tabela_latim.py
"""

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
VOG = "aeiouy"


def curta(f):
    if not f:
        return "—"
    f = re.sub(r"https://fr\.wiktionary\.org/wiki/", "Wikt. ", f)
    f = f.replace("skill chapters/", "skill ").replace("regra da skill, chapters/", "regra skill ")
    f = re.sub(r"\(quadro, desinência sem macron = breve por convenção\)", "(quadro, convenção)", f)
    return f


def aberta(grafia, p):
    """True if the vowel at p is followed by at most one consonant and then a vowel."""
    g = grafia.lower().replace("x", "ks")
    k = p + 1
    while k < len(g) and g[k] not in VOG:
        k += 1
    return k < len(g) and k - (p + 1) <= 1


def classe(e):
    abertas = [d for d in e["divergencias"] if "resolvida" not in d]
    div_q = [d for d in abertas if "posicao" in d]
    div_t = [d for d in abertas if "tonica" in d or "tonica_regra_x_fonte" in d or "dois_acentos_sem_tonica" in d]
    ton_regra = e["tonica"]["estado"] != "ok" or (e["tonica"]["fonte"] or "").startswith("regra")
    ton_regra = ton_regra and not (e["tonica"]["fonte"] or "").startswith("decisão")
    inc = [v for v in e["vogais"] if v["quantidade"] == "INCERTO"]
    ult = max(v["posicao"] for v in e["vogais"])
    inc_aberta = [v for v in inc if v["posicao"] != ult and aberta(e["grafia"], v["posicao"])]
    if div_q:
        return 1
    if ton_regra or div_t:
        return 2
    if inc_aberta:
        return 3
    if inc:
        return 4
    return 5


ROT = {1: "1. Divergência de quantidade sem decisão", 2: "2. Tônica sem fonte direta nem decisão",
       3: "3. Vogal sem quantidade em sílaba aberta", 4: "4. Vogal sem quantidade só em sílaba fechada ou final",
       5: "5. Tudo com fonte"}


def linha(e):
    inc = ", ".join(f"{v['vogal']}{v['posicao']}" for v in e["vogais"] if v["quantidade"] == "INCERTO") or "—"
    divs = []
    for d in e["divergencias"]:
        if "resolvida" in d:
            continue
        if "posicao" in d:
            qs = "; ".join(f"{curta(x['fonte'])} → {x['quantidade']}" for x in d["fontes"])
            divs.append(f"{d['vogal']}{d['posicao']}: {qs}")
        elif "tonica_regra_x_fonte" in d:
            t = d["tonica_regra_x_fonte"]
            divs.append(f"tônica: fonte na posição {t['posicao']}, regra na {t['regra']}")
        elif "dois_acentos_sem_tonica" in d:
            divs.append("dois acentos (sem tônica): " + "; ".join(curta(x) for x in d["dois_acentos_sem_tonica"]))
        elif "tonica" in d:
            divs.append("tônicas diferentes: " + "; ".join(f"{curta(x['fonte'])} → {x['posicao']}" for x in d["tonica"]))
    ton = e["tonica"]
    tf = curta(ton["fonte"]) if ton["estado"] == "ok" else "INCERTO (" + ton["regra"] + ")"
    lit = e["forma_skill_literal"] or "—"
    decs = "; ".join(sorted({d["resolvida"] for d in e["divergencias"] if "resolvida" in d}
                            | {v["fonte"][len("decisão do usuário: "):] for v in e["vogais"]
                               if (v.get("fonte") or "").startswith("decisão do usuário")}
                            | ({ton["fonte"][len("decisão do usuário: "):]} if (ton["fonte"] or "").startswith("decisão") else set())))
    ign = "; ".join(f"{v['vogal']}{v['posicao']}: " + ", ".join(sorted({o['quantidade'] for o in v['dicionario_ignorado']}))
                    for v in e["vogais"] if v.get("dicionario_ignorado"))
    return (f"| {e['id']} | {e['grupo']} | {e['grafia']} | `{e['forma']}` | `{e['forma_motor']}` | `{lit}` | {tf} | {inc} | "
            f"{' / '.join(divs) or '—'} | {decs or '—'} | {ign or '—'} |")


def main():
    dados = json.loads((RAIZ / "fichas" / "latim.json").read_text(encoding="utf-8"))["palavras"]
    grupos = {}
    for e in dados:
        grupos.setdefault(classe(e), []).append(e)
    out = ["# Forma latina de entrada (fichas/latim.json) — revisão", "",
           "Gerado por `revisao/gerar_tabela_latim.py`. Fontes e regras: DECISOES.md D-12. "
           "Posição = índice da letra na grafia (0 = 1ª letra). Quantidade sem fonte = INCERTO; o motor a trata como breve (D-13).", ""]
    for c in sorted(grupos):
        out += [f"## {ROT[c]} ({len(grupos[c])})", "",
                "| id | grupo | grafia | forma | forma do motor (INCERTO = breve) | literal da skill | tônica (fonte) | INCERTO | divergências abertas | decisões | dicionário ignorado antes de nasal + consoante |",
                "|---|---|---|---|---|---|---|---|---|---|---|"]
        out += [linha(e) for e in grupos[c]] + [""]
    (RAIZ / "revisao" / "tabela_latim.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
    print({ROT[c][:2]: len(v) for c, v in sorted(grupos.items())})


if __name__ == "__main__":
    main()
