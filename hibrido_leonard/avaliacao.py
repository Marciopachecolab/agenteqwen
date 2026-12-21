"""Measuring a derivation against the skill's worked examples (Phase 2 metric).

Equality is the Loop 6 evaluator's step_similarity == 1.0 (qwen14/projeto_093a6d8/src/
evaluation.py, imported read-only, not changed): omitted Latin length is accepted; stress,
other marks and the tie must match. A form with optional parts ( ) counts as each reading.

For one word:
  - the skill's forms after the Latin one, consecutive repeats merged (as the evaluator's
    merge_repeated_steps does), are the targets;
  - a hit is a target matched in the right order: longest common subsequence with the
    engine's forms;
  - a target missed is "resumida" when the skill wrote it as more than one change at once
    (mark "resumo"), "suspeita" when its target waits for the user's decision, else "erro";
  - engine forms outside the subsequence are "etapas a mais";
  - taxa = acertos / (acertos + erros); taxa_bruta = acertos / total.
"""

import importlib.util
import sys
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from motor.notacao import sem_ligacao, variantes  # noqa: E402,F401

_EVAL = RAIZ.parent / "qwen14" / "projeto_093a6d8" / "src" / "evaluation.py"
_spec = importlib.util.spec_from_file_location("loop6_evaluation", _EVAL)
loop6_evaluation = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(loop6_evaluation)

nfc = lambda s: unicodedata.normalize("NFC", s)  # noqa: E731


def igual(pred: str, alvos: list) -> bool:
    return any(loop6_evaluation.step_similarity(pred, a) == 1.0 for a in alvos)


def igual_final(pred: str, alvos: list) -> bool:
    """The modern form, isolated: a final liaison z is optional on either side (D-12)."""
    return igual(pred, alvos) or igual(sem_ligacao(pred), [sem_ligacao(a) for a in alvos])


def _alvos(ficha):
    out, fundidas = [], 0
    for f in ficha["formas"]:
        if f["latim"]:
            continue
        if out and out[-1]["alvo"] == f["alvo"]:
            fundidas += 1
            continue
        out.append(f)
    return out, fundidas


def _lcs(motor, alvos):
    n, m = len(motor), len(alvos)
    t = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            t[i][j] = t[i + 1][j + 1] + 1 if igual(motor[i], alvos[j]["variantes"]) \
                else max(t[i + 1][j], t[i][j + 1])
    pares, i, j = [], 0, 0
    while i < n and j < m:
        if igual(motor[i], alvos[j]["variantes"]) and t[i][j] == t[i + 1][j + 1] + 1:
            pares.append((i, j))
            i, j = i + 1, j + 1
        elif t[i + 1][j] >= t[i][j + 1]:
            i += 1
        else:
            j += 1
    return pares


def _classe(f):
    if "resumo" in f["marcas"]:
        return "resumida"
    if "pendente" in f.get("nota", ""):
        return "suspeita"
    return "erro"


def avaliar_palavra(motor: list, ficha: dict) -> dict:
    """motor: the engine's forms, in order, without the Latin start."""
    alvos, fundidas = _alvos(ficha)
    pares = _lcs(motor, alvos)
    achados = {j for _, j in pares}
    usados = {i for i, _ in pares}
    perdidas = [(alvos[j], _classe(alvos[j])) for j in range(len(alvos)) if j not in achados]
    cont = {c: sum(1 for _, k in perdidas if k == c) for c in ("resumida", "suspeita", "erro")}
    acertos = len(pares)
    final_ok = None
    if ficha["forma_final"] is not None:
        final_ok = bool(motor) and igual_final(motor[-1], ficha["variantes_final"])
    return {
        "id": ficha["id"], "total": len(alvos), "acertos": acertos,
        "resumidas": cont["resumida"], "suspeitas": cont["suspeita"], "erros": cont["erro"],
        "etapas_a_mais": len(motor) - len(usados), "repetidas_fundidas": fundidas,
        "taxa": acertos / (acertos + cont["erro"]) if acertos + cont["erro"] else None,
        "taxa_bruta": acertos / len(alvos) if alvos else None,
        "final_ok": final_ok, "final_motor": motor[-1] if motor else None,
        "perdidas": [{"alvo": f["alvo"], "classe": k} for f, k in perdidas],
        "a_mais": [motor[i] for i in range(len(motor)) if i not in usados],
    }


def totais(resultados: list) -> dict:
    s = lambda k: sum(r[k] for r in resultados)  # noqa: E731
    com_final = [r for r in resultados if r["final_ok"] is not None]
    return {
        "palavras": len(resultados), "alvos": s("total"), "acertos": s("acertos"),
        "resumidas": s("resumidas"), "suspeitas": s("suspeitas"), "erros": s("erros"),
        "etapas_a_mais": s("etapas_a_mais"),
        "taxa": s("acertos") / (s("acertos") + s("erros")) if s("acertos") + s("erros") else None,
        "taxa_bruta": s("acertos") / s("total") if s("total") else None,
        "finais_ok": sum(1 for r in com_final if r["final_ok"]), "finais_medidas": len(com_final),
    }


# ---------------- negative cases ----------------

def _primeira_vogal(forma):
    for ch in unicodedata.normalize("NFD", forma.strip("[]")):
        if ch in "aeiouœ":
            return ch
    return None


def checar_negativo(neg: dict, formas: list):
    """formas: [(form, start year or None for the Latin start), ...]. Returns (ok, why)."""
    t = neg["tipo"]
    fs = [(nfc(f), a) for f, a in formas]
    if t == "nunca_contem":
        ruins = [f for f, _ in fs if any(nfc(x) in f for x in neg["textos"])]
        return not ruins, ruins
    if t == "todas_contem":
        ruins = [f for f, _ in fs if nfc(neg["texto"]) not in f]
        return not ruins, ruins
    if t == "ate_ano":
        cedo = [f for f, a in fs if a is None or a <= neg["ano"]]
        if "texto" in neg:
            ruins = [f for f in cedo if nfc(neg["texto"]) not in f]
        else:
            ruins = [f for f in cedo if not f.rstrip("]").endswith(neg["termina"])]
        return not ruins, ruins
    if t == "no_ano":
        cedo = [f for f, a in fs if a is None or a <= neg["ano"]]
        f = cedo[-1]
        ok = ("contem" not in neg or nfc(neg["contem"]) in f) and \
             ("nao_contem" not in neg or nfc(neg["nao_contem"]) not in f)
        return ok, [f]
    if t == "final":
        f = fs[-1][0]
        ok = ("contem" not in neg or nfc(neg["contem"]) in f) and \
             ("nao_contem" not in neg or nfc(neg["nao_contem"]) not in f) and \
             not any(f.rstrip("]").endswith(x) for x in neg.get("nao_termina", []))
        return ok, [f]
    if t == "primeira_vogal":
        ruins = [f for f, _ in fs if _primeira_vogal(f) not in neg["vogais"]]
        return not ruins, ruins
    raise ValueError(f"tipo de negativo desconhecido: {t}")
