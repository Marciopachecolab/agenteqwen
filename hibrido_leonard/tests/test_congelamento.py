"""Frozen files (DECISOES.md D-13): any change needs a reason, a record in DECISOES.md and the
two measurements, before and after. This test fails as soon as one of them changes."""

import hashlib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CONGELADOS = {"fichas/validacao.json", "fichas/latim.json", "avaliacao.py", "motor/notacao.py",
              "fichas/curadoria.json", "fichas/curadoria_validacao.json", "fichas/curadoria_latim.json"}


def _registro():
    linhas = (RAIZ / "fichas" / "validacao.sha256").read_text(encoding="utf-8").splitlines()
    return {caminho: h for h, caminho in (ln.split("  ", 1) for ln in linhas if ln.strip())}


def test_lista_congelada_completa():
    assert set(_registro()) == CONGELADOS


def test_arquivos_congelados_sem_mudanca():
    for caminho, h in _registro().items():
        assert hashlib.sha256((RAIZ / caminho).read_bytes()).hexdigest() == h, f"mudou: {caminho}"
