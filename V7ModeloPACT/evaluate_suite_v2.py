from __future__ import annotations

import json
import unicodedata
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from pact_panphon_agent import BOURCIEZ_VOWEL_BASES, check_bourciez_alphabet


# ============================================================================
# 1. UTILITÁRIOS UNICODE, PARTIÇÕES E FORMAS FINAIS DE REFERÊNCIA (BOURCIEZ)
# ============================================================================

IPA_FORBIDDEN = set("ɛɔʃʒɲŋʎʁɥəˈː")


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
        if unicodedata.normalize("NFD", tok)[0] in BOURCIEZ_VOWEL_BASES
        and "\u0301" in unicodedata.normalize("NFD", tok)
    )


def has_forbidden_ipa(form: str) -> List[str]:
    return sorted({ch for ch in form if ch in IPA_FORBIDDEN})


# Separação estrita entre palavras usadas no desenvolvimento/hibrido e held-out real
KNOWN_DEV_WORDS = {
    normalize_nfc(w) for w in ("[bonitáte]", "[púṅnos]", "[kálĭdu]", "[rége]")
}
KNOWN_PRIOR_HIBRIDO_WORDS = {
    normalize_nfc(w) for w in ("[sapiátis]", "[komměátŭm]", "[púṅktŭm]")
}


def classify_partition(latin_nfc: str, block: str) -> str:
    if latin_nfc in KNOWN_DEV_WORDS or block == "A_dev":
        return "dev"
    if latin_nfc in KNOWN_PRIOR_HIBRIDO_WORDS:
        return "prior_hibrido"
    return "proveniencia_nao_certificada"


# Formas finais aceitas na tradição Bourciez / Léonard / V2.2 (todas normalizadas em NFC)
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
        # Bloco E_agreg
        "[laksáre]": ["[lęsẹ́]", "[lẹsẹ́]"],
        "[lḗgem]": ["[lwá]", "[Lwá]"],
        "[sapiátis]": ["[sašẹ́]"],
        "[komměátŭm]": ["[kõžẹ́]"],
        # Bloco F_edge
        "[púṅktŭm]": ["[pwę̃́]", "[pwẹ̃́]", "[pwę̃]", "[pwẹ̃]"],
        "[matū́rum]": ["[mǘR]", "[mǘr]"],
        # Bloco G_heldout_leonard (test_suite_v3_heldout.json)
        "[wolére]": ["[vulwáR]", "[vulwár]"],
        "[honṓrem]": ["[onœ́R]", "[onœ́r]"],
        "[plakére]": ["[plęzíR]", "[plẹzíR]", "[plęzír]"],
        "[ratiónem]": ["[Ręzṍ]", "[ręzṍ]"],
        "[gentíles]": ["[žãtí]", "[žãtí(z)]"],
        "[genúkŭlos]": ["[žœnú]", "[žœnú(z)]"],
        "[prehensiṓnem]": ["[pRizṍ]", "[prizṍ]"],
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
    partition: str  # "dev" | "prior_hibrido" | "held_out"
    focus: str
    run_id: int
    submitted: bool
    turns_used: int
    trace_steps: int
    estimated_overhead_turns: int
    structural_ok: bool
    final_form_match: bool
    completed_word_pass: Optional[bool]
    philological_score: Optional[float]
    checks: List[CheckResult] = field(default_factory=list)


# ============================================================================
# 2. VERIFICAÇÃO ESTRUTURAL, CONSISTÊNCIA FINAL E BACKTRACK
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
        alphabet_error = check_bourciez_alphabet(form)
        if alphabet_error or not (form.startswith("[") and form.endswith("]")):
            bourciez_ok = False
            bourciez_errs.append(f"etapa {i} ({form}): {alphabet_error or 'colchetes ausentes'}")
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
# 3. CHECAGENS FILOLÓGICAS ESPECÍFICAS (TODAS AS 29 PALAVRAS)
# ============================================================================

