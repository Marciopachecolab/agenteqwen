from __future__ import annotations

import argparse
import json
import unicodedata
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple


# ============================================================================
# 1. UTILITÁRIOS UNICODE, PARTIÇÕES E FORMAS FINAIS DE REFERÊNCIA (BOURCIEZ)
# ============================================================================

IPA_FORBIDDEN = set("ɛɔʃʒɲŋʎʁɥəˈː")
VOWEL_BASES = set("aeiouyœæ")


def normalize_nfc(text: str) -> str:
    return unicodedata.normalize("NFC", text.strip())


def strip_brackets(form: str) -> str:
    return normalize_nfc(form).strip("[]()")


def segment_bourciez_tokens(form: str) -> List[str]:
    clean = strip_brackets(form)
    nfd = unicodedata.normalize("NFD", clean)
    tokens: List[str] = []
    for ch in nfd:
        if unicodedata.combining(ch):
            if tokens:
                tokens[-1] += ch
            else:
                tokens.append(ch)
        else:
            tokens.append(ch)
    return [unicodedata.normalize("NFC", t) for t in tokens]


def count_tonic_vowels(form: str) -> int:
    return sum(
        1 for tok in segment_bourciez_tokens(form)
        if "\u0301" in unicodedata.normalize("NFD", tok)
    )


def has_forbidden_ipa(form: str) -> List[str]:
    return sorted({ch for ch in form if ch in IPA_FORBIDDEN})


def has_nasal_vowel(form: str) -> bool:
    """Verifica se há vogal (não consoante) marcada com til de nasalização."""
    for tok in segment_bourciez_tokens(form):
        nfd = unicodedata.normalize("NFD", tok)
        if "\u0303" in nfd and nfd[0] in VOWEL_BASES:
            return True
    return False


# Separação estrita entre palavras usadas no desenvolvimento, híbrido, reservadas e candidatas
KNOWN_DEV_WORDS = {
    normalize_nfc(w) for w in (
        "[bonitáte]", "[púṅnos]", "[kálĭdu]", "[rége]",
        "[kantáre]", "[pekkátos]", "[kínĕrem]", "[meliṓrem]",
    )
}
KNOWN_PRIOR_HIBRIDO_WORDS = {
    normalize_nfc(w) for w in (
        "[sapiátis]", "[komměátŭm]", "[púṅktŭm]",
        "[wolére]", "[honṓrem]", "[plakére]", "[ratiónem]",
        "[genúkŭlos]", "[prehensiṓnem]", "[matū́rum]",
        "[nŏ́ktem]", "[ŏ́kŭlŭm]", "[mákŭlam]", "[wĭgĭláre]",
        "[náusĕam]", "[reΦúsat]", "[kōnsĭ́lĭŭm]", "[kīwĭtátem]",
    )
}
KNOWN_RESERVED_HIBRIDO_WORDS = {
    normalize_nfc(w) for w in ("[mansĭṓnem]", "[ĭngĕ́nĭŭm]")
}


def classify_partition(
    latin_nfc: str,
    block: str,
    extra_partition_map: Optional[Dict[str, str]] = None,
) -> str:
    if extra_partition_map and latin_nfc in extra_partition_map:
        return extra_partition_map[latin_nfc]
    if latin_nfc in KNOWN_DEV_WORDS or block == "A_dev":
        return "dev"
    if latin_nfc in KNOWN_PRIOR_HIBRIDO_WORDS:
        return "prior_hibrido"
    if latin_nfc in KNOWN_RESERVED_HIBRIDO_WORDS or block == "H_reservado_sem_execucao":
        return "reserved_hibrido"
    return "candidate_pending_local_audit"


# Formas finais aceitas na tradição Bourciez / Léonard (2019) — todas em NFC, sem parênteses internos
EXPECTED_FINAL_BOURCIEZ: Dict[str, List[str]] = {
    normalize_nfc(k): [normalize_nfc(v) for v in vals]
    for k, vals in {
        # Bloco A_dev
        "[bonitáte]": ["[bõtẹ́]"],
        "[púṅnos]": ["[pwę̃́]", "[pwẹ̃́]", "[pwę̃]", "[pwẹ̃]"],
        "[kálĭdu]": ["[šọ́]"],
        "[rége]": ["[Rwá]", "[rwá]"],
        # Bloco B_bench
        "[kabállum]": ["[šœvál]", "[še̥vál]", "[švál]"],
        "[wī́tam]": ["[ví]"],
        "[pĕ́dem]": ["[pyẹ́]"],
        "[fĕ́rrum]": ["[fę́R]", "[fę́r]"],
        # Bloco C_sC
        "[blastemáre]": ["[blāmẹ́]", "[blāmẹ́R]", "[blamẹ́]"],
        "[tĕ́stam]": ["[tę́t]", "[tę̄́t]"],
        "[spū́sam]": ["[epúz]", "[ẹpúz]"],
        "[másle]": ["[mál]", "[māl]"],
        # Bloco D_palat
        "[kḗram]": ["[síR]", "[sír]"],
        "[gámbam]": ["[žã́b]"],
        "[kárum]": ["[šę́R]", "[šę́r]"],
        "[kárrum]": ["[šáR]", "[šár]"],
        # Bloco E_agreg (CORRIGIDO: loi = [lwá], sem [Rwá])
        "[laksáre]": ["[lęsẹ́]", "[lẹsẹ́]"],
        "[lḗgem]": ["[lwá]"],
        "[sapiátis]": ["[sašẹ́]"],
        "[komměátŭm]": ["[kõžẹ́]"],
        # Bloco F_edge
        "[púṅktŭm]": ["[pwę̃́]", "[pwẹ̃́]", "[pwę̃]", "[pwẹ̃]"],
        "[matū́rum]": ["[mǘR]", "[mǘr]"],
        # Bloco G_heldout_leonard
        "[wolére]": ["[vulwáR]", "[vulwár]"],
        "[honṓrem]": ["[onœ́R]", "[onœ́r]"],
        "[plakére]": ["[plęzíR]", "[plẹzíR]", "[plęzír]"],
        "[ratiónem]": ["[Ręzṍ]", "[ręzṍ]"],
        "[gentíles]": ["[žãtí]", "[žãtíz]"],
        "[genúkŭlos]": ["[žœnú]", "[žœnúz]"],
        "[prehensiṓnem]": ["[pRizṍ]", "[prizṍ]"],
        # Bloco H_reservado_sem_execucao
        "[mansĭṓnem]": ["[męzṍ]", "[mẹzṍ]"],
        "[ĭngĕ́nĭŭm]": ["[ãžę̃́]"],
    }.items()
}


@dataclass
class CheckResult:
    name: str
    status: str  # "PASSED" | "FAILED" | "NOT_REACHED"
    detail: str

    @property
    def passed(self) -> bool:
        return self.status == "PASSED"


@dataclass
class WordEvaluation:
    latin: str
    target: str
    block: str
    partition: str
    focus: str
    run_id: int
    submitted: bool
    turns_used: int
    trace_steps: int
    estimated_overhead_turns: int
    structural_ok: bool
    final_form_match: bool
    completed_word_pass: bool
    philological_score: float
    checks: List[CheckResult] = field(default_factory=list)


# ============================================================================
# 2. CARREGAMENTO DA ESPECIFICAÇÃO DA SUÍTE (V2-V6 E V7 AUDITADA)
# ============================================================================

