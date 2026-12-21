"""Verifica metadados e cobertura da V5, sem inferência nem acesso ao teste reservado."""
import json
from pathlib import Path

from pact_panphon_agent import check_bourciez_alphabet, normalize_nfc
from evaluate_suite_v2 import WORD_EVALUATORS
from avaliador_v5_proposto import WORD_EVALUATORS as CANDIDATE_EVALUATORS


def main():
    suite = json.loads((Path(__file__).parent / "test_suite_v5_40_heldout.json").read_text(encoding="utf8"))
    print("Entradas:", len(suite))
    print("IDs distintos:", len({x['id'] for x in suite}))
    print("Étimos distintos:", len({normalize_nfc(x['latin']) for x in suite}))
    print("Com avaliador V7 ativo:", sum(normalize_nfc(x['latin']) in WORD_EVALUATORS for x in suite))
    print("Com função no avaliador proposto (não validada):", sum(normalize_nfc(x['latin']) in CANDIDATE_EVALUATORS for x in suite))
    for item in suite:
        issues = []
        if "reservado" in item.get("block", "").lower():
            issues.append("RESERVADO")
        if normalize_nfc(item["latin"]) not in WORD_EVALUATORS:
            issues.append("SEM AVALIADOR V7")
        if check_bourciez_alphabet(item["latin"]):
            issues.append("ENTRADA INVÁLIDA")
        if any(check_bourciez_alphabet(x) for x in item.get("target_bourciez", [])):
            issues.append("ALVO INVÁLIDO")
        if normalize_nfc(item["latin"]) == normalize_nfc("[lḗgem]") and "[Rwá]" in item.get("target_bourciez", []):
            issues.append("ALVO [Rwá] DIVERGENTE DE LOI")
        if issues:
            print(f"{item['id']:2} {item['latin']} -> {item['target']}: {', '.join(issues)}")
    print("A existência de uma função e o rótulo heldout não certificam correção ou independência.")


if __name__ == "__main__":
    main()
