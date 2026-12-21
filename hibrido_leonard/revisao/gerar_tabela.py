"""Writes revisao/tabela_fase2.md: the Phase 2 review table, plain language, doubtful cases first.

Run: python -X utf8 -B revisao/gerar_tabela.py
"""

import json
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
V = json.loads((RAIZ / "fichas" / "validacao.json").read_text(encoding="utf-8"))["fichas"]
C = json.loads((RAIZ / "fichas" / "construcao.json").read_text(encoding="utf-8"))["palavras"]

EXPLICA = {
    "asterisco": "a palavra latina não está escrita em nenhum texto (é reconstruída, por isso tem *)",
    "refeita_por_analogia": "o francês de hoje não é a forma que o som daria: a palavra foi refeita imitando outra",
    "forma_antiga_ou_marcada": "o dicionário marca a palavra como antiga ou literária",
    "emprestimo_ingles": "a palavra de hoje veio do inglês, não do latim por via oral",
}


def duvidas(f):
    pg = f["paginas_wiktionnaire"].get(f["palavra_moderna"], {})
    out = []
    if f["estado"] != "ok":
        out.append("SEM ALVO: " + f["motivo_incerto"])
    if not f.get("medida", True):
        out.insert(0, "FORA DA MEDIDA: " + f["motivo_fora"])
    if f["motivo_palavra"]:
        out.append("palavra escolhida à mão: " + f["motivo_palavra"])
    for m in f["marcas"]:
        if m in EXPLICA:
            out.append(EXPLICA[m] + (f" ({f['refeita_motivo']})" if m == "refeita_por_analogia" else ""))
    if len(f["alvos"]) > 1:
        out.append("o dicionário dá mais de uma pronúncia; todas valem como acerto")
    if pg.get("outras_pronuncias_na_pagina"):
        out.append("a página tem outra(s) pronúncia(s) de outro verbete, não usadas: "
                   + ", ".join("\\" + x + "\\" for x in pg["outras_pronuncias_na_pagina"]))
    if f["alvos"] and all("a\u0302" in unicodedata.normalize("NFD", a) for a in f["alvos"]):
        out.append("o dicionário só dá o *a* de trás [ɑ]; um motor que escreva *a* comum erra")
    return out


def linha_v(f, ds):
    pg = f["paginas_wiktionnaire"].get(f["palavra_moderna"], {})
    api = " ou ".join("\\" + p + "\\" for p in pg.get("api", [])) or "—"
    proj = " ou ".join(f["alvos"]) or "—"
    cont = "sim" if "contaminada" in f["marcas"] else "não"
    return (f"| {f['n']} | {f['etimo']} | {f['palavra_moderna']} | {api} → {proj} | "
            f"[link]({pg.get('link', '')}) | {cont} | {'; '.join(ds) or '—'} |")


def main():
    L = ["# Revisão da Fase 2 — alvos antes de rodar o motor", "",
         "Gerado por `revisao/gerar_tabela.py`. Primeiro as 24 palavras de construção que têm dúvida; depois a validação (65), com as duvidosas no alto.", "",
         "## 1. As 24 palavras de construção: pontos a decidir", "",
         "| Palavra latina | Francês | Forma da skill | Alvo proposto | Motivo da dúvida |", "|---|---|---|---|---|"]
    for p in C:
        for f in p["formas"]:
            ds = []
            if "nota" in f:
                ds.append(f["nota"])
            if "glide_acrescentado" in f["marcas"]:
                ds.append("a skill escreveu o ditongo sem a marca de semivogal; a regra geral acrescentou")
            if ds:
                L.append(f"| {p['id']} | {p['frances']} | `{f['literal']}` ({f['rotulo']}) | `{f['alvo']}` | {'; '.join(ds)} |")
        for e in p["excluidas"]:
            L.append(f"| {p['id']} | {p['frances']} | `{e['literal']}` | (fora da medida) | {e['motivo']} |")
        if not p["latim_skill"]:
            L.append(f"| {p['id']} | {p['frances']} | — | — | a skill não dá a forma latina; o motor parte da forma latina do Collatinus |")
    L += ["", "## 2. Validação (65 fichas): pronúncia de hoje, do Wiktionnaire", "",
          "Notação: \\…\\ é a pronúncia do dicionário (API); depois da seta, a mesma na notação do projeto. "
          "\"Contaminada\" = a palavra já apareceu como exemplo nas regras ou no código de verificação; os totais dela saem separados.", "",
          "| # | Palavra latina | Francês | Pronúncia | Fonte | Contaminada | Motivo da dúvida |", "|---|---|---|---|---|---|---|"]
    com = [(f, duvidas(f)) for f in V]
    for f, ds in sorted(com, key=lambda x: (not x[1], x[0]["estado"] == "ok", x[0]["n"])):
        L.append(linha_v(f, ds))
    n_d = sum(1 for _, d in com if d)
    L += ["", f"Total: {len(V)} fichas; {sum(f['estado'] == 'ok' for f in V)} com alvo; "
          f"{sum(f['estado'] != 'ok' for f in V)} sem alvo; {n_d} com alguma dúvida; "
          f"{sum('contaminada' in f['marcas'] for f in V)} contaminadas; "
          f"{sum(not f.get('medida', True) for f in V)} fora da medida.", ""]
    (RAIZ / "revisao" / "tabela_fase2.md").write_text("\n".join(L), encoding="utf-8", newline="\n")
    print(f"revisao/tabela_fase2.md: {len(L)} linhas; validação com dúvida: {n_d}")


if __name__ == "__main__":
    main()