def load_suite_spec(
    suite_path: Optional[Path],
) -> Tuple[
    Dict[str, List[str]],
    Dict[str, str],
    Dict[str, List[Dict[str, Any]]],
    List[Dict[str, Any]],
]:
    """
    Lê tanto listas simples (V2-V6) quanto o formato estruturado da V7
    ({"metadata": ..., "words": [...]}), retornando:
      - expected_map: latin_nfc -> lista de target_bourciez
      - partition_map: latin_nfc -> partition explícita
      - stages_map: latin_nfc -> required_ordered_stages
      - words_list: lista bruta de entradas de palavras
    """
    expected_map: Dict[str, List[str]] = {}
    partition_map: Dict[str, str] = {}
    stages_map: Dict[str, List[Dict[str, Any]]] = {}
    words_list: List[Dict[str, Any]] = []

    if suite_path is None or not suite_path.exists():
        return expected_map, partition_map, stages_map, words_list

    with suite_path.open("r", encoding="utf-8") as sf:
        raw = json.load(sf)

    if isinstance(raw, dict) and "words" in raw:
        words_list = list(raw["words"])
    elif isinstance(raw, list):
        words_list = raw

    for item in words_list:
        lat_nfc = normalize_nfc(str(item.get("latin", "")))
        if not lat_nfc:
            continue
        if "target_bourciez" in item:
            expected_map[lat_nfc] = [normalize_nfc(str(x)) for x in item["target_bourciez"]]
        if "partition" in item:
            partition_map[lat_nfc] = str(item["partition"])
        if "required_ordered_stages" in item and isinstance(item["required_ordered_stages"], list):
            stages_map[lat_nfc] = item["required_ordered_stages"]

    return expected_map, partition_map, stages_map, words_list


# ============================================================================
# 3. VERIFICAÇÃO ESTRUTURAL, CONSISTÊNCIA FINAL E BACKTRACK
# ============================================================================

def check_trace_structure_and_backtrack(
    record: Dict[str, Any],
    latin_nfc: str,
    extra_expected_map: Optional[Dict[str, List[str]]] = None,
) -> List[CheckResult]:
    results: List[CheckResult] = []
    trace: List[Dict[str, Any]] = record.get("trace", [])
    submitted = bool(record.get("submitted", False))
    turns_used = int(record.get("turns_used", 0))

    if not trace:
        return [CheckResult("trace_non_empty", "FAILED", "Trace vazio.")]

    # 1. Monotonicidade temporal
    mono_ok = True
    mono_err = ""
    for i in range(1, len(trace)):
        prev_c = float(trace[i - 1]["century_val"])
        curr_c = float(trace[i]["century_val"])
        if curr_c < prev_c:
            mono_ok = False
            mono_err = (
                f"Retrocesso não resolvido na etapa {i}: "
                f"{trace[i - 1]['century_label']} ({prev_c}) -> {trace[i]['century_label']} ({curr_c})"
            )
            break
    results.append(
        CheckResult(
            "chronology_monotonic",
            "PASSED" if mono_ok else "FAILED",
            "Ordem cronológica crescente preservada." if mono_ok else mono_err,
        )
    )

    # 2. Notação Bourciez e acento tônico único
    bourciez_ok = True
    bourciez_errs: List[str] = []
    for i, step in enumerate(trace):
        form = normalize_nfc(str(step.get("form", "")))
        bad_ipa = has_forbidden_ipa(form)
        if bad_ipa:
            bourciez_ok = False
            bourciez_errs.append(f"etapa {i} ({form}): IPA proibido {bad_ipa}")
        if count_tonic_vowels(form) != 1:
            bourciez_ok = False
            bourciez_errs.append(f"etapa {i} ({form}): != 1 vogal tônica")
        if i > 0 and form == normalize_nfc(str(trace[i - 1].get("form", ""))):
            bourciez_ok = False
            bourciez_errs.append(f"etapa {i}: passo no-op idêntico ao anterior")
    results.append(
        CheckResult(
            "bourciez_and_prosody",
            "PASSED" if bourciez_ok else "FAILED",
            "Notação Bourciez e prosódia válidas em todas as etapas." if bourciez_ok else "; ".join(bourciez_errs),
        )
    )

    # 3. Consistência entre final_form declarado e trace[-1]["form"]
    trace_last_nfc = normalize_nfc(str(trace[-1].get("form", "")))
    declared_final_raw = record.get("final_form")
    declared_final_nfc = normalize_nfc(str(declared_final_raw)) if declared_final_raw is not None else ""
    if declared_final_nfc and declared_final_nfc != trace_last_nfc:
        results.append(
            CheckResult(
                "final_form_matches_trace_end",
                "FAILED",
                f"Divergência entre final_form ({declared_final_nfc}) e última etapa do trace ({trace_last_nfc}).",
            )
        )
        consistent_final = False
    else:
        results.append(
            CheckResult(
                "final_form_matches_trace_end",
                "PASSED",
                f"final_form consistente com trace[-1] ({trace_last_nfc}).",
            )
        )
        consistent_final = True

    # 4. Trava de submissão no francês moderno
    applied_steps = max(0, len(trace) - 1)
    last_c = float(trace[-1].get("century_val", -2.0))
    if submitted:
        sub_ok = applied_steps >= 3 and last_c >= 17.0
        sub_msg = (
            f"Submetido em {trace[-1].get('century_label')} com {applied_steps} etapas."
            if sub_ok
            else f"Submissão inválida: {applied_steps} etapas, século final {last_c}."
        )
    else:
        sub_ok = False
        sub_msg = f"Não submetido após {turns_used} turnos (parou em {trace[-1].get('century_label')} {trace_last_nfc})."
    results.append(CheckResult("submission_complete", "PASSED" if sub_ok else "FAILED", sub_msg))

    # 5. Comparação da forma final em Bourciez (usando trace_last_nfc e exigindo consistência)
    expected_forms = list(EXPECTED_FINAL_BOURCIEZ.get(latin_nfc, []))
    if extra_expected_map and latin_nfc in extra_expected_map:
        expected_forms = [normalize_nfc(f) for f in extra_expected_map[latin_nfc]]

    if not submitted:
        results.append(
            CheckResult(
                "final_form_match",
                "NOT_REACHED",
                f"Derivação incompleta (parou em {trace_last_nfc}); esperado {expected_forms}.",
            )
        )
    elif not consistent_final:
        results.append(
            CheckResult(
                "final_form_match",
                "FAILED",
                f"final_form ({declared_final_nfc}) não corresponde à última etapa ({trace_last_nfc}).",
            )
        )
    elif not expected_forms:
        results.append(
            CheckResult("final_form_match", "FAILED", f"Sem forma final de referência cadastrada para {latin_nfc}.")
        )
    else:
        matched = trace_last_nfc in expected_forms
        results.append(
            CheckResult(
                "final_form_match",
                "PASSED" if matched else "FAILED",
                f"Forma final {trace_last_nfc} corresponde à referência {expected_forms}."
                if matched
                else f"Forma final {trace_last_nfc} diverge da referência {expected_forms}.",
            )
        )

    # 6. Contabilidade de overhead (rejeições + BACKTRACK)
    expected_min_turns = applied_steps + (1 if submitted else 0)
    overhead = max(0, turns_used - expected_min_turns)
    invalid_branches = record.get("invalid_branches", [])
    results.append(
        CheckResult(
            "backtrack_and_retry_overhead",
            "PASSED",
            f"Etapas líquidas={applied_steps}, turnos={turns_used}, turnos extras={overhead}"
            + (f", ramos invalidados={len(invalid_branches)}" if invalid_branches else ""),
        )
    )
    return results


# ============================================================================
# 4. AVALIADOR DINÂMICO DE ETAPAS ORDENADAS (SPEC V7) + AVALIADORES LEGADOS
# ============================================================================

def _find_step(
    trace: List[Dict[str, Any]],
    predicate: Callable[[Dict[str, Any]], bool],
    min_idx: int = 1,
) -> Optional[Tuple[int, Dict[str, Any]]]:
    for idx in range(max(1, min_idx), len(trace)):
        if predicate(trace[idx]):
            return idx, trace[idx]
    return None


