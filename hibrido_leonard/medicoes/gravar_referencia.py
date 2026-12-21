"""Writes medicoes/referencia_copia_fiel.json: the output of the faithful copy (motor/regras.py
before any correction) on the 24 worked examples and the negative cases, and checks that it is
the same as the original Loop 6 engine's. Refuses to overwrite. Run once, before correcting.

Run: python -X utf8 -B medicoes/gravar_referencia.py
"""

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ.parent / "qwen14" / "projeto_093a6d8"))

from motor.derivacao import derivar  # noqa: E402
from src import rule_engine as loop6  # noqa: E402


def palavras():
    cons = json.loads((RAIZ / "fichas" / "construcao.json").read_text(encoding="utf-8"))["palavras"]
    negs = json.loads((RAIZ / "fichas" / "negativos.json").read_text(encoding="utf-8"))["negativos"]
    return sorted({p["id"] for p in cons} | {n["etimo"].upper() for n in negs})


def main():
    arq = RAIZ / "medicoes" / "referencia_copia_fiel.json"
    if arq.exists():
        raise SystemExit("referência já gravada; não sobrescrevo")
    ref = {}
    for k in palavras():
        d = derivar(k)
        o = loop6.derive(k.lower(), d["latim"])
        orig = [(s["form"], s["rule_id"]) for s in o["steps"]]
        copia = [(p["forma_bruta"], p["regra"]) for p in d["passos"]]
        if orig != copia:
            raise SystemExit(f"a cópia difere do Loop 6 em {k}")
        ref[k] = {"latim": d["latim"], "passos": [{"forma": f, "regra": r} for f, r in copia]}
    arq.write_text(json.dumps({"_sobre": "saída da cópia fiel do Loop 6, igual ao original, antes de qualquer correção",
                               "palavras": ref}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(ref)} palavras; cópia = Loop 6 em todas; gravado: medicoes/{arq.name}")


if __name__ == "__main__":
    main()
