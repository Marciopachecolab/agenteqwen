"""Baseline again, with the Latin input form of fichas/latim.json (D-12) for the 24 worked
examples and the negative cases. Same engine (Loop 6, unchanged, read-only), same metric.
Never on the validation set, never on dev or test.

Writes medicoes/linha_de_base_latim_<UTC time>.json and refuses to overwrite; the earlier
baseline files are kept as they are.

Run: python -X utf8 -B medicoes/linha_de_base_latim.py
"""

import datetime
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "medicoes"))
sys.path.insert(0, str(RAIZ))

import avaliacao as av  # noqa: E402
from linha_de_base import rodar  # noqa: E402


def main():
    cons = json.loads((RAIZ / "fichas" / "construcao.json").read_text(encoding="utf-8"))["palavras"]
    negs = json.loads((RAIZ / "fichas" / "negativos.json").read_text(encoding="utf-8"))["negativos"]
    lat = {p["id"]: p for p in json.loads((RAIZ / "fichas" / "latim.json").read_text(encoding="utf-8"))["palavras"]}
    saida = {"motor": "qwen14/projeto_093a6d8/src/rule_engine.py (Loop 6, sem alteração)",
             "latim": "fichas/latim.json, campo forma_motor (INCERTO = breve, D-13)",
             "quando": datetime.datetime.now(datetime.timezone.utc).isoformat()}
    res = []
    for p in cons:
        e = lat[p["id"]]
        run = rodar(p["id"].lower(), e["forma_motor"])
        if "erro" in run:
            r = av.avaliar_palavra([], p)
            r["erro_motor"] = run["erro"]
        else:
            r = av.avaliar_palavra([f for f, _ in run["passos"]], p)
        r["latim_entrada"] = e["forma_motor"]
        r["latim_incertas"] = e["incertas"]
        r["tonica_incerta"] = e["tonica"]["estado"] != "ok"
        res.append(r)
    saida["construcao"] = {"totais": av.totais(res), "palavras": res}
    nres = []
    for n in negs:
        e = lat[n["etimo"].upper()]
        run = rodar(n["etimo"], e["forma_motor"])
        if "erro" in run:
            nres.append({"id": n["id"], "ok": None, "erro_motor": run["erro"], "latim_entrada": e["forma_motor"]})
            continue
        ok, porque = av.checar_negativo(n, [(run["latim"], None)] + run["passos"])
        nres.append({"id": n["id"], "ok": ok, "formas_em_falta": porque, "latim_entrada": e["forma_motor"]})
    saida["negativos"] = nres
    carimbo = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    arq = RAIZ / "medicoes" / f"linha_de_base_latim_{carimbo}.json"
    if arq.exists():
        raise SystemExit(f"já existe: {arq.name}; não sobrescrevo")
    arq.write_text(json.dumps(saida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

    t = saida["construcao"]["totais"]
    print(f"== latim.json: {t['palavras']} palavras")
    print(f"   forma final: {t['finais_ok']}/{t['finais_medidas']}")
    print(f"   intermediárias: acertos {t['acertos']}/{t['alvos']} (taxa_bruta {t['taxa_bruta']:.3f}); "
          f"erros {t['erros']}, resumidas {t['resumidas']}, suspeitas {t['suspeitas']}; "
          f"taxa {t['taxa']:.3f}; etapas a mais {t['etapas_a_mais']}")
    for r in res:
        fin = {True: "ok", False: "--", None: "n/a"}[r["final_ok"]]
        extra = f" ERRO {r['erro_motor']}" if "erro_motor" in r else ""
        print(f"   {r['id']:12} {r['latim_entrada']:18} final {fin:3} {str(r['final_motor']):18} "
              f"acertos {r['acertos']:2}/{r['total']:2} erros {r['erros']:2}{extra}")
    print("== negativos")
    for n in nres:
        estado = "passa" if n["ok"] else "FALHA" if n["ok"] is False else "ERRO " + n.get("erro_motor", "")
        print(f"   {n['id']:30} {estado}")
    print(f"   passam {sum(1 for n in nres if n['ok'])}/{len(nres)}")
    print(f"gravado: medicoes/{arq.name}")


if __name__ == "__main__":
    main()