def _stage_check(
    name: str,
    condition: bool,
    ok_msg: str,
    fail_msg: str,
    submitted: bool,
    max_c: float,
    required_min_century: float,
) -> CheckResult:
    if condition:
        return CheckResult(name, "PASSED", ok_msg)
    if not submitted and max_c < required_min_century:
        return CheckResult(
            name,
            "NOT_REACHED",
            f"Percurso interrompido no séc. {max_c:.1f} antes da janela esperada (>= {required_min_century:.1f}).",
        )
    return CheckResult(name, "FAILED", fail_msg)


def _negative_guard_check(
    name: str,
    prerequisite_ok: bool,
    violation_found: bool,
    ok_msg: str,
    violation_msg: str,
    missing_prereq_msg: str,
    submitted: bool,
    max_c: float,
    required_min_century: float,
) -> CheckResult:
    """Guarda negativo estrito: nunca aprova rastro parado antes da janela ou sem pré-requisito."""
    if violation_found:
        return CheckResult(name, "FAILED", violation_msg)
    if not submitted and max_c < required_min_century:
        return CheckResult(
            name,
            "NOT_REACHED",
            f"Percurso interrompido no séc. {max_c:.1f} antes da janela do fenômeno (>= {required_min_century:.1f}).",
        )
    if not prerequisite_ok:
        return CheckResult(name, "FAILED", missing_prereq_msg)
    return CheckResult(name, "PASSED", ok_msg)


def eval_from_ordered_stages(
    trace: List[Dict[str, Any]],
    submitted: bool,
    max_c: float,
    stages: List[Dict[str, Any]],
) -> List[CheckResult]:
    """
    Avalia qualquer palavra com `required_ordered_stages` definido no JSON da suíte
    (ex.: todas as 40 palavras de `test_suite_v7_auditada_spec.json`), garantindo
    ordem estrita entre etapas (idx > prev_idx >= 1), janela cronológica e marcas.
    """
    checks: List[CheckResult] = []
    prev_idx = 0

    for st in stages:
        st_name = str(st.get("stage", "unnamed_stage"))
        desc = str(st.get("desc", st_name))
        win = st.get("window", [-2.0, 18.5])
        lo, hi = float(win[0]), float(win[1])
        must_any = [normalize_nfc(str(x)) for x in st.get("must_contain_any", [])]
        must_not_end = st.get("must_not_contain_end")
        must_not_end_nfc = normalize_nfc(str(must_not_end)) if must_not_end is not None else None

        def _matches(step: Dict[str, Any]) -> bool:
            c_val = float(step.get("century_val", -99.0))
            if not (lo <= c_val <= hi):
                return False
            body = strip_brackets(str(step.get("form", "")))
            if must_any and not any(sub in body for sub in must_any):
                return False
            if must_not_end_nfc and body.endswith(must_not_end_nfc):
                return False
            return True

        hit = _find_step(trace, _matches, min_idx=prev_idx + 1)
        if hit is not None:
            prev_idx = hit[0]
            checks.append(
                CheckResult(
                    f"stage_{st_name}",
                    "PASSED",
                    f"{desc} detectado na etapa {hit[0]} ({hit[1].get('century_label')} {hit[1].get('form')}).",
                )
            )
        elif not submitted and max_c < lo:
            checks.append(
                CheckResult(
                    f"stage_{st_name}",
                    "NOT_REACHED",
                    f"Percurso interrompido no séc. {max_c:.1f} antes da janela [{lo:.1f}, {hi:.1f}] ({desc}).",
                )
            )
        else:
            checks.append(
                CheckResult(
                    f"stage_{st_name}",
                    "FAILED",
                    f"Etapa obrigatória '{st_name}' ({desc}) ausente ou fora da janela [{lo:.1f}, {hi:.1f}] após etapa {prev_idx}.",
                )
            )

    return checks


# --- Avaliadores legados para suítes V2-V5 ---

def eval_vitam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    checks: List[CheckResult] = []
    idx_v = _find_step(trace, lambda s: strip_brackets(s["form"]).startswith("v"), min_idx=1)
    checks.append(_stage_check("vitam_w_to_v", idx_v is not None, "Fortificação w > v detectada.", "Faltou w > v.", submitted, max_c, 2.0))

    idx_d = _find_step(trace, lambda s: "d" in strip_brackets(s["form"]) and 3.0 <= float(s["century_val"]) <= 6.0, min_idx=1)
    idx_dh = _find_step(
        trace,
        lambda s: ("δ" in strip_brackets(s["form"]) or "ð" in strip_brackets(s["form"]))
        and 6.0 <= float(s["century_val"]) <= 8.5,
        min_idx=(idx_d[0] + 1) if idx_d else 1,
    )
    idx_loss = _find_step(
        trace,
        lambda s: idx_dh is not None
        and "d" not in strip_brackets(s["form"])
        and "t" not in strip_brackets(s["form"])
        and "δ" not in strip_brackets(s["form"])
        and "ð" not in strip_brackets(s["form"])
        and float(s["century_val"]) >= 9.0,
        min_idx=(idx_dh[0] + 1) if idx_dh else 1,
    )
    chain_ok = idx_d is not None and idx_dh is not None and idx_loss is not None and idx_d[0] < idx_dh[0] < idx_loss[0]
    checks.append(
        _stage_check(
            "vitam_full_dental_chain",
            chain_ok,
            "Cadeia completa t > d (IV) > δ (VI–VIII) > Ø (IX–XI) preservada.",
            f"Cadeia incompleta/fora da janela (d={idx_d is not None}, δ[VI–VIII]={idx_dh is not None}, Ø={idx_loss is not None}).",
            submitted,
            max_c,
            11.0,
        )
    )

    idx_hiatus = _find_step(
        trace,
        lambda s: any(m in strip_brackets(s["form"]) for m in ("e̥", "ə", "e"))
        and "í" in strip_brackets(s["form"])
        and float(s["century_val"]) >= 9.0,
        min_idx=1,
    )
    checks.append(
        _stage_check(
            "vitam_old_french_hiatus",
            idx_hiatus is not None,
            "Hiato [víe̥] formado antes de [ví].",
            "Faltou estágio intermediário com schwa/hiato (/vi.ə/).",
            submitted,
            max_c,
            11.0,
        )
    )
    return checks


