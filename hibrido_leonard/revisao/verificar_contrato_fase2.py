"""Audit Phase 2 targets and safeguards without running either phonetic engine.

Writes one new audit record, never overwrites measurements. Validation is
reported only as totals; no predictions, reserved datasets or model calls.
Exit 1 means the existing artifacts still diverge from the current request.
"""

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def ler(caminho):
    return json.loads((RAIZ / caminho).read_text(encoding="utf-8"))


def auditar():
    congelados = {}
    for linha in (RAIZ / "fichas/validacao.sha256").read_text(encoding="utf-8").splitlines():
        if not linha.strip():
            continue
        esperado, caminho = linha.split("  ", 1)
        atual = hashlib.sha256((RAIZ / caminho).read_bytes()).hexdigest()
        if atual != esperado:
            raise SystemExit(f"PARAR: arquivo congelado alterado: {caminho}")
        congelados[caminho] = atual

    cons = ler("fichas/construcao.json")["palavras"]
    val = ler("fichas/validacao.json")["fichas"]
    latim = ler("fichas/latim.json")["palavras"]
    overlay = ler("fichas/contaminadas_fase4.json")["palavras"]
    metas = (RAIZ / "metas/test_metas.py").read_text(encoding="utf-8")
    av = (RAIZ / "avaliacao.py").read_text(encoding="utf-8")
    excluidas = [e for p in cons for e in p["excluidas"] if e.get("tipo") == "fora_da_medida"]
    latim_cons = [p for p in latim if p["grupo"] == "construcao"]
    incertas = sum(v["quantidade"] == "INCERTO" for p in latim_cons for v in p["vogais"])
    contaminadas = sum("contaminada" in f["marcas"] for f in val)
    uniao = sum("contaminada" in f["marcas"] or f["id"] in overlay for f in val)
    finais = sum(p["forma_final"] is not None for p in cons)
    totais = {
        "construcao_palavras": len(cons), "formas_guardadas": sum(len(p["formas"]) for p in cons),
        "finais_com_alvo": finais, "formas_excluidas_por_duvida": len(excluidas),
        "quantidades_incertas_construcao": incertas,
        "palavras_com_quantidade_incerta": sum(p["incertas"] > 0 for p in latim_cons),
        "validacao_fichas": len(val), "validacao_medidas_historicas": sum(f["medida"] for f in val),
        "contaminadas_no_congelado": contaminadas, "contaminadas_com_overlay": uniao,
        "sem_marca_nas_duas_listas": len(val) - uniao,
        "analogicas_com_alvo_moderno": sum("refeita_por_analogia" in f["marcas"] for f in val),
    }
    falhas = []
    if len(cons) != 24 or finais != 24:
        falhas.append("FINAIS_INCOMPLETOS: exigidos 24 alvos finais; nao reduzir a meta 20/24")
    if "test_meta_forma_final_19_de_23" in metas:
        falhas.append("META_HISTORICA: teste existente exige 19/23 em vez de 20/24")
    if excluidas:
        falhas.append("FORMAS_EXCLUIDAS: duvidas de transcricao retiradas da medida historica")
    if re.search(r'"taxa":\s*s\("acertos"\)\s*/\s*\(s\("acertos"\)\s*\+\s*s\("erros"\)\)', av):
        falhas.append("DENOMINADOR_REDUZIDO: taxa historica nao inclui todas as perdas")
    if incertas:
        falhas.append("QUANTIDADES_INCERTAS: entrada historica forma_motor presume breve (D-13)")
    if uniao != contaminadas:
        falhas.append("CONTAMINACAO_SEPARADA: executor precisa considerar a uniao das marcas")
    if totais["analogicas_com_alvo_moderno"]:
        falhas.append("ALVOS_ANALOGICOS: revisar contra o resultado fonetico exigido pela fonte")
    return {
        "tipo": "auditoria_de_contrato_sem_avaliacao_fonetica",
        "totais": totais, "falhas": falhas, "congelados_sha256": congelados,
        "avaliacao_validacao_executada": False, "dev_ou_test_abertos": False,
        "modelo_consultado": False,
    }


def main():
    resultado = auditar()
    agora = datetime.now(timezone.utc)
    resultado["quando"] = agora.isoformat()
    caminho = RAIZ / "medicoes" / f"auditoria_contrato_fase2_{agora:%Y%m%dT%H%M%S%fZ}.json"
    with caminho.open("x", encoding="utf-8", newline="\n") as arquivo:
        json.dump(resultado, arquivo, ensure_ascii=False, indent=2)
        arquivo.write("\n")
    print(json.dumps(resultado["totais"], ensure_ascii=False))
    for falha in resultado["falhas"]:
        print(falha)
    print(f"congelados iguais: {len(resultado['congelados_sha256'])}")
    print(f"registro: {caminho.relative_to(RAIZ).as_posix()}")
    return int(bool(resultado["falhas"]))


if __name__ == "__main__":
    raise SystemExit(main())
