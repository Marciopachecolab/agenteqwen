"""The hibrido_leonard engine (motor/derivacao.py) on the 24 worked examples and the negative cases
only — never on the validation set, dev or test. Writes medicoes/construcao_<rótulo>_<UTC>.json and
prints the hits gained and lost against the previous measurement (target by target).

Run: python -X utf8 -B medicoes/medir_construcao.py <rótulo> [arquivo anterior]
"""

import datetime
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

import avaliacao as av  # noqa: E402
from motor.derivacao import derivar  # noqa: E402

BASE = RAIZ / "medicoes" / "linha_de_base_latim_20261220T091300Z.json"


def acertados(r, ficha):
    alvos, _ = av._alvos(ficha)
    perd = [p["alvo"] for p in r["perdidas"]]
    out = []
    for a in alvos:
        if a["alvo"] in perd:
            perd.remove(a["alvo"])
        else:
            out.append(a["alvo"])
    return out


def anterior(arg):
    if arg:
        return Path(arg)
    feitas = sorted((RAIZ / "medicoes").glob("construcao_*.json"), key=lambda p: p.name.rsplit("_", 1)[1])
    return feitas[-1] if feitas else BASE


def main():
    rotulo = sys.argv[1]
    prev_arq = anterior(sys.argv[2] if len(sys.argv) > 2 else None)
    cons = json.loads((RAIZ / "fichas" / "construcao.json").read_text(encoding="utf-8"))["palavras"]
    negs = json.loads((RAIZ / "fichas" / "negativos.json").read_text(encoding="utf-8"))["negativos"]
    res = []
    for p in cons:
        d = derivar(p["id"])
        r = av.avaliar_palavra(d["formas"], p)
        r["acertados"] = acertados(r, p)
        res.append(r)
    nres = []
    for n in negs:
        d = derivar(n["etimo"])
        ok, porque = av.checar_negativo(n, [(d["latim"], None)] + [(x["forma"], x["periodo"]["start"]) for x in d["passos"]])
        nres.append({"id": n["id"], "ok": ok, "formas_em_falta": porque})
    saida = {"motor": "motor/derivacao.py (hibrido_leonard)", "rotulo": rotulo, "contra": prev_arq.name,
             "quando": datetime.datetime.now(datetime.timezone.utc).isoformat(),
             "construcao": {"totais": av.totais(res), "palavras": res}, "negativos": nres}
    carimbo = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    arq = RAIZ / "medicoes" / f"construcao_{rotulo}_{carimbo}.json"
    if arq.exists():
        raise SystemExit("já existe")
    arq.write_text(json.dumps(saida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

    prev = json.loads(prev_arq.read_text(encoding="utf-8"))
    pp = {r["id"]: r for r in prev["construcao"]["palavras"]}
    pn = {n["id"]: n["ok"] for n in prev["negativos"]}
    ganhos, perdas = [], []
    for r in res:
        a = pp[r["id"]]
        antes = a.get("acertados") or acertados(a, next(p for p in cons if p["id"] == r["id"]))
        ga = [x for x in r["acertados"] if x not in antes]
        pe = [x for x in antes if x not in r["acertados"]]
        if a["final_ok"] != r["final_ok"]:
            (ganhos if r["final_ok"] else perdas).append(f"{r['id']}: forma final {r['final_motor']}")
        ganhos += [f"{r['id']}: {x}" for x in ga]
        perdas += [f"{r['id']}: {x}" for x in pe]
    for n in nres:
        if pn.get(n["id"]) != n["ok"]:
            (ganhos if n["ok"] else perdas).append(f"negativo {n['id']}")
    t, tp = saida["construcao"]["totais"], prev["construcao"]["totais"]
    print(f"== {rotulo} (contra {prev_arq.name})")
    print(f"   forma final {tp['finais_ok']}/{tp['finais_medidas']} -> {t['finais_ok']}/{t['finais_medidas']}")
    print(f"   acertos {tp['acertos']}/{tp['alvos']} -> {t['acertos']}/{t['alvos']}; taxa {tp['taxa']:.3f} -> {t['taxa']:.3f}; "
          f"etapas a mais {tp['etapas_a_mais']} -> {t['etapas_a_mais']}")
    print(f"   negativos {sum(1 for v in pn.values() if v)}/{len(pn)} -> {sum(1 for n in nres if n['ok'])}/{len(nres)}")
    print(f"   ganhos ({len(ganhos)}): " + ("; ".join(ganhos) or "nenhum"))
    print(f"   perdidos ({len(perdas)}): " + ("; ".join(perdas) or "nenhum"))
    print(f"gravado: medicoes/{arq.name}")
    if perdas:
        print("PERDA DE ACERTO: parar e mostrar ao usuário")


if __name__ == "__main__":
    main()
