"""Baseline: the Loop 6 rule engine, unchanged and imported read-only, on the 24 worked
examples and the negative cases only (never on the validation set, never on dev or test).

Two runs per word: Latin form from Collatinus (latin=None) and, when the skill gives one,
the skill's Latin form converted to the project's notation.
Writes medicoes/linha_de_base_<UTC time>.json and refuses to overwrite.

Run: python -X utf8 -B medicoes/linha_de_base.py
"""

import datetime
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
LOOP6 = RAIZ.parent / "qwen14" / "projeto_093a6d8"
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(LOOP6))

import avaliacao as av  # noqa: E402
from src import rule_engine as loop6  # noqa: E402


def rodar(etimo, latim=None):
    try:
        r = loop6.derive(etimo, latim)
    except Exception as e:  # the engine may know no analysis: record it, do not hide it
        return {"erro": f"{type(e).__name__}: {e}"}
    passos = [(s["form"], s["period"]["start"]) for s in r["steps"]]
    inicio = r.get("latin_form") or (latim or "")
    return {"latim": inicio, "passos": passos}


def main():
    cons = json.loads((RAIZ / "fichas" / "construcao.json").read_text(encoding="utf-8"))["palavras"]
    negs = json.loads((RAIZ / "fichas" / "negativos.json").read_text(encoding="utf-8"))["negativos"]
    saida = {"motor": "qwen14/projeto_093a6d8/src/rule_engine.py (Loop 6, sem alteração)",
             "quando": datetime.datetime.now(datetime.timezone.utc).isoformat(), "corridas": {}}
    for nome in ("collatinus", "latim_da_ficha"):
        res = []
        for p in cons:
            latim = None
            if nome == "latim_da_ficha":
                if not p["latim_skill"]:
                    continue
                latim = next(f["alvo"] for f in p["formas"] if f["latim"])
            run = rodar(p["id"].lower(), latim)
            if "erro" in run:
                r = av.avaliar_palavra([], p)
                r["erro_motor"] = run["erro"]
            else:
                r = av.avaliar_palavra([f for f, _ in run["passos"]], p)
                r["latim_motor"] = run["latim"]
            res.append(r)
        saida["corridas"][nome] = {"totais": av.totais(res), "palavras": res}
    nres = []
    for n in negs:
        lat = None
        run = rodar(n["etimo"], lat)
        if "erro" in run:
            nres.append({"id": n["id"], "ok": None, "erro_motor": run["erro"]})
            continue
        formas = [(run["latim"], None)] + run["passos"]
        ok, porque = av.checar_negativo(n, formas)
        nres.append({"id": n["id"], "ok": ok, "formas_em_falta": porque, "latim_motor": run["latim"]})
    saida["negativos"] = nres
    carimbo = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    arq = RAIZ / "medicoes" / f"linha_de_base_{carimbo}.json"
    if arq.exists():
        raise SystemExit(f"já existe: {arq.name}; não sobrescrevo")
    arq.write_text(json.dumps(saida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

    for nome, c in saida["corridas"].items():
        t = c["totais"]
        print(f"== {nome}: {t['palavras']} palavras")
        print(f"   forma final: {t['finais_ok']}/{t['finais_medidas']}")
        print(f"   intermediárias: acertos {t['acertos']}/{t['alvos']} (taxa_bruta {t['taxa_bruta']:.3f}); "
              f"erros {t['erros']}, resumidas {t['resumidas']}, suspeitas {t['suspeitas']}; "
              f"taxa {t['taxa']:.3f}; etapas a mais {t['etapas_a_mais']}")
        for r in c["palavras"]:
            fin = {True: "ok", False: "--", None: "n/a"}[r["final_ok"]]
            extra = f" ERRO {r['erro_motor']}" if "erro_motor" in r else ""
            print(f"   {r['id']:12} final {fin:3} {str(r['final_motor']):22} acertos {r['acertos']:2}/{r['total']:2} "
                  f"erros {r['erros']:2} resum {r['resumidas']} a_mais {r['etapas_a_mais']:2}{extra}")
    print("== negativos")
    for n in nres:
        print(f"   {n['id']:30} {'passa' if n['ok'] else 'FALHA' if n['ok'] is False else 'ERRO'}"
              f"{'  ' + str(n.get('formas_em_falta', ''))[:80] if not n['ok'] else ''}")
    print(f"gravado: medicoes/{arq.name}")


if __name__ == "__main__":
    main()
