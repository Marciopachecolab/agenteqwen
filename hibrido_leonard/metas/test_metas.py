"""Phase targets. They fail until the hibrido_leonard engine exists (Phase 3 on).

  - 24 worked examples: final form >= 19/23 (AMATUM has none: DECISOES.md D-11);
  - intermediate forms: taxa >= 0.80 (hits in order / (hits + errors); "resumida" and pending
    "suspeita" forms are counted apart, never as hits);
  - validation: final form >= 0.60 over the fichas with a pronunciation, measured once, on the
    frozen files only (fichas/validacao.sha256, D-13); a final liaison z is optional (D-12).
Run: python -X utf8 -B -m pytest metas -q -p no:cacheprovider
"""

import hashlib
import json
from pathlib import Path

import avaliacao as av

RAIZ = Path(__file__).resolve().parents[1]


def _derivar():
    from motor.derivacao import derivar  # does not exist before Phase 3
    return derivar


def _medir_construcao():
    derivar = _derivar()
    cons = json.loads((RAIZ / "fichas" / "construcao.json").read_text(encoding="utf-8"))["palavras"]
    return av.totais([av.avaliar_palavra(derivar(p["id"].lower())["formas"], p) for p in cons])


def test_meta_forma_final_19_de_23():
    t = _medir_construcao()
    assert t["finais_medidas"] == 23
    assert t["finais_ok"] >= 19


def test_meta_intermediarias_80():
    assert _medir_construcao()["taxa"] >= 0.80


def test_meta_validacao_60():
    congelado = RAIZ / "fichas" / "validacao.sha256"
    assert congelado.exists(), "validação ainda não congelada"
    for ln in congelado.read_text(encoding="utf-8").splitlines():   # every frozen file (D-13)
        h, caminho = ln.split("  ", 1)
        assert hashlib.sha256((RAIZ / caminho).read_bytes()).hexdigest() == h, f"mudou: {caminho}"
    arq = RAIZ / "fichas" / "validacao.json"
    derivar = _derivar()
    fichas = [f for f in json.loads(arq.read_text(encoding="utf-8"))["fichas"] if f["medida"] and f["estado"] == "ok"]
    certos = sum(av.igual_final(derivar(f["id"].lower())["formas"][-1], f["variantes"]) for f in fichas)
    assert certos / len(fichas) >= 0.60
