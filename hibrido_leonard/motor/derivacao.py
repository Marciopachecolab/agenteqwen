"""derivar(id): the hibrido_leonard engine on one word.

The Latin input is fichas/latim.json, field forma_motor (INCERTO written as short, D-13); never
Collatinus. The sound changes are motor/regras.py (the Loop 6 engine, copied, then corrected
one rule at a time: DECISOES.md). Every form carries its trace: rule, period, who decided. The text of each form comes from
motor/escritor.py (D-5); forma_bruta keeps the rules' own writing.
"""

import json
import sys
from functools import lru_cache
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]


@lru_cache(maxsize=None)
def _latim():
    return {e["id"]: e for e in json.loads((RAIZ / "fichas" / "latim.json").read_text(encoding="utf-8"))["palavras"]}


@lru_cache(maxsize=None)
def _prefixos():
    return json.loads((RAIZ / "fichas" / "prefixos.json").read_text(encoding="utf-8"))["prefixos"]


def derivar(palavra: str) -> dict:
    from motor import regras
    from motor.escritor import escrever
    e = _latim()[palavra.upper()]
    prefixo = _prefixos().get(e["id"], {}).get("prefixo")
    r = regras.derive(palavra.lower(), e["forma_motor"], prefixo=prefixo)
    passos = [{"forma": escrever(s["form"]), "forma_bruta": s["form"], "regra": s["rule_id"],
               "periodo": s["period"], "decidido_por": "código"} for s in r["steps"]]
    return {"id": e["id"], "latim": e["forma_motor"], "formas": [p["forma"] for p in passos], "passos": passos,
            "final": escrever(r["final_form"]), "final_bruta": r["final_form"], "prefixo": prefixo,
            "notas": r["notas"]}