def _find_step(
    trace: List[Dict[str, Any]],
    predicate: Callable[[Dict[str, Any]], bool],
) -> Optional[Tuple[int, Dict[str, Any]]]:
    for idx, step in enumerate(trace):
        if predicate(step):
            return idx, step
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


def eval_vitam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    checks: List[CheckResult] = []
    idx_v = _find_step(trace, lambda s: strip_brackets(s["form"]).startswith("v"))
    checks.append(_stage_check("vitam_w_to_v", idx_v is not None, "Fortificação w > v detectada.", "Faltou w > v.", submitted, max_c, 2.0))

    idx_d = _find_step(trace, lambda s: "d" in strip_brackets(s["form"]) and 3.0 <= float(s["century_val"]) <= 6.0)
    idx_dh = _find_step(
        trace,
        lambda s: ("δ" in strip_brackets(s["form"]) or "ð" in strip_brackets(s["form"]))
        and 6.0 <= float(s["century_val"]) <= 8.5,
    )
    idx_loss = _find_step(
        trace,
        lambda s: idx_dh is not None
        and "d" not in strip_brackets(s["form"])
        and "t" not in strip_brackets(s["form"])
        and "δ" not in strip_brackets(s["form"])
        and "ð" not in strip_brackets(s["form"])
        and float(s["century_val"]) >= 9.0,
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
    idx_sm = _find_step(trace, lambda s: "sm" in strip_brackets(s["form"]) or "zm" in strip_brackets(s["form"]))
    idx_zm = _find_step(trace, lambda s: "zm" in strip_brackets(s["form"]))
    idx_loss_stage1 = _find_step(
        trace,
        lambda s: 10.5 <= float(s["century_val"]) < 13.0
        and "z" not in strip_brackets(s["form"])
        and "s" not in strip_brackets(s["form"])
        and "m" in strip_brackets(s["form"]),
    )
    return [
        _stage_check("blastemare_syncope_contact_sm", idx_sm is not None, "Contato /s.m/ criado.", "Não formou /s.m/.", submitted, max_c, 5.0),
        _stage_check("blastemare_voicing_s_to_z", idx_zm is not None, "Sonorização s > z pré-nasal.", "Faltou sonorização s > z.", submitted, max_c, 11.0),
        _stage_check("blastemare_stage1_loss_11_12c", idx_loss_stage1 is not None, "Queda de /s/ no Estágio 1 (sécs. XI-XII).", "Queda de /s/ fora do Estágio 1.", submitted, max_c, 12.0),
    ]


def eval_testam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    premature_loss = _find_step(trace, lambda s: float(s["century_val"]) < 12.5 and "s" not in strip_brackets(s["form"]))
    stage2_loss = _find_step(trace, lambda s: float(s["century_val"]) >= 12.5 and "s" not in strip_brackets(s["form"]))
    return [
        CheckResult("testam_preserve_s_in_stage1", "PASSED" if premature_loss is None else "FAILED", "Conservou /s/ nos sécs. XI-XII." if premature_loss is None else f"Erro: apagou /s/ cedo demais em {premature_loss[1]['century_label']}."),
        _stage_check("testam_stage2_loss_13c", stage2_loss is not None, "Queda no Estágio 2 (séc. XIII+).", "Não apagou /s/ no Estágio 2.", submitted, max_c, 13.0),
    ]


def eval_spusam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_proth = _find_step(trace, lambda s: strip_brackets(s["form"]).startswith(("i", "ẹ", "e")) and float(s["century_val"]) >= 2.0)
    no_long_proth = not any(strip_brackets(s["form"]).startswith(("ē", "ẹ̄", "ē")) for s in trace if float(s["century_val"]) >= 12.0)
    return [
        _stage_check("spusam_prothesis", has_proth is not None, "Prótese vocálica inicial presente.", "Faltou prótese em /sC/.", submitted, max_c, 2.0),
        CheckResult("spusam_no_prothesis_lengthening", "PASSED" if no_long_proth else "FAILED", "Sem alongamento compensatório na prótese." if no_long_proth else "Erro: alongou vogal protética."),
    ]


def eval_masle(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    no_epenthesis = not any(c in strip_brackets(s["form"]) for s in trace for c in ("stl", "sdl", "tl", "dl"))
    stage1_loss = _find_step(trace, lambda s: 10.5 <= float(s["century_val"]) < 13.0 and "s" not in strip_brackets(s["form"]) and "z" not in strip_brackets(s["form"]))
    return [
        CheckResult("masle_no_epenthesis_tl_dl", "PASSED" if no_epenthesis else "FAILED", "Bloqueio *[TL]/[DL] respeitado." if no_epenthesis else "Erro: inseriu epêntese em /sl/."),
        _stage_check("masle_stage1_loss_before_l", stage1_loss is not None, "Queda de /s/ pré-líquida no Estágio 1.", "Faltou queda no Estágio 1.", submitted, max_c, 12.0),
    ]


def eval_bonitate(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    idx_sync = _find_step(trace[1:], lambda s: "nt" in strip_brackets(s["form"]))
    never_voiced = not any("nd" in strip_brackets(s["form"]) for s in trace)
    preservation_status = "FAILED" if not never_voiced else ("PASSED" if idx_sync is not None and max_c >= 4.2 else "NOT_REACHED")
    return [
        _stage_check("bonitate_syncope_before_sonorisation", idx_sync is not None, "Síncope preservou /nt/.", "Não formou /nt/.", submitted, max_c, 4.2),
        CheckResult("bonitate_t_preserved_voiceless", preservation_status, "/t/ permaneceu surdo." if preservation_status == "PASSED" else ("Erro: sonorizou /t/ > /d/." if not never_voiced else "Janela ou etapa de síncope ainda não alcançada.")),
    ]


def eval_pugnos(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_pal_n = _find_step(trace[1:], lambda s: "ṇ" in strip_brackets(s["form"]) or "ɲ" in strip_brackets(s["form"]))
    has_nasal_out = any(any(unicodedata.normalize("NFD", tok)[0] in BOURCIEZ_VOWEL_BASES and "\u0303" in unicodedata.normalize("NFD", tok)
                            for tok in segment_bourciez_tokens(s["form"]))
                        for s in trace[1:] if float(s["century_val"]) >= 10.0)
    return [
        _stage_check("pugnos_palatal_nasal", has_pal_n is not None, "Palatalização ṅ+n > ṇ.", "Faltou ṇ palatal.", submitted, max_c, 4.0),
        _stage_check("pugnos_nasalization", has_nasal_out, "Nasalização vocálica registrada (til).", "Faltou nasalização (ex.: [pwę̃́]).", submitted, max_c, 12.0),
    ]


def eval_calidu(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_l_voc = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ł", "ų", "u", "ọ")))
    return [_stage_check("calidu_early_syncope_and_l_voc", has_l_voc is not None, "Síncope precoce + vocalização de l.", "Faltou vocalização de ł.", submitted, max_c, 12.0)]


def eval_rege_or_legem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_yod = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("į", "y", "w")))
    return [_stage_check("rege_legem_yod_diphthong", has_yod is not None, "Coalescência/ditongo com yod.", "Faltou yod/ditongo.", submitted, max_c, 6.0)]


def eval_caballum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_pal = _find_step(trace, lambda s: "tš" in strip_brackets(s["form"]) or "š" in strip_brackets(s["form"]))
    has_v = _find_step(trace, lambda s: "v" in strip_brackets(s["form"]) or "β" in strip_brackets(s["form"]))
    return [
        _stage_check("caballum_palatalization_k_a", has_pal is not None, "Palatalização k+a > tš > š.", "Faltou k+a.", submitted, max_c, 6.0),
        _stage_check("caballum_lenition_b_to_v", has_v is not None, "Lenição b > β > v.", "Faltou lenição b > v.", submitted, max_c, 6.0),
    ]


def eval_pedem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_diph = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ię", "íę", "yẹ", "yẹ́")))
    return [_stage_check("pedem_open_syllable_diphthong", has_diph is not None, "Ditongação espontânea de ę́ livre.", "Faltou ditongação ię/yẹ́.", submitted, max_c, 6.0)]


def eval_ferrum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    no_diph = not any(x in strip_brackets(s["form"]) for s in trace for x in ("ię", "íę", "yẹ"))
    return [CheckResult("ferrum_blocked_diphthong", "PASSED" if no_diph else "FAILED", "Sílaba travada bloqueou ditongação." if no_diph else "Erro: ditongou em sílaba travada.")]


def eval_ceram(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_ts_s = _find_step(trace, lambda s: "ts" in strip_brackets(s["form"]) or strip_brackets(s["form"]).startswith("s"))
    return [_stage_check("ceram_1st_palatalization", has_ts_s is not None, "1ª palatalização k+e > ts > s.", "Faltou ts/s.", submitted, max_c, 5.0)]


def eval_gambam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_dzh = _find_step(trace, lambda s: "dž" in strip_brackets(s["form"]) or "ž" in strip_brackets(s["form"]))
    has_nas = _find_step(trace, lambda s: "ã" in strip_brackets(s["form"]))
    return [
        _stage_check("gambam_2nd_palatalization", has_dzh is not None, "2ª palatalização g+a > dž > ž.", "Faltou dž/ž.", submitted, max_c, 6.0),
        _stage_check("gambam_nasalization", has_nas is not None, "Nasalização ã registrada.", "Faltou nasalização ã.", submitted, max_c, 12.0),
    ]


def eval_carum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_bartsch = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ię", "íę", "ę́")))
    return [_stage_check("carum_bartsch_open", has_bartsch is not None, "Lei de Bartsch em sílaba livre.", "Faltou Lei de Bartsch.", submitted, max_c, 6.0)]


def eval_carrum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    no_bartsch = not any(x in strip_brackets(s["form"]) for s in trace for x in ("ię", "íę", "ę́"))
    return [CheckResult("carrum_bartsch_blocked", "PASSED" if no_bartsch else "FAILED", "Sílaba travada bloqueou Bartsch." if no_bartsch else "Erro: aplicou Bartsch em -rr-.")]


def eval_laxare(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_yod = _find_step(trace, lambda s: "ys" in strip_brackets(s["form"]) or "įs" in strip_brackets(s["form"]))
    has_e = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ę", "ẹ")))
    return [
        _stage_check("laxare_ks_to_ys", has_yod is not None, "Grupo ks > ys.", "Faltou vocalização ks > ys.", submitted, max_c, 5.0),
        _stage_check("laxare_ai_coalescence", has_e is not None, "Coalescência a+į > ę.", "Faltou monotongação final.", submitted, max_c, 15.0),
    ]


def eval_sapiatis(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_tsh = _find_step(trace, lambda s: "tš" in strip_brackets(s["form"]) or "š" in strip_brackets(s["form"]))
    return [_stage_check("sapiatis_labial_yod_tsh", has_tsh is not None, "Reforço labial+yod > ptš > š.", "Faltou palatalização.", submitted, max_c, 5.0)]


def eval_commeatum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_ndzh = _find_step(trace, lambda s: "dž" in strip_brackets(s["form"]) or "ž" in strip_brackets(s["form"]))
    has_nasal = _find_step(trace, lambda s: "õ" in strip_brackets(s["form"]))
    return [
        _stage_check("commeatum_my_ndzh", has_ndzh is not None, "Reforço m+y > ndž > ž.", "Faltou ndž.", submitted, max_c, 5.0),
        _stage_check("commeatum_nasal_o", has_nasal is not None, "Nasalização õ.", "Faltou nasalização.", submitted, max_c, 12.0),
    ]


def eval_punctum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_yod = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("y", "į", "χ")))
    has_nasal = any("\u0303" in unicodedata.normalize("NFD", strip_brackets(s["form"])) for s in trace if float(s["century_val"]) >= 10.0)
    return [
        _stage_check("punctum_kt_to_yt", has_yod is not None, "Espirantização/vocalização kt > χt > yt.", "Faltou evolução de kt.", submitted, max_c, 5.0),
        _stage_check("punctum_nasal", has_nasal, "Nasalização registrada (til).", "Faltou nasalização (ex.: [pwę̃́]).", submitted, max_c, 12.0),
    ]


def eval_maturum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    t_dropped = _find_step(trace, lambda s: float(s["century_val"]) >= 10.0 and "t" not in strip_brackets(s["form"]) and "d" not in strip_brackets(s["form"]))
    return [_stage_check("maturum_popular_t_loss", t_dropped is not None, "Queda regular de -t- intervocálico.", "Conservou -t-/-d- indevidamente.", submitted, max_c, 11.0)]


def eval_wolere(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_v = _find_step(trace, lambda s: strip_brackets(s["form"]).startswith("v"))
    has_diph = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("éį", "óį", "úę", "wẹ", "wá")))
    return [
        _stage_check("wolere_w_to_v", has_v is not None, "Espirantização w > β > v.", "Faltou w > v.", submitted, max_c, 4.0),
        _stage_check("wolere_diphthong_oi_wa", has_diph is not None, "Ditongação ẹ́ > óį > wá.", "Faltou cadeia do ditongo.", submitted, max_c, 12.0),
    ]


def eval_honorem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    no_h = _find_step(trace, lambda s: not strip_brackets(s["form"]).startswith("h"))
    has_oe = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("óų", "éų", "œ")))
    return [
        _stage_check("honorem_h_loss", no_h is not None, "Queda precoce de h-.", "Manteve h-.", submitted, max_c, 2.0),
        _stage_check("honorem_eu_to_oe", has_oe is not None, "Ditongação ọ́ > óų > œ́.", "Faltou evolução de ọ́.", submitted, max_c, 12.0),
    ]


def eval_plakere(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_dz = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("dz", "z")))
    has_i = _find_step(trace, lambda s: "í" in strip_brackets(s["form"]) and float(s["century_val"]) >= 6.0)
    return [
        _stage_check("plakere_k_palatal_sonorisation", has_dz is not None, "Palatalização/sonorização k+e > ydz > yz.", "Faltou ydz/yz.", submitted, max_c, 6.0),
        _stage_check("plakere_bartsch_e_to_i", has_i is not None, "Fechamento ẹ́ > í após palatal.", "Faltou fechamento para í.", submitted, max_c, 8.0),
    ]


