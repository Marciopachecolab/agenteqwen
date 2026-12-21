"""The engine against the faithful copy of Loop 6 (DECISOES.md D-14).

  - the recorded reference is the original Loop 6 output (checked again here);
  - every word that changed since is declared in motor/mudancas.json under the correction that
    explains it, and its first different step is in a rule of that correction.
"""

import json
import sys
from pathlib import Path

from motor import comparacao

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ.parent / "qwen14" / "projeto_093a6d8"))


def test_referencia_e_a_saida_do_loop6():
    from src import rule_engine as loop6
    for k, r in comparacao.referencia().items():
        o = loop6.derive(k.lower(), r["latim"])
        assert [(s["form"], s["rule_id"]) for s in o["steps"]] == [(p["forma"], p["regra"]) for p in r["passos"]], k


def test_toda_mudanca_explicada():
    difs = comparacao.diferencas()
    ruins = comparacao.inesperadas(difs)
    assert not ruins, f"mudanças inesperadas: {ruins}; todas: {sorted(difs)}"


def test_declaradas_mudaram_mesmo():
    difs = comparacao.diferencas()
    for c, v in comparacao.declaradas().items():
        for k in v["palavras"]:
            assert k in difs, f"{c} declara {k}, que não mudou"