def eval_blastemare(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    idx_sm = _find_step(trace, lambda s: "sm" in strip_brackets(s["form"]) or "zm" in strip_brackets(s["form"]), min_idx=1)
    idx_zm = _find_step(trace, lambda s: "zm" in strip_brackets(s["form"]), min_idx=(idx_sm[0] if idx_sm else 1))
    idx_loss_stage1 = _find_step(
        trace,
        lambda s: 10.5 <= float(s["century_val"]) < 13.0
        and "z" not in strip_brackets(s["form"])
        and "s" not in strip_brackets(s["form"])
        and "m" in strip_brackets(s["form"]),
        min_idx=(idx_zm[0] + 1) if idx_zm else 1,
    )
    return [
        _stage_check("blastemare_syncope_contact_sm", idx_sm is not None, "Contato /s.m/ criado.", "Não formou /s.m/.", submitted, max_c, 5.0),
        _stage_check("blastemare_voicing_s_to_z", idx_zm is not None, "Sonorização s > z pré-nasal.", "Faltou sonorização s > z.", submitted, max_c, 11.0),
        _stage_check("blastemare_stage1_loss_11_12c", idx_loss_stage1 is not None, "Queda de /s/ no Estágio 1 (sécs. XI-XII).", "Queda de /s/ fora do Estágio 1.", submitted, max_c, 12.0),
    ]


def eval_testam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    premature_loss = _find_step(trace, lambda s: float(s["century_val"]) < 12.5 and "s" not in strip_brackets(s["form"]), min_idx=1)
    stage2_loss = _find_step(trace, lambda s: float(s["century_val"]) >= 12.5 and "s" not in strip_brackets(s["form"]), min_idx=1)
    return [
        _negative_guard_check(
            "testam_preserve_s_in_stage1",
            prerequisite_ok=(stage2_loss is not None),
            violation_found=(premature_loss is not None),
            ok_msg="Conservou /s/ nos sécs. XI-XII até a queda no Estágio 2.",
            violation_msg=f"Erro: apagou /s/ cedo demais em {premature_loss[1]['century_label']}." if premature_loss else "",
            missing_prereq_msg="Não atingiu a queda de /s/ no Estágio 2.",
            submitted=submitted,
            max_c=max_c,
            required_min_century=13.0,
        ),
        _stage_check("testam_stage2_loss_13c", stage2_loss is not None, "Queda no Estágio 2 (séc. XIII+).", "Não apagou /s/ no Estágio 2.", submitted, max_c, 13.0),
    ]


def eval_spusam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_proth = _find_step(trace, lambda s: strip_brackets(s["form"]).startswith(("i", "ẹ", "e")) and float(s["century_val"]) >= 2.0, min_idx=1)
    long_proth = any(strip_brackets(s["form"]).startswith(("ē", "ẹ̄", "ē")) for s in trace[1:] if float(s["century_val"]) >= 12.0)
    return [
        _stage_check("spusam_prothesis", has_proth is not None, "Prótese vocálica inicial presente.", "Faltou prótese em /sC/.", submitted, max_c, 2.0),
        _negative_guard_check(
            "spusam_no_prothesis_lengthening",
            prerequisite_ok=(has_proth is not None and max_c >= 12.0),
            violation_found=long_proth,
            ok_msg="Sem alongamento compensatório na prótese.",
            violation_msg="Erro: alongou vogal protética.",
            missing_prereq_msg="Prótese ausente antes do séc. XII.",
            submitted=submitted,
            max_c=max_c,
            required_min_century=12.0,
        ),
    ]


def eval_masle(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    epenthesis_found = any(c in strip_brackets(s["form"]) for s in trace[1:] for c in ("stl", "sdl", "tl", "dl"))
    stage1_loss = _find_step(trace, lambda s: 10.5 <= float(s["century_val"]) < 13.0 and "s" not in strip_brackets(s["form"]) and "z" not in strip_brackets(s["form"]), min_idx=1)
    return [
        _negative_guard_check(
            "masle_no_epenthesis_tl_dl",
            prerequisite_ok=(stage1_loss is not None),
            violation_found=epenthesis_found,
            ok_msg="Bloqueio *[TL]/[DL] respeitado até a queda de /s/.",
            violation_msg="Erro: inseriu epêntese em /sl/.",
            missing_prereq_msg="Não atingiu queda de /s/ em /sl/ no Estágio 1.",
            submitted=submitted,
            max_c=max_c,
            required_min_century=12.0,
        ),
        _stage_check("masle_stage1_loss_before_l", stage1_loss is not None, "Queda de /s/ pré-líquida no Estágio 1.", "Faltou queda no Estágio 1.", submitted, max_c, 12.0),
    ]


def eval_bonitate(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    idx_sync = _find_step(trace, lambda s: "nt" in strip_brackets(s["form"]), min_idx=1)
    voiced_nd = any("nd" in strip_brackets(s["form"]) for s in trace[1:])
    return [
        _stage_check("bonitate_syncope_before_sonorisation", idx_sync is not None, "Síncope preservou /nt/.", "Não formou /nt/.", submitted, max_c, 4.2),
        _negative_guard_check(
            "bonitate_t_preserved_voiceless",
            prerequisite_ok=(idx_sync is not None),
            violation_found=voiced_nd,
            ok_msg="/t/ permaneceu surdo após síncope.",
            violation_msg="Erro: sonorizou /t/ > /d/.",
            missing_prereq_msg="Síncope para /nt/ não ocorreu.",
            submitted=submitted,
            max_c=max_c,
            required_min_century=4.2,
        ),
    ]


def eval_pugnos(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_pal_n = _find_step(trace, lambda s: "ṇ" in strip_brackets(s["form"]) or "ɲ" in strip_brackets(s["form"]), min_idx=1)
    has_nasal_out = any(has_nasal_vowel(s["form"]) for s in trace[1:] if float(s["century_val"]) >= 10.0)
    return [
        _stage_check("pugnos_palatal_nasal", has_pal_n is not None, "Palatalização ṅ+n > ṇ.", "Faltou ṇ palatal.", submitted, max_c, 4.0),
        _stage_check("pugnos_nasalization", has_nasal_out, "Nasalização vocálica registrada (til em vogal).", "Faltou nasalização vocálica (ex.: [pwę̃́]).", submitted, max_c, 12.0),
    ]


def eval_calidu(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_sync = _find_step(trace, lambda s: "ld" in strip_brackets(s["form"]) or "łd" in strip_brackets(s["form"]), min_idx=1)
    has_l_voc = _find_step(
        trace,
        lambda s: ("ų" in strip_brackets(s["form"]) or "ọ" in strip_brackets(s["form"]))
        and "l" not in strip_brackets(s["form"])
        and "ł" not in strip_brackets(s["form"]),
        min_idx=(has_sync[0] if has_sync else 1),
    )
    return [
        _stage_check("calidu_early_syncope", has_sync is not None, "Síncope precoce formando ld/łd.", "Faltou síncope precoce.", submitted, max_c, 2.0),
        _stage_check("calidu_l_vocalization", has_l_voc is not None, "Vocalização ł > ų/ọ sem l remanescente.", "Faltou vocalização de ł.", submitted, max_c, 12.0),
    ]


def eval_rege_or_legem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    idx_yod = _find_step(trace, lambda s: "į" in strip_brackets(s["form"]) or "y" in strip_brackets(s["form"]), min_idx=1)
    idx_wa = _find_step(trace, lambda s: "wá" in strip_brackets(s["form"]) or "wẹ" in strip_brackets(s["form"]), min_idx=(idx_yod[0] + 1) if idx_yod else 1)
    return [
        _stage_check("rege_legem_yod_stage", idx_yod is not None, "Estágio intermediário com yod (į/y).", "Faltou yod de coalescência.", submitted, max_c, 6.0),
        _stage_check("rege_legem_oi_wa_stage", idx_wa is not None, "Evolução posterior para wẹ/wá.", "Faltou evolução para wẹ/wá após yod.", submitted, max_c, 13.0),
    ]


def eval_caballum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_pal = _find_step(trace, lambda s: "tš" in strip_brackets(s["form"]) or "š" in strip_brackets(s["form"]), min_idx=1)
    has_v = _find_step(trace, lambda s: "v" in strip_brackets(s["form"]) or "β" in strip_brackets(s["form"]), min_idx=1)
    return [
        _stage_check("caballum_palatalization_k_a", has_pal is not None, "Palatalização k+a > tš > š.", "Faltou k+a.", submitted, max_c, 6.0),
        _stage_check("caballum_lenition_b_to_v", has_v is not None, "Lenição b > β > v.", "Faltou lenição b > v.", submitted, max_c, 6.0),
    ]


def eval_pedem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_diph = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ię", "íę", "yẹ", "yẹ́")), min_idx=1)
    return [_stage_check("pedem_open_syllable_diphthong", has_diph is not None, "Ditongação espontânea de ę́ livre.", "Faltou ditongação ię/yẹ́.", submitted, max_c, 6.0)]


def eval_ferrum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    diph_found = any(x in strip_brackets(s["form"]) for s in trace[1:] for x in ("ię", "íę", "yẹ"))
    degem = _find_step(trace, lambda s: "rr" not in strip_brackets(s["form"]) and "r" in strip_brackets(s["form"]).lower(), min_idx=1)
    return [
        _negative_guard_check(
            "ferrum_blocked_diphthong",
            prerequisite_ok=(degem is not None or max_c >= 6.0),
            violation_found=diph_found,
            ok_msg="Sílaba travada bloqueou ditongação.",
            violation_msg="Erro: ditongou em sílaba travada.",
            missing_prereq_msg="Não atingiu janela de ditongação/degeminação.",
            submitted=submitted,
            max_c=max_c,
            required_min_century=6.0,
        )
    ]


def eval_ceram(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_ts_s = _find_step(trace, lambda s: "ts" in strip_brackets(s["form"]) or strip_brackets(s["form"]).startswith("s"), min_idx=1)
    return [_stage_check("ceram_1st_palatalization", has_ts_s is not None, "1ª palatalização k+e > ts > s.", "Faltou ts/s.", submitted, max_c, 5.0)]


def eval_gambam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_dzh = _find_step(trace, lambda s: "dž" in strip_brackets(s["form"]) or "ž" in strip_brackets(s["form"]), min_idx=1)
    has_nas = any(has_nasal_vowel(s["form"]) for s in trace[1:] if float(s["century_val"]) >= 10.0)
    return [
        _stage_check("gambam_2nd_palatalization", has_dzh is not None, "2ª palatalização g+a > dž > ž.", "Faltou dž/ž.", submitted, max_c, 6.0),
        _stage_check("gambam_nasalization", has_nas, "Nasalização vocálica registrada.", "Faltou nasalização ã.", submitted, max_c, 12.0),
    ]


def eval_carum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_bartsch = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ię", "íę", "ę́")), min_idx=1)
    return [_stage_check("carum_bartsch_open", has_bartsch is not None, "Lei de Bartsch em sílaba livre.", "Faltou Lei de Bartsch.", submitted, max_c, 6.0)]


def eval_carrum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    bartsch_found = any(x in strip_brackets(s["form"]) for s in trace[1:] for x in ("ię", "íę", "ę́"))
    has_pal = _find_step(trace, lambda s: "tš" in strip_brackets(s["form"]) or "š" in strip_brackets(s["form"]), min_idx=1)
    return [
        _negative_guard_check(
            "carrum_bartsch_blocked",
            prerequisite_ok=(has_pal is not None),
            violation_found=bartsch_found,
            ok_msg="Palatalizou k > tš/š e sílaba travada bloqueou Bartsch.",
            violation_msg="Erro: aplicou Bartsch em -rr-.",
            missing_prereq_msg="Faltou palatalização k+a > tš/š.",
            submitted=submitted,
            max_c=max_c,
            required_min_century=6.0,
        )
    ]


def eval_laxare(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_yod = _find_step(trace, lambda s: "ys" in strip_brackets(s["form"]) or "įs" in strip_brackets(s["form"]), min_idx=1)
    has_e = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ę", "ẹ")), min_idx=(has_yod[0] if has_yod else 1))
    return [
        _stage_check("laxare_ks_to_ys", has_yod is not None, "Grupo ks > ys.", "Faltou vocalização ks > ys.", submitted, max_c, 5.0),
        _stage_check("laxare_ai_coalescence", has_e is not None, "Coalescência a+į > ę.", "Faltou monotongação final.", submitted, max_c, 15.0),
    ]


def eval_sapiatis(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_tsh = _find_step(trace, lambda s: "tš" in strip_brackets(s["form"]) or "š" in strip_brackets(s["form"]), min_idx=1)
    return [_stage_check("sapiatis_labial_yod_tsh", has_tsh is not None, "Reforço labial+yod > ptš > š.", "Faltou palatalização.", submitted, max_c, 5.0)]


def eval_commeatum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_ndzh = _find_step(trace, lambda s: "dž" in strip_brackets(s["form"]) or "ž" in strip_brackets(s["form"]), min_idx=1)
    has_nasal = any(has_nasal_vowel(s["form"]) for s in trace[1:] if float(s["century_val"]) >= 10.0)
    return [
        _stage_check("commeatum_my_ndzh", has_ndzh is not None, "Reforço m+y > ndž > ž.", "Faltou ndž.", submitted, max_c, 5.0),
        _stage_check("commeatum_nasal_o", has_nasal, "Nasalização vocálica registrada.", "Faltou nasalização.", submitted, max_c, 12.0),
    ]


def eval_punctum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_yod = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("y", "į", "χ")), min_idx=1)
    has_nasal = any(has_nasal_vowel(s["form"]) for s in trace[1:] if float(s["century_val"]) >= 10.0)
    return [
        _stage_check("punctum_kt_to_yt", has_yod is not None, "Espirantização/vocalização kt > χt > yt.", "Faltou evolução de kt.", submitted, max_c, 5.0),
        _stage_check("punctum_nasal", has_nasal, "Nasalização registrada (til em vogal).", "Faltou nasalização (ex.: [pwę̃́]).", submitted, max_c, 12.0),
    ]


def eval_maturum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    idx_d = _find_step(trace, lambda s: "d" in strip_brackets(s["form"]) or "δ" in strip_brackets(s["form"]), min_idx=1)
    t_dropped = _find_step(trace, lambda s: float(s["century_val"]) >= 10.0 and "t" not in strip_brackets(s["form"]) and "d" not in strip_brackets(s["form"]), min_idx=(idx_d[0] + 1) if idx_d else 1)
    return [_stage_check("maturum_popular_t_loss", idx_d is not None and t_dropped is not None, "Lenição completa t > d/δ > Ø.", "Saltou d/δ ou conservou -t-.", submitted, max_c, 11.0)]


def eval_wolere(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_v = _find_step(trace, lambda s: strip_brackets(s["form"]).startswith(("v", "β")), min_idx=1)
    has_diph = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("éį", "óį", "úę", "wẹ", "wá")), min_idx=1)
    return [
        _stage_check("wolere_w_to_v", has_v is not None, "Espirantização w > β > v.", "Faltou w > v.", submitted, max_c, 4.0),
        _stage_check("wolere_diphthong_oi_wa", has_diph is not None, "Ditongação ẹ́ > óį > wá.", "Faltou cadeia do ditongo.", submitted, max_c, 12.0),
    ]


def eval_honorem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    no_h = _find_step(trace, lambda s: not strip_brackets(s["form"]).startswith("h"), min_idx=1)
    has_oe = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("óų", "éų", "œ")), min_idx=1)
    return [
        _stage_check("honorem_h_loss", no_h is not None, "Queda precoce de h-.", "Manteve h-.", submitted, max_c, 2.0),
        _stage_check("honorem_eu_to_oe", has_oe is not None, "Ditongação ọ́ > óų > œ́.", "Faltou evolução de ọ́.", submitted, max_c, 12.0),
    ]


def eval_plakere(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_dz = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("dz", "z")), min_idx=1)
    has_i = _find_step(trace, lambda s: "í" in strip_brackets(s["form"]) and float(s["century_val"]) >= 6.0, min_idx=(has_dz[0] if has_dz else 1))
    return [
        _stage_check("plakere_k_palatal_sonorisation", has_dz is not None, "Palatalização/sonorização k+e > ydz > yz.", "Faltou ydz/yz.", submitted, max_c, 6.0),
        _stage_check("plakere_bartsch_e_to_i", has_i is not None, "Fechamento ẹ́ > í após palatal.", "Faltou fechamento para í.", submitted, max_c, 8.0),
    ]


def eval_rationem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_dz = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ts", "dz", "z")), min_idx=1)
    has_nas = any(has_nasal_vowel(s["form"]) for s in trace[1:] if float(s["century_val"]) >= 10.0)
    return [
        _stage_check("rationem_ty_palatal_sonorisation", has_dz is not None, "Assibilação/sonorização t+y > ydz > yz.", "Faltou ydz/yz.", submitted, max_c, 6.0),
        _stage_check("rationem_final_nasal", has_nas, "Nasalização final ṍ.", "Faltou nasalização final.", submitted, max_c, 12.0),
    ]


def eval_gentiles(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_zh = _find_step(trace, lambda s: "dž" in strip_brackets(s["form"]) or "ž" in strip_brackets(s["form"]), min_idx=1)
    has_nas = any(has_nasal_vowel(s["form"]) for s in trace[1:] if float(s["century_val"]) >= 10.0)
    return [
        _stage_check("gentiles_g_e_palatalization", has_zh is not None, "Palatalização g+e > dž > ž.", "Faltou dž/ž.", submitted, max_c, 6.0),
        _stage_check("gentiles_nasal_e_to_a", has_nas, "Nasalização ẽ > ã.", "Faltou nasalização.", submitted, max_c, 12.0),
    ]


def eval_genukulos(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_pal_l = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ḷ", "ł", "ų", "ú")), min_idx=1)
    return [_stage_check("genukulos_kl_palatal_and_u", has_pal_l is not None, "Palatalização kl > ḷ e vocalização > ú.", "Faltou evolução de kl.", submitted, max_c, 12.0)]


def eval_prehensionem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    no_ns = _find_step(trace, lambda s: "ns" not in strip_brackets(s["form"]), min_idx=1)
    has_nas = any(has_nasal_vowel(s["form"]) for s in trace[1:] if float(s["century_val"]) >= 10.0)
    return [
        _stage_check("prehensionem_latin_n_loss", no_ns is not None, "Queda latina de n diante de s.", "Manteve ns latino.", submitted, max_c, 1.0),
        _stage_check("prehensionem_final_nasal", has_nas, "Nasalização final ṍ.", "Faltou nasalização final.", submitted, max_c, 12.0),
    ]


def eval_mansionem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    no_ns = _find_step(trace, lambda s: "ns" not in strip_brackets(s["form"]), min_idx=1)
    has_z = _find_step(trace, lambda s: "z" in strip_brackets(s["form"]), min_idx=(no_ns[0] if no_ns else 1))
    has_nas = any(has_nasal_vowel(s["form"]) for s in trace[1:] if float(s["century_val"]) >= 10.0)
    return [
        _stage_check("mansionem_latin_n_loss", no_ns is not None, "Queda latina de n diante de s.", "Manteve ns.", submitted, max_c, 1.0),
        _stage_check("mansionem_sy_to_yz", has_z is not None, "Palatalização/sonorização s+y > yz.", "Faltou yz.", submitted, max_c, 6.0),
        _stage_check("mansionem_final_nasal", has_nas, "Nasalização final ṍ.", "Faltou nasalização final.", submitted, max_c, 12.0),
    ]


def eval_ingenium(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_zh = _find_step(trace, lambda s: "dž" in strip_brackets(s["form"]) or "ž" in strip_brackets(s["form"]), min_idx=1)
    has_nas = any(has_nasal_vowel(s["form"]) for s in trace[1:] if float(s["century_val"]) >= 10.0)
    return [
        _stage_check("ingenium_g_e_palat", has_zh is not None, "Palatalização g+e > dž > ž.", "Faltou dž/ž.", submitted, max_c, 6.0),
        _stage_check("ingenium_nasal", has_nas, "Nasalização vocálica registrada.", "Faltou nasalização.", submitted, max_c, 12.0),
    ]


WORD_EVALUATORS: Dict[str, Callable[[List[Dict[str, Any]], bool, float], List[CheckResult]]] = {
    normalize_nfc(k): v
    for k, v in {
        "[bonitáte]": eval_bonitate,
        "[púṅnos]": eval_pugnos,
        "[kálĭdu]": eval_calidu,
        "[rége]": eval_rege_or_legem,
        "[kabállum]": eval_caballum,
        "[wī́tam]": eval_vitam,
        "[pĕ́dem]": eval_pedem,
        "[fĕ́rrum]": eval_ferrum,
        "[blastemáre]": eval_blastemare,
        "[tĕ́stam]": eval_testam,
        "[spū́sam]": eval_spusam,
        "[másle]": eval_masle,
        "[kḗram]": eval_ceram,
        "[gámbam]": eval_gambam,
        "[kárum]": eval_carum,
        "[kárrum]": eval_carrum,
        "[laksáre]": eval_laxare,
        "[lḗgem]": eval_rege_or_legem,
        "[sapiátis]": eval_sapiatis,
        "[komměátŭm]": eval_commeatum,
        "[púṅktŭm]": eval_punctum,
        "[matū́rum]": eval_maturum,
        "[wolére]": eval_wolere,
        "[honṓrem]": eval_honorem,
        "[plakére]": eval_plakere,
        "[ratiónem]": eval_rationem,
        "[gentíles]": eval_gentiles,
        "[genúkŭlos]": eval_genukulos,
        "[prehensiṓnem]": eval_prehensionem,
        "[mansĭṓnem]": eval_mansionem,
        "[ĭngĕ́nĭŭm]": eval_ingenium,
    }.items()
}


# ============================================================================
# 5. PIPELINE PRINCIPAL COM PARTIÇÕES ESTRITAS E CONTAGEM POR PALAVRA DISTINTA
# ============================================================================

def evaluate_single_record(
    rec: Dict[str, Any],
    extra_expected_map: Optional[Dict[str, List[str]]] = None,
    extra_partition_map: Optional[Dict[str, str]] = None,
    extra_stages_map: Optional[Dict[str, List[Dict[str, Any]]]] = None,
) -> WordEvaluation:
    latin_nfc = normalize_nfc(str(rec.get("latin", "")))
    block = str(rec.get("block", ""))
    partition = classify_partition(latin_nfc, block, extra_partition_map)
    trace = rec.get("trace", [])
    submitted = bool(rec.get("submitted", False))
    max_c = max((float(s.get("century_val", -2.0)) for s in trace), default=-2.0)

    struct_checks = check_trace_structure_and_backtrack(rec, latin_nfc, extra_expected_map)

    if extra_stages_map and latin_nfc in extra_stages_map:
        phil_checks = eval_from_ordered_stages(trace, submitted, max_c, extra_stages_map[latin_nfc])
    else:
        phil_fn = WORD_EVALUATORS.get(latin_nfc)
        if phil_fn is None:
            phil_checks = [
                CheckResult(
                    "word_evaluator_lookup",
                    "FAILED",
                    f"Étimo {latin_nfc} sem avaliador cadastrado nem `required_ordered_stages` (fail-closed).",
                )
            ]
        else:
            phil_checks = phil_fn(trace, submitted, max_c)

    all_checks = struct_checks + phil_checks
    struct_ok = all(c.passed for c in struct_checks if c.name != "final_form_match")
    final_match = any(c.name == "final_form_match" and c.passed for c in struct_checks)
    phil_score = sum(1 for c in phil_checks if c.passed) / max(1, len(phil_checks))
    completed_pass = bool(submitted and struct_ok and final_match and phil_score == 1.0)

    applied = max(0, len(trace) - 1)
    turns_used = int(rec.get("turns_used", 0))
    overhead = max(0, turns_used - (applied + (1 if submitted else 0)))

    return WordEvaluation(
        latin=latin_nfc,
        target=str(rec.get("target", "")),
        block=block,
        partition=partition,
        focus=str(rec.get("focus", "")),
        run_id=int(rec.get("run_id", 1)),
        submitted=submitted,
        turns_used=turns_used,
        trace_steps=applied,
        estimated_overhead_turns=overhead,
        structural_ok=struct_ok,
        final_form_match=final_match,
        completed_word_pass=completed_pass,
        philological_score=round(phil_score, 4),
        checks=all_checks,
    )


def _aggregate_subset(items: List[WordEvaluation]) -> Dict[str, Any]:
    n = len(items)
    by_word: Dict[str, List[WordEvaluation]] = defaultdict(list)
    for e in items:
        by_word[e.latin].append(e)
    n_words = len(by_word)

    if n == 0:
        return {
            "runs": 0, "distinct_words": 0,
            "submitted_rate": 0.0, "structural_ok_rate": 0.0,
            "final_form_match_rate": 0.0, "completed_word_pass_rate": 0.0,
            "word_any_pass_rate": 0.0, "word_majority_pass_rate": 0.0,
            "mean_philological_score": 0.0,
        }

    word_any_pass = sum(1 for ws in by_word.values() if any(w.completed_word_pass for w in ws))
    word_maj_pass = sum(1 for ws in by_word.values() if sum(1 for w in ws if w.completed_word_pass) > len(ws) / 2.0)

    return {
        "runs": n,
        "distinct_words": n_words,
        "submitted_rate": round(sum(1 for e in items if e.submitted) / n, 4),
        "structural_ok_rate": round(sum(1 for e in items if e.structural_ok) / n, 4),
        "final_form_match_rate": round(sum(1 for e in items if e.final_form_match) / n, 4),
        "completed_word_pass_rate": round(sum(1 for e in items if e.completed_word_pass) / n, 4),
        "word_any_pass_rate": round(word_any_pass / max(1, n_words), 4),
        "word_majority_pass_rate": round(word_maj_pass / max(1, n_words), 4),
        "mean_philological_score": round(sum(e.philological_score for e in items) / n, 4),
    }


def evaluate_results(
    results_path: Path,
    output_path: Optional[Path] = None,
    suite_path: Optional[Path] = None,
) -> Dict[str, Any]:
    with results_path.open("r", encoding="utf-8") as f:
        records: List[Dict[str, Any]] = json.load(f)

    extra_expected_map, extra_partition_map, extra_stages_map, _ = load_suite_spec(suite_path)

    evaluations = [
        evaluate_single_record(rec, extra_expected_map, extra_partition_map, extra_stages_map)
        for rec in records
    ]

    global_stats = _aggregate_subset(evaluations)
    partitions_found = sorted({e.partition for e in evaluations} | {
        "dev", "prior_hibrido", "reserved_hibrido",
        "prior_manual_or_benchmark_exposed", "candidate_pending_local_audit", "held_out",
    })
    stratified = {
        f"{p}_subset": _aggregate_subset([e for e in evaluations if e.partition == p])
        for p in partitions_found
    }

    summary = {
        "total_runs": global_stats["runs"],
        "distinct_words": global_stats["distinct_words"],
        "submitted_rate": global_stats["submitted_rate"],
        "structural_ok_rate": global_stats["structural_ok_rate"],
        "final_form_match_rate": global_stats["final_form_match_rate"],
        "completed_word_pass_rate": global_stats["completed_word_pass_rate"],
        "word_majority_pass_rate": global_stats["word_majority_pass_rate"],
        "mean_philological_score": global_stats["mean_philological_score"],
        "stratified": stratified,
        "evaluations": [
            {
                "latin": e.latin,
                "target": e.target,
                "block": e.block,
                "partition": e.partition,
                "focus": e.focus,
                "run_id": e.run_id,
                "submitted": e.submitted,
                "turns_used": e.turns_used,
                "trace_steps": e.trace_steps,
                "estimated_overhead_turns": e.estimated_overhead_turns,
                "structural_ok": e.structural_ok,
                "final_form_match": e.final_form_match,
                "completed_word_pass": e.completed_word_pass,
                "philological_score": e.philological_score,
                "checks": [{"name": c.name, "status": c.status, "detail": c.detail} for c in e.checks],
            }
            for e in evaluations
        ],
    }

    if output_path is not None:
        with output_path.open("w", encoding="utf-8") as out_f:
            json.dump(summary, out_f, ensure_ascii=False, indent=2)
    return summary


# ============================================================================
# 6. BATERIA AUTOMÁTICA DE TESTES (UNITÁRIOS + 40 CASOS POSITIVOS/NEGATIVOS V7)
# ============================================================================

def _discover_default_v7_spec() -> Optional[Path]:
    candidates = [
        Path("test_suite_v7_auditada_spec.json"),
        Path("/workspace/artifacts/test_suite_v7_auditada_spec.json"),
        Path("/workspace/scratch/test_suite_v7_auditada_spec.json"),
    ]
    for p in candidates:
        if p.exists():
            return p
    return None


def _synthesize_positive_trace_for_spec(word_entry: Dict[str, Any]) -> Dict[str, Any]:
    """Constrói um trace positivo válido obedecendo exatamente `required_ordered_stages`."""
    latin_form = normalize_nfc(word_entry["latin"])
    body_init = strip_brackets(latin_form)
    stages = word_entry["required_ordered_stages"]
    final_form = normalize_nfc(word_entry["validation_cases"]["positive_expectation"]["final_form"])

    # Preserva a vogal tônica original do étimo nos passos intermediários para manter acento único
    tonic_tok = next(
        (t for t in segment_bourciez_tokens(latin_form) if "\u0301" in unicodedata.normalize("NFD", t)),
        "á",
    )

    trace: List[Dict[str, Any]] = [
        {"form": latin_form, "century_label": "Latin", "century_val": -2.0, "rule_applied": "INIT"}
    ]
    prev_c = -2.0
    prev_form = latin_form

    for idx, st in enumerate(stages):
        lo, hi = float(st["window"][0]), float(st["window"][1])
        c_val = max(prev_c + 0.1, (lo + hi) / 2.0)
        if c_val > hi:
            c_val = hi
        prev_c = c_val

        must_any = st.get("must_contain_any", [])
        must_not_end = st.get("must_not_contain_end")
        if must_any:
            seg = normalize_nfc(str(must_any[0]))
            # Garante exatamente 1 acento agudo no passo intermediário
            if "\u0301" in unicodedata.normalize("NFD", seg):
                candidate = f"[{seg}k{idx}]"
            else:
                candidate = f"[{seg}{tonic_tok}{idx}]"
        elif must_not_end:
            trimmed = body_init[:-len(must_not_end)] if body_init.endswith(must_not_end) else body_init
            candidate = f"[{trimmed}k{idx}]"
        else:
            candidate = f"[{tonic_tok}s{idx}]"

        candidate = normalize_nfc(candidate)
        if candidate == prev_form:
            candidate = normalize_nfc(f"[{tonic_tok}x{idx}]")
        prev_form = candidate
        trace.append({
            "form": candidate,
            "century_label": f"Séc. {c_val:.1f}",
            "century_val": round(c_val, 2),
            "rule_applied": st["stage"],
        })

    # Garante fechamento no Francês Moderno (>= 17.0) com a forma final esperada
    fm_c = max(18.0, prev_c + 0.5)
    trace.append({
        "form": final_form,
        "century_label": "FM",
        "century_val": fm_c,
        "rule_applied": "ajustement_final_fm",
    })

    return {
        "block": word_entry["block"],
        "latin": latin_form,
        "target": word_entry["target"],
        "focus": word_entry.get("focus", ""),
        "run_id": 1,
        "submitted": True,
        "turns_used": len(trace),
        "final_century": "FM",
        "final_form": final_form,
        "trace": trace,
    }


def validate_spec_cases(suite_path: Path) -> int:
    """Executa automaticamente os 40 casos positivos e 40 negativos de `test_suite_v7_auditada_spec.json`."""
    expected_map, partition_map, stages_map, words_list = load_suite_spec(suite_path)
    assert len(words_list) == 40, f"Esperadas 40 palavras em {suite_path}, encontradas {len(words_list)}."

    for w in words_list:
        lat = normalize_nfc(w["latin"])
        vc = w["validation_cases"]

        # 1. Caso positivo: deve passar 100% e NÃO ser classificado como held_out cego
        pos_rec = _synthesize_positive_trace_for_spec(w)
        pos_eval = evaluate_single_record(pos_rec, expected_map, partition_map, stages_map)
        assert pos_eval.completed_word_pass is vc["positive_expectation"]["expected_completed_word_pass"], (
            f"Falha no caso positivo de {lat}: score={pos_eval.philological_score}, "
            f"checks={[(c.name, c.status, c.detail) for c in pos_eval.checks if not c.passed]}"
        )
        assert pos_eval.partition == vc["positive_expectation"]["expected_partition_not_blind"], (
            f"Partição incorreta em {lat}: {pos_eval.partition}"
        )
        assert pos_eval.partition != "held_out", f"{lat} não deve ser classificado como held_out cego."

        # 2. Caso negativo anti-skip: rastro com salto direto deve ser reprovado
        neg_sample = vc["negative_anti_skip_case"]["truncated_trace_sample"]
        neg_rec = {
            "block": w["block"],
            "latin": lat,
            "target": w["target"],
            "run_id": 1,
            "submitted": True,
            "turns_used": len(neg_sample),
            "final_century": neg_sample[-1]["century_label"],
            "final_form": neg_sample[-1]["form"],
            "trace": neg_sample,
        }
        neg_eval = evaluate_single_record(neg_rec, expected_map, partition_map, stages_map)
        assert neg_eval.completed_word_pass is vc["negative_anti_skip_case"]["expected_completed_word_pass"], (
            f"Caso negativo anti-skip de {lat} foi aprovado indevidamente!"
        )
        assert neg_eval.philological_score < 1.0 or not neg_eval.structural_ok, (
            f"Salto direto em {lat} não foi penalizado!"
        )

    return len(words_list)


def run_unit_tests(suite_path: Optional[Path] = None) -> None:
    """Bateria de testes unitários (fichas de Léonard + casos negativos + 40 casos da V7)."""
    import tempfile

    # 1. Caso positivo: VĪTAM > vie com d > δ no séc. VI (Léonard)
    vitam_leonard = {
        "block": "B_bench", "latin": "[wī́tam]", "target": "vie", "run_id": 1,
        "submitted": True, "turns_used": 6, "final_century": "FM", "final_form": "[ví]",
        "trace": [
            {"form": "[wī́tam]", "century_label": "Latin", "century_val": -2.0, "rule_applied": "INIT"},
            {"form": "[víta]", "century_label": "IIe s.", "century_val": 2.0, "rule_applied": "renforcement_w_v"},
            {"form": "[vída]", "century_label": "IVe s.²", "century_val": 4.2, "rule_applied": "sonorisation"},
            {"form": "[víδa]", "century_label": "VIe s.", "century_val": 6.0, "rule_applied": "spirantisation_d_delta"},
            {"form": "[víe̥]", "century_label": "XIe s.", "century_val": 11.0, "rule_applied": "amuissement_delta"},
            {"form": "[ví]", "century_label": "FM", "century_val": 18.0, "rule_applied": "chute_e_caduc"},
        ],
    }

    # 2. Caso negativo: VĪTAM com final_form adulterado
    vitam_adulterado = {
        **vitam_leonard,
        "trace": vitam_leonard["trace"][:-1] + [
            {"form": "[pá]", "century_label": "FM", "century_val": 18.0, "rule_applied": "erro"},
        ],
    }

    # 3. Caso positivo: [lḗgem] -> [lwá] vs negativo [Rwá]
    legem_ok = {
        "block": "E_agreg", "latin": "[lḗgem]", "target": "loi", "run_id": 1,
        "submitted": True, "turns_used": 5, "final_century": "FM", "final_form": "[lwá]",
        "trace": [
            {"form": "[lḗgem]", "century_label": "Latin", "century_val": -2.0, "rule_applied": "INIT"},
            {"form": "[lẹ́y]", "century_label": "Ve s.", "century_val": 5.0, "rule_applied": "fausse_palat"},
            {"form": "[lọ́į]", "century_label": "XIIe s.", "century_val": 12.0, "rule_applied": "differenciation"},
            {"form": "[lwá]", "century_label": "FM", "century_val": 18.0, "rule_applied": "ouverture"},
        ],
    }
    legem_roi_err = {**legem_ok, "final_form": "[Rwá]", "trace": legem_ok["trace"][:-1] + [{"form": "[Rwá]", "century_label": "FM", "century_val": 18.0, "rule_applied": "erro"}]}

    # 4. Caso negativo: rastro parado no latim não pode aprovar guardas negativos
    testam_truncado = {
        "block": "C_sC", "latin": "[tĕ́stam]", "target": "tête", "run_id": 1,
        "submitted": False, "turns_used": 28, "final_century": "Latin", "final_form": "[tĕ́stam]",
        "trace": [{"form": "[tĕ́stam]", "century_label": "Latin", "century_val": -2.0, "rule_applied": "INIT"}],
    }

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tmp:
        json.dump([vitam_leonard, vitam_adulterado, legem_ok, legem_roi_err, testam_truncado], tmp, ensure_ascii=False)
        tmp_path = Path(tmp.name)

    report = evaluate_results(tmp_path)
    tmp_path.unlink(missing_ok=True)
    evals = report["evaluations"]

    assert evals[0]["completed_word_pass"] is True, f"vitam_leonard falhou: {evals[0]}"
    assert evals[1]["structural_ok"] is False and evals[1]["final_form_match"] is False
    assert evals[2]["completed_word_pass"] is True
    assert evals[3]["final_form_match"] is False, "loi aceitou [Rwá] indevidamente!"
    assert all(c["status"] != "PASSED" for c in evals[4]["checks"] if c["name"] == "testam_preserve_s_in_stage1")

    spec_to_check = suite_path or _discover_default_v7_spec()
    n_spec = 0
    if spec_to_check is not None:
        n_spec = validate_spec_cases(spec_to_check)
        print(f"VALIDAÇÃO V7 ({spec_to_check.name}): {n_spec} palavras × 2 casos (positivo + negativo anti-skip) = {n_spec * 2} cenários APROVADOS!")

    print("TODOS OS TESTES UNITÁRIOS + BATERIA V7 PASSARAM COM SUCESSO!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Avaliador filológico para suítes PACT + PanPhon.")
    parser.add_argument("--results", type=Path, default=Path("pact_panphon_suite_v2_results.json"))
    parser.add_argument("--out", type=Path, default=Path("evaluation_report_v2.json"))
    parser.add_argument("--suite-json", type=Path, default=None)
    parser.add_argument("--run-tests", action="store_true", help="Executa testes unitários e bateria V7 positiva/negativa.")
    args = parser.parse_args()

    if args.run_tests:
        run_unit_tests(suite_path=args.suite_json)
    else:
        rep = evaluate_results(args.results, args.out, suite_path=args.suite_json)
        print(
            f"Avaliação concluída: corridas={rep['total_runs']} ({rep['distinct_words']} palavras) | "
            f"submetidas={rep['submitted_rate']*100:.1f}% | forma_final={rep['final_form_match_rate']*100:.1f}% | "
            f"aprovacao_completa={rep['completed_word_pass_rate']*100:.1f}%"
        )