def eval_rationem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_dz = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ts", "dz", "z")))
    has_nas = _find_step(trace, lambda s: "ṍ" in strip_brackets(s["form"]) or "õ" in strip_brackets(s["form"]))
    return [
        _stage_check("rationem_ty_palatal_sonorisation", has_dz is not None, "Assibilação/sonorização t+y > ydz > yz.", "Faltou ydz/yz.", submitted, max_c, 6.0),
        _stage_check("rationem_final_nasal", has_nas is not None, "Nasalização final ṍ.", "Faltou nasalização final.", submitted, max_c, 12.0),
    ]


def eval_gentiles(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_zh = _find_step(trace, lambda s: "dž" in strip_brackets(s["form"]) or "ž" in strip_brackets(s["form"]))
    has_nas = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ẽ", "ã")))
    return [
        _stage_check("gentiles_g_e_palatalization", has_zh is not None, "Palatalização g+e > dž > ž.", "Faltou dž/ž.", submitted, max_c, 6.0),
        _stage_check("gentiles_nasal_e_to_a", has_nas is not None, "Nasalização ẽ > ã.", "Faltou nasalização.", submitted, max_c, 12.0),
    ]


def eval_genukulos(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_pal_l = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ḷ", "ł", "ų", "ú")))
    return [_stage_check("genukulos_kl_palatal_and_u", has_pal_l is not None, "Palatalização kl > ḷ e vocalização > ú.", "Faltou evolução de kl.", submitted, max_c, 12.0)]


def eval_prehensionem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    no_ns = _find_step(trace, lambda s: "ns" not in strip_brackets(s["form"]))
    has_nas = _find_step(trace, lambda s: "ṍ" in strip_brackets(s["form"]) or "õ" in strip_brackets(s["form"]))
    return [
        _stage_check("prehensionem_latin_n_loss", no_ns is not None, "Queda latina de n diante de s.", "Manteve ns latino.", submitted, max_c, 1.0),
        _stage_check("prehensionem_final_nasal", has_nas is not None, "Nasalização final ṍ.", "Faltou nasalização final.", submitted, max_c, 12.0),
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
    }.items()
}


# ============================================================================
# 4. PIPELINE PRINCIPAL COM PARTIÇÕES ESTRITAS E CONTAGEM POR PALAVRA DISTINTA
# ============================================================================

def _aggregate_subset(items: List[WordEvaluation]) -> Dict[str, Any]:
    n = len(items)
    measurable = [e for e in items if e.completed_word_pass is not None]
    by_word: Dict[str, List[WordEvaluation]] = defaultdict(list)
    for e in measurable:
        by_word[e.latin].append(e)
    n_words = len({e.latin for e in items})
    measurable_words = len(by_word)

    if n == 0:
        return {
            "runs": 0, "distinct_words": 0,
            "submitted_rate": 0.0, "structural_ok_rate": 0.0,
            "final_form_match_rate": 0.0, "completed_word_pass_rate": 0.0,
            "word_any_pass_rate": 0.0, "word_majority_pass_rate": 0.0,
            "mean_philological_score": None, "evaluable_runs": 0, "inconclusive_runs": 0,
        }

    word_any_pass = sum(1 for ws in by_word.values() if any(w.completed_word_pass for w in ws))
    word_maj_pass = sum(1 for ws in by_word.values() if sum(1 for w in ws if w.completed_word_pass) > len(ws) / 2.0)

    return {
        "runs": n,
        "distinct_words": n_words,
        "submitted_rate": round(sum(1 for e in items if e.submitted) / n, 4),
        "structural_ok_rate": round(sum(1 for e in items if e.structural_ok) / n, 4),
        "final_form_match_rate": round(sum(1 for e in items if e.final_form_match) / n, 4),
        "completed_word_pass_rate": round(sum(1 for e in measurable if e.completed_word_pass) / len(measurable), 4) if measurable else None,
        "word_any_pass_rate": round(word_any_pass / measurable_words, 4) if measurable_words else None,
        "word_majority_pass_rate": round(word_maj_pass / measurable_words, 4) if measurable_words else None,
        "evaluable_runs": len(measurable), "inconclusive_runs": n - len(measurable),
        "mean_philological_score": (round(sum(e.philological_score for e in items if e.philological_score is not None) / sum(e.philological_score is not None for e in items), 4) if any(e.philological_score is not None for e in items) else None),
    }


def evaluate_results(
    results_path: Path,
    output_path: Optional[Path] = None,
    suite_path: Optional[Path] = None,
) -> Dict[str, Any]:
    with results_path.open("r", encoding="utf-8") as f:
        records: List[Dict[str, Any]] = json.load(f)

    extra_expected_map: Dict[str, List[str]] = {}
    partition_map: Dict[str, str] = {}
    if suite_path is not None:
        with suite_path.open("r", encoding="utf-8") as sf:
            raw_suite = json.load(sf)
            entries = raw_suite.get("words") if isinstance(raw_suite, dict) else raw_suite
            if not isinstance(entries, list):
                raise ValueError("Suíte deve ser uma lista ou objeto contendo a lista 'words'.")
            for item in entries:
                if item.get("partition"):
                    partition = str(item["partition"])
                    partition_map[normalize_nfc(item["latin"])] = ("proveniencia_nao_certificada" if partition == "held_out" else partition)
                if "target_bourciez" in item:
                    if normalize_nfc(item["latin"]) == normalize_nfc("[lḗgem]") and any(
                        normalize_nfc(x) == normalize_nfc("[Rwá]") for x in item["target_bourciez"]
                    ):
                        raise ValueError("Gabarito de loi contém [Rwá], forma associada a roi; revisão necessária.")
                    extra_expected_map[normalize_nfc(item["latin"])] = [
                        normalize_nfc(x) for x in item["target_bourciez"]
                    ]

    evaluations: List[WordEvaluation] = []
    for rec in records:
        latin_nfc = normalize_nfc(str(rec.get("latin", "")))
        block = str(rec.get("block", ""))
        partition = classify_partition(latin_nfc, block)
        if latin_nfc in {normalize_nfc("[mansĭṓnem]"), normalize_nfc("[ĭngĕ́nĭŭm]")} or "reservado" in block.lower():
            partition = "reserved_hibrido"
        elif partition == "proveniencia_nao_certificada":
            partition = partition_map.get(latin_nfc, partition)
        trace = rec.get("trace", [])
        submitted = bool(rec.get("submitted", False))
        max_c = max((float(s.get("century_val", -2.0)) for s in trace), default=-2.0)

        struct_checks = check_trace_structure_and_backtrack(rec, latin_nfc, extra_expected_map)
        phil_fn = WORD_EVALUATORS.get(latin_nfc)
        if phil_fn is None:
            phil_checks = [CheckResult("word_evaluator_lookup", "INCONCLUSIVE", f"Étimo {latin_nfc} sem avaliador cadastrado.")]
        else:
            phil_checks = phil_fn(trace, submitted, max_c)

        all_checks = struct_checks + phil_checks
        struct_ok = all(c.passed for c in struct_checks if c.name != "final_form_match")
        final_match = any(c.name == "final_form_match" and c.passed for c in struct_checks)
        phil_score = (sum(1 for c in phil_checks if c.passed) / max(1, len(phil_checks))) if phil_fn is not None and all(c.status not in {"NOT_REACHED", "INCONCLUSIVE"} for c in phil_checks) else None
        completed_pass = bool(submitted and struct_ok and final_match and phil_score == 1.0) if phil_score is not None else None

        applied = max(0, len(trace) - 1)
        turns_used = int(rec.get("turns_used", 0))
        overhead = max(0, turns_used - (applied + (1 if submitted else 0)))

        evaluations.append(
            WordEvaluation(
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
                philological_score=round(phil_score, 4) if phil_score is not None else None,
                checks=all_checks,
            )
        )

    global_stats = _aggregate_subset(evaluations)
    dev_stats = _aggregate_subset([e for e in evaluations if e.partition == "dev"])
    prior_hibrido_stats = _aggregate_subset([e for e in evaluations if e.partition == "prior_hibrido"])
    partitions = {e.partition for e in evaluations} | {"dev", "prior_hibrido", "proveniencia_nao_certificada"}

    summary = {
        "total_runs": global_stats["runs"],
        "distinct_words": global_stats["distinct_words"],
        "submitted_rate": global_stats["submitted_rate"],
        "structural_ok_rate": global_stats["structural_ok_rate"],
        "final_form_match_rate": global_stats["final_form_match_rate"],
        "completed_word_pass_rate": global_stats["completed_word_pass_rate"],
        "evaluable_runs": global_stats["evaluable_runs"],
        "inconclusive_runs": global_stats["inconclusive_runs"],
        "word_majority_pass_rate": global_stats["word_majority_pass_rate"],
        "mean_philological_score": global_stats["mean_philological_score"],
        "stratified": {f"{p}_subset": _aggregate_subset([e for e in evaluations if e.partition == p]) for p in sorted(partitions)},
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
