"""Audita a estrutura da proposta V7. Não executa o modelo nem certifica as fontes."""
import json
from collections import Counter
from pathlib import Path

from evaluate_suite_v2 import WORD_EVALUATORS, normalize_nfc
from pact_panphon_agent import check_bourciez_alphabet

SPEC = Path(__file__).parent / "propostas_v7" / "test_suite_v7_auditada_spec.json"
KNOWN_LOCAL_EXPOSURE = {
    "[widḗre]": "VIDERE: citado em regras e registros do projeto",
    "[wĭrtū́tem]": "VIRTUTEM: derivação marcada como exposta na fase 4",
    "[bāsĭáre]": "BASIARE: caso usado em discussão de regras",
    "[negáre]": "NEGARE: marcada como contaminada e refeita por analogia",
    "[prĕ́kat]": "PRECAT: marcada por exposição de família",
    "[pŏ́stĭŭs]": "POSTIUS: cadeia discutida no projeto",
    "[lŏ́kŭm]": "LOCUM: usado em medição de construção",
    "[ámant]": "AMANT: usado em medição de construção",
}


def audit_spec(path=SPEC):
    raw = json.loads(path.read_text(encoding="utf8"))
    words = raw["words"]
    missing_predicates = []
    for word in words:
        for stage in word.get("required_ordered_stages", []):
            if not stage.get("must_contain_any") and not stage.get("must_not_contain_end"):
                missing_predicates.append({"id": word["id"], "target": word["target"], "stage": stage.get("stage")})
    exposed = [{"id": w["id"], "target": w["target"], "reason": KNOWN_LOCAL_EXPOSURE[normalize_nfc(w["latin"])]}
               for w in words if w.get("partition") == "candidate_pending_local_audit"
               and normalize_nfc(w["latin"]) in KNOWN_LOCAL_EXPOSURE]
    return {
        "words": len(words), "distinct_ids": len({w['id'] for w in words}),
        "distinct_latin": len({normalize_nfc(w['latin']) for w in words}),
        "partitions_declared": dict(Counter(w.get("partition", "ausente") for w in words)),
        "active_evaluators": sum(normalize_nfc(w["latin"]) in WORD_EVALUATORS for w in words),
        "invalid_inputs": [{"id": w["id"], "error": check_bourciez_alphabet(w["latin"])}
                           for w in words if check_bourciez_alphabet(w["latin"])],
        "stages_without_predicates": missing_predicates,
        "candidate_exposure_evidence": exposed,
        "positive_cases_with_real_trace": sum(isinstance(w.get("validation_cases", {}).get("positive_expectation", {}).get("trace"), list) for w in words),
        "forbidden_shortcuts_are_text_only": sum(isinstance(w.get("forbidden_shortcuts"), str) for w in words),
        "note": "Contagem estrutural, não validação histórica ou de independência; registros locais adicionais podem conter outras exposições."
    }


if __name__ == "__main__":
    print(json.dumps(audit_spec(), ensure_ascii=False, indent=2))
