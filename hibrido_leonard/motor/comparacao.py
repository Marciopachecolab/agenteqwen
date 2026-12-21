"""Compares the engine with the faithful copy's recorded output (medicoes/referencia_copia_fiel.json).

For a word that changed: the first step that differs, and the rules at that step (in the
reference and now). motor/mudancas.json declares, per correction, the words it may change and the
rules allowed at the first difference; anything else is an unexpected change (stop).
"""

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def referencia():
    return json.loads((RAIZ / "medicoes" / "referencia_copia_fiel.json").read_text(encoding="utf-8"))["palavras"]


def declaradas():
    return json.loads((RAIZ / "motor" / "mudancas.json").read_text(encoding="utf-8"))["correcoes"]


def diferencas():
    from motor.derivacao import derivar
    out = {}
    for k, r in referencia().items():
        ref = [(p["forma"], p["regra"]) for p in r["passos"]]
        now = [(p["forma_bruta"], p["regra"]) for p in derivar(k)["passos"]]  # the rules, before the writer
        if ref == now:
            continue
        i = next((j for j in range(max(len(ref), len(now))) if j >= len(ref) or j >= len(now) or ref[j] != now[j]))
        regras = {x[1] for x in (ref[i:i + 1] + now[i:i + 1])}
        out[k] = {"etapa": i + 1, "regras": sorted(regras),
                  "antes": ref[i][0] if i < len(ref) else None, "agora": now[i][0] if i < len(now) else None,
                  "final_antes": ref[-1][0] if ref else r["latim"], "final_agora": now[-1][0] if now else r["latim"]}
    return out


def inesperadas(difs=None):
    difs = diferencas() if difs is None else difs
    decl = declaradas()
    ruins = {}
    for k, d in difs.items():
        donos = [c for c, v in decl.items() if k in v["palavras"]]
        if not donos:
            ruins[k] = "não declarada"
        elif not set(d["regras"]) & {r for c in donos for r in decl[c]["regras"]}:
            ruins[k] = f"1ª diferença em {d['regras']}, fora das regras de {donos}"
    return ruins


if __name__ == "__main__":
    difs = diferencas()
    for k, d in sorted(difs.items()):
        print(f"{k:12} etapa {d['etapa']:2} {','.join(d['regras']):28} {d['antes']} -> {d['agora']}   final {d['final_antes']} -> {d['final_agora']}")
    print(f"mudaram {len(difs)}; inesperadas: {inesperadas(difs) or 'nenhuma'}")
