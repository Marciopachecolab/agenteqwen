"""The one measurement of the validation set (DECISOES.md D-13), with the original Loop 6 rule
engine (unchanged, read-only) and the Latin input of fichas/latim.json (forma_motor).

Only totals are computed for the output: overall, clean, contaminated, rebuilt by analogy, with
asterisk, with INCERTO. Nothing per word is written or printed; the engine's own output is
discarded. Refuses to run if the frozen files changed or if a measurement already exists.

Run: python -X utf8 -B medicoes/medir_validacao.py
"""

import contextlib
import datetime
import hashlib
import io
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
LOOP6 = RAIZ.parent / "qwen14" / "projeto_093a6d8"
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(LOOP6))


def conferir_congelamento():
    reg = (RAIZ / "fichas" / "validacao.sha256").read_text(encoding="utf-8").splitlines()
    for ln in reg:
        h, caminho = ln.split("  ", 1)
        if hashlib.sha256((RAIZ / caminho).read_bytes()).hexdigest() != h:
            raise SystemExit(f"arquivo congelado mudou: {caminho}; não meço")
    return hashlib.sha256((RAIZ / "fichas" / "validacao.sha256").read_bytes()).hexdigest()


def main():
    if list((RAIZ / "medicoes").glob("validacao_unica_*.json")):
        raise SystemExit("a validação já foi medida uma vez; não meço de novo")
    selo = conferir_congelamento()
    import avaliacao as av
    from src import rule_engine as loop6

    fichas = [f for f in json.loads((RAIZ / "fichas" / "validacao.json").read_text(encoding="utf-8"))["fichas"]
              if f["medida"] and f["estado"] == "ok"]
    lat = {e["id"]: e for e in json.loads((RAIZ / "fichas" / "latim.json").read_text(encoding="utf-8"))["palavras"]}
    grupos = {"geral": [], "limpas": [], "contaminadas": [], "refeitas": [], "com_asterisco": [], "com_incerto": []}
    erros_motor = 0
    for f in fichas:
        e = lat[f["id"]]
        try:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                r = loop6.derive(f["id"].lower(), e["forma_motor"])
            final = r["steps"][-1]["form"] if r["steps"] else r.get("latin_form")
            ok = bool(final) and av.igual_final(final, f["variantes"])
        except Exception:  # noqa: BLE001 - counted, never shown per word
            ok, erros_motor = False, erros_motor + 1
        m = set(f["marcas"])
        grupos["geral"].append(ok)
        if not m & {"contaminada", "refeita_por_analogia", "asterisco"}:
            grupos["limpas"].append(ok)
        if "contaminada" in m:
            grupos["contaminadas"].append(ok)
        if "refeita_por_analogia" in m:
            grupos["refeitas"].append(ok)
        if "asterisco" in m:
            grupos["com_asterisco"].append(ok)
        if e["incertas"] or e["tonica"]["estado"] != "ok":
            grupos["com_incerto"].append(ok)
    totais = {g: {"medidas": len(v), "acertos": sum(v), "taxa": round(sum(v) / len(v), 3) if v else None}
              for g, v in grupos.items()}
    saida = {"motor": "qwen14/projeto_093a6d8/src/rule_engine.py (Loop 6, sem alteração)",
             "latim": "fichas/latim.json, forma_motor", "comparacao": "forma final, avaliacao.igual_final",
             "selo_congelamento_sha256": selo,
             "quando": datetime.datetime.now(datetime.timezone.utc).isoformat(),
             "erros_do_motor": erros_motor, "totais": totais}
    carimbo = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    arq = RAIZ / "medicoes" / f"validacao_unica_{carimbo}.json"
    arq.write_text(json.dumps(saida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    for g, t in totais.items():
        print(f"{g:14} {t['acertos']:3}/{t['medidas']:3}  taxa {t['taxa']}")
    print(f"erros do motor (contados como falha): {erros_motor}")
    print(f"gravado: medicoes/{arq.name}")


if __name__ == "__main__":
    main()
