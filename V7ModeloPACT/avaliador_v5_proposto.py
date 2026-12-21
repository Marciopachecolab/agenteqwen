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
    return "held_out"


# Formas finais aceitas na tradição Bourciez / Léonard / V2.2 (todas em NFC, sem parênteses)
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
        "[lḗgem]": ["[lwá]", "[Lwá]", "[Rwá]"],
        "[sapiátis]": ["[sašẹ́]"],
        "[komměátŭm]": ["[kõžẹ́]"],
        # Bloco F_edge
        "[púṅktŭm]": ["[pwę̃́]", "[pwẹ̃́]", "[pwę̃]", "[pwẹ̃]"],
        "[matū́rum]": ["[mǘR]", "[mǘr]"],
        # Bloco G_heldout_leonard (corrigido sem parênteses)
        "[wolére]": ["[vulwáR]", "[vulwár]"],
        "[honṓrem]": ["[onœ́R]", "[onœ́r]"],
        "[plakére]": ["[plęzíR]", "[plẹzíR]", "[plęzír]"],
        "[ratiónem]": ["[Ręzṍ]", "[ręzṍ]"],
        "[gentíles]": ["[žãtí]", "[žãtíz]"],
        "[genúkŭlos]": ["[žœnú]", "[žœnúz]"],
        "[prehensiṓnem]": ["[pRizṍ]", "[prizṍ]"],
        # Bloco H_reservado_sem_execucao (suíte V5 - 40 palavras)
        "[mansĭṓnem]": ["[męzṍ]", "[mẹzṍ]"],
        "[ĭngĕ́nĭŭm]": ["[ãžę̃́]"],
        # Bloco I_novas_leonard_40 (suíte V5 - 40 palavras)
        "[prŏ́bam]": ["[pRœ́v]", "[prœ́v]"],
        "[ĭ́tĕrŭm]": ["[ę́R]", "[ę́r]"],
        "[pawṓrem]": ["[pœ́R]", "[pœ́r]"],
        "[amī́kŭm]": ["[amí]"],
        "[plā́gam]": ["[plę́]", "[plẹ́]"],
        "[pakáre]": ["[pęyẹ́]", "[pẹyẹ́]"],
        "[ū́nŭm]": ["[œ̃́]"],
        "[ĭnfántem]": ["[ãfã́]"],
        "[bŏ́nŭm]": ["[bṍ]"],
        "[wīkī́nŭm]": ["[vwazę̃́]"],
        "[fūsĭṓnem]": ["[fwazṍ]"],
        "[aukĕ́llos]": ["[wazọ́]", "[wazọ́z]"],
        "[mĕ́lĭŭs]": ["[myœ́]", "[myœ́z]"],
        "[fáktum]": ["[fę́]", "[fę́t]"],
        "[lū́nam]": ["[lǘn]"],
        "[kā́usam]": ["[šọ́z]"],
        "[mū́rum]": ["[mǘR]", "[mǘr]"],
        "[fī́dem]": ["[fwá]"],
        "[tḗlam]": ["[twál]"],
        "[pŏ́rtam]": ["[pǫ́Rt]", "[pǫ́rt]"],
        "[mĭ́ttĕre]": ["[mę́tR]", "[mę́tr]"],
        "[gáudĭa]": ["[žwá]"],
        "[skólam]": ["[ekǫ́l]", "[ẹkǫ́l]"],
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
    completed_word_pass: bool
    philological_score: float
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

    # 5. Comparação da forma final em Bourciez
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
# 3. CHECAGENS FILOLÓGICAS ESPECÍFICAS (TODAS AS PALAVRAS DA SUÍTE V5)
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


def _has_nasal_vowel(form: str) -> bool:
    return "\u0303" in unicodedata.normalize("NFD", strip_brackets(form))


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
    idx_sync = _find_step(trace, lambda s: "nt" in strip_brackets(s["form"]))
    never_voiced = not any("nd" in strip_brackets(s["form"]) for s in trace)
    return [
        _stage_check("bonitate_syncope_before_sonorisation", idx_sync is not None, "Síncope preservou /nt/.", "Não formou /nt/.", submitted, max_c, 4.2),
        CheckResult("bonitate_t_preserved_voiceless", "PASSED" if never_voiced else "FAILED", "/t/ permaneceu surdo." if never_voiced else "Erro: sonorizou /t/ > /d/."),
    ]


def eval_pugnos(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_pal_n = _find_step(trace, lambda s: "ṇ" in strip_brackets(s["form"]) or "ɲ" in strip_brackets(s["form"]))
    has_nasal_out = any(_has_nasal_vowel(s["form"]) for s in trace if float(s["century_val"]) >= 10.0)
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


def eval_gentiles(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_zh = _find_step(trace, lambda s: "dž" in strip_brackets(s["form"]) or "ž" in strip_brackets(s["form"]))
    has_l_voc = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ł", "ų", "íų")) or "l" not in strip_brackets(s["form"]))
    has_nas = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ẽ", "ã")))
    return [
        _stage_check("gentiles_g_e_palatalization", has_zh is not None, "Palatalização g+e > dž > ž.", "Faltou dž/ž.", submitted, max_c, 6.0),
        _stage_check("gentiles_l_vocalization", has_l_voc is not None, "Vocalização ł > ų e redução íų > í.", "Faltou vocalização de ł.", submitted, max_c, 11.0),
        _stage_check("gentiles_nasal_e_to_a", has_nas is not None, "Nasalização ẽ > ã.", "Faltou nasalização.", submitted, max_c, 12.0),
    ]


# --- Avaliadores específicos para os 2 reservados + 23 novas palavras da Suíte V5 ---

def eval_mansionem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    no_ns = _find_step(trace, lambda s: "ns" not in strip_brackets(s["form"]) and float(s["century_val"]) <= 2.0)
    has_yz = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ṣ", "yṣ", "yz", "įz", "z")))
    has_nas = _find_step(trace, lambda s: _has_nasal_vowel(s["form"]) and float(s["century_val"]) >= 10.0)
    return [
        _stage_check("mansionem_latin_ns_loss", no_ns is not None, "Queda latina de n diante de s.", "Manteve ns latino após séc. II.", submitted, max_c, 2.0),
        _stage_check("mansionem_sy_palatal_sonorisation", has_yz is not None, "Palatalização/sonorização s+y > yṣ > yz.", "Faltou yṣ/yz.", submitted, max_c, 5.0),
        _stage_check("mansionem_final_nasal", has_nas is not None, "Nasalização final registrada.", "Faltou nasalização final.", submitted, max_c, 12.0),
    ]


def eval_ingenium(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_pal_n = _find_step(trace, lambda s: "ṇ" in strip_brackets(s["form"]) or "ɲ" in strip_brackets(s["form"]))
    has_dzh = _find_step(trace, lambda s: "dž" in strip_brackets(s["form"]) or "ž" in strip_brackets(s["form"]))
    has_nas = _find_step(trace, lambda s: _has_nasal_vowel(s["form"]) and float(s["century_val"]) >= 11.0)
    return [
        _stage_check("ingenium_ny_palatal", has_pal_n is not None, "Palatalização n+y > ṇ.", "Faltou ṇ palatal.", submitted, max_c, 3.0),
        _stage_check("ingenium_ge_palatal", has_dzh is not None, "Palatalização g+e > dž > ž.", "Faltou dž/ž.", submitted, max_c, 5.0),
        _stage_check("ingenium_double_nasal", has_nas is not None, "Nasalização vocálica registrada.", "Faltou nasalização.", submitted, max_c, 12.0),
    ]


def eval_probam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_v = _find_step(trace, lambda s: "v" in strip_brackets(s["form"]) or "β" in strip_brackets(s["form"]))
    has_oe = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("úǫ", "úę", "œ")))
    return [
        _stage_check("probam_b_to_v", has_v is not None, "Espirantização b > β > v.", "Faltou b > β > v.", submitted, max_c, 4.0),
        _stage_check("probam_o_diphth_to_oe", has_oe is not None, "Ditongação ǫ́ > úǫ > úę > œ́.", "Faltou ditongação/labialização para œ.", submitted, max_c, 12.0),
    ]


def eval_iterum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_d_dh = _find_step(trace, lambda s: "d" in strip_brackets(s["form"]) or "δ" in strip_brackets(s["form"]))
    has_rr = _find_step(trace, lambda s: "rr" in strip_brackets(s["form"]) or "R" in strip_brackets(s["form"]))
    return [
        _stage_check("iterum_dental_lenition", has_d_dh is not None, "Lenição dental t > d > δ.", "Faltou t > d > δ.", submitted, max_c, 6.0),
        _stage_check("iterum_syncope_rr", has_rr is not None, "Assimilação δr > rr.", "Faltou assimilação δr > rr.", submitted, max_c, 11.0),
    ]


def eval_pavorem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    w_loss = _find_step(trace, lambda s: "w" not in strip_brackets(s["form"]) and "β" not in strip_brackets(s["form"]) and float(s["century_val"]) >= 3.0)
    has_oe = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("óų", "éų", "œ")))
    return [
        _stage_check("pavorem_w_loss_before_velar", w_loss is not None, "Queda de β diante de vogal velar tônica.", "Manteve w/β diante de velar.", submitted, max_c, 4.0),
        _stage_check("pavorem_o_diphth_to_oe", has_oe is not None, "Ditongação ọ́ > óų > éų > œ́.", "Faltou evolução para œ́.", submitted, max_c, 12.0),
    ]


def eval_amicum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_g_gamma = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("g", "γ", "y")))
    k_dropped = _find_step(trace, lambda s: "k" not in strip_brackets(s["form"]) and "g" not in strip_brackets(s["form"]) and float(s["century_val"]) >= 9.0)
    return [
        _stage_check("amicum_k_lenition", has_g_gamma is not None, "Sonorização/espirantização k > g > γ > y.", "Faltou cadeia k > g > γ > y.", submitted, max_c, 6.0),
        _stage_check("amicum_y_absorbed_in_i", k_dropped is not None, "Vocalização e absorção do yod em í.", "Faltou queda/absorção final.", submitted, max_c, 10.0),
    ]


def eval_plagam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_gamma_y = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("γ", "y", "į")))
    has_e = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ę́", "ẹ́")) and float(s["century_val"]) >= 12.0)
    return [
        _stage_check("plagam_ga_false_palat", has_gamma_y is not None, "Falsa palatalização g+a > γ > y > į.", "Faltou γ/y/į.", submitted, max_c, 9.0),
        _stage_check("plagam_ai_coalescence", has_e is not None, "Coalescência á+į > ę́.", "Faltou monotongação final.", submitted, max_c, 12.0),
    ]


def eval_pakare(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_g = _find_step(trace, lambda s: "g" in strip_brackets(s["form"]) or "γ" in strip_brackets(s["form"]))
    has_y = _find_step(trace, lambda s: "y" in strip_brackets(s["form"]) or "į" in strip_brackets(s["form"]))
    return [
        _stage_check("pakare_k_to_g", has_g is not None, "Sonorização k > g (séc. IV²).", "Faltou sonorização k > g.", submitted, max_c, 5.0),
        _stage_check("pakare_false_palat_yod", has_y is not None, "Espirantização e palatalização g+a > γ > y.", "Faltou geração de yod.", submitted, max_c, 9.0),
    ]


def eval_unum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_u_pal = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ü", "ǘ", "ǘ̃")))
    has_oe_nas = _find_step(trace, lambda s: "œ̃" in strip_brackets(s["form"]) or "œ̃́" in strip_brackets(s["form"]))
    return [
        _stage_check("unum_u_to_u_palatal", has_u_pal is not None, "Palatalização ū > ü.", "Faltou palatalização ū > ü.", submitted, max_c, 8.0),
        _stage_check("unum_nasal_opening_oe", has_oe_nas is not None, "Nasalização e abertura ǘ̃ > œ̃́.", "Faltou abertura para œ̃́.", submitted, max_c, 14.0),
    ]


def eval_infantem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_nas = _find_step(trace, lambda s: "ã" in strip_brackets(s["form"]))
    t_dropped = _find_step(trace, lambda s: "t" not in strip_brackets(s["form"]) and float(s["century_val"]) >= 13.0)
    return [
        _stage_check("infantem_nasal_a", has_nas is not None, "Nasalização e abertura ẽ > ã.", "Faltou nasalização ã.", submitted, max_c, 12.0),
        _stage_check("infantem_final_t_loss", t_dropped is not None, "Queda de -t pós-consonântico (séc. XIII).", "Manteve -t final após séc. XIII.", submitted, max_c, 13.0),
    ]


def eval_bonum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_closed_o = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ọ", "õ", "ṍ")))
    no_diph = not any(x in strip_brackets(s["form"]) for s in trace for x in ("úǫ", "uǫ", "œ"))
    return [
        _stage_check("bonum_proclitic_closed_o", has_closed_o is not None, "Fechamento proclítico ǫ > ọ e nasalização.", "Faltou fechamento/nasalização de o.", submitted, max_c, 12.0),
        CheckResult("bonum_proclitic_no_diphthong", "PASSED" if no_diph else "FAILED", "Proclítico bloqueou ditongação de ŏ." if no_diph else "Erro: ditongou ŏ em forma proclítica."),
    ]


def eval_vikinum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_dz = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ts", "dz", "z")))
    has_wa = _find_step(trace, lambda s: "wa" in strip_brackets(s["form"]) or "wá" in strip_brackets(s["form"]) or "wę" in strip_brackets(s["form"]))
    has_nas = _find_step(trace, lambda s: _has_nasal_vowel(s["form"]) and float(s["century_val"]) >= 13.0)
    return [
        _stage_check("vikinum_k_i_palatal", has_dz is not None, "Palatalização k+i > yts > ydz > įz.", "Faltou yts/ydz/z.", submitted, max_c, 6.0),
        _stage_check("vikinum_oi_to_wa", has_wa is not None, "Coalescência e+į > wá.", "Faltou evolução para wę/wa.", submitted, max_c, 13.0),
        _stage_check("vikinum_nasal_i_to_e", has_nas is not None, "Nasalização e abertura ĩ > ę̃́.", "Faltou nasalização final.", submitted, max_c, 14.0),
    ]


def eval_fusionem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_yz = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ṣ", "yṣ", "yz", "z")))
    has_nas = _find_step(trace, lambda s: _has_nasal_vowel(s["form"]) and float(s["century_val"]) >= 10.0)
    return [
        _stage_check("fusionem_sy_palatal", has_yz is not None, "Palatalização/sonorização s+y > yṣ > yz.", "Faltou yṣ/yz.", submitted, max_c, 6.0),
        _stage_check("fusionem_final_nasal", has_nas is not None, "Nasalização final ṍ.", "Faltou nasalização final.", submitted, max_c, 12.0),
    ]


def eval_aucellos(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_dz = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ts", "dz", "z")))
    has_l_voc = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ł", "ų", "ọ́")))
    return [
        _stage_check("aucellos_ke_palatal", has_dz is not None, "Palatalização k+e > yts > ydz > z.", "Faltou yts/ydz/z.", submitted, max_c, 6.0),
        _stage_check("aucellos_l_vocalization", has_l_voc is not None, "Vocalização ł > ų e redução do tritongo > ọ́.", "Faltou vocalização de ł.", submitted, max_c, 11.0),
    ]


def eval_melius(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_pal_l = _find_step(trace, lambda s: "ḷ" in strip_brackets(s["form"]))
    has_triphth = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ų", "œ", "yœ")))
    return [
        _stage_check("melius_ly_palatal", has_pal_l is not None, "Palatalização l+y > ḷ.", "Faltou ḷ palatal.", submitted, max_c, 3.0),
        _stage_check("melius_vocalization_to_oe", has_triphth is not None, "Vocalização e redução > yœ́.", "Faltou evolução para yœ́.", submitted, max_c, 12.0),
    ]


def eval_faktum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_yt = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("χt", "yt", "yṭ", "įt")))
    has_e = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("ę", "ę́", "ẹ")))
    return [
        _stage_check("faktum_kt_to_yt", has_yt is not None, "Falsa palatalização kt > χt > yt.", "Faltou kt > χt > yt.", submitted, max_c, 5.0),
        _stage_check("faktum_ai_coalescence", has_e is not None, "Coalescência a+į > ę.", "Faltou monotongação a+į > ę.", submitted, max_c, 12.0),
    ]


def eval_lunam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_u_pal = _find_step(trace, lambda s: "ü" in strip_brackets(s["form"]) or "ǘ" in strip_brackets(s["form"]))
    has_n_kept = _find_step(trace, lambda s: "n" in strip_brackets(s["form"]) and float(s["century_val"]) >= 17.0)
    return [
        _stage_check("lunam_u_to_u_palatal", has_u_pal is not None, "Palatalização ū > ü.", "Faltou ū > ü.", submitted, max_c, 8.0),
        _stage_check("lunam_explosive_n_kept", has_n_kept is not None, "Desnasalização com manutenção de n explosivo.", "Apagou n explosivo indevidamente.", submitted, max_c, 17.0),
    ]


def eval_kausam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_pal = _find_step(trace, lambda s: "tš" in strip_brackets(s["form"]) or "š" in strip_brackets(s["form"]))
    has_z = _find_step(trace, lambda s: "z" in strip_brackets(s["form"]) and float(s["century_val"]) >= 5.0)
    return [
        _stage_check("kausam_2nd_palat_k_a", has_pal is not None, "2ª palatalização k+a > tš > š.", "Faltou tš/š.", submitted, max_c, 6.0),
        _stage_check("kausam_intervoc_s_to_z", has_z is not None, "Sonorização intervocálica s > z.", "Faltou s > z.", submitted, max_c, 5.0),
    ]


def eval_murum(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_u_pal = _find_step(trace, lambda s: "ü" in strip_brackets(s["form"]) or "ǘ" in strip_brackets(s["form"]))
    return [_stage_check("murum_u_to_u_palatal", has_u_pal is not None, "Palatalização ū > ü preservada.", "Faltou ū > ü.", submitted, max_c, 8.0)]


def eval_fidem(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_d_dh = _find_step(trace, lambda s: "δ" in strip_brackets(s["form"]) or "ð" in strip_brackets(s["form"]) or "d" not in strip_brackets(s["form"]))
    has_diph = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("éį", "óį", "úę", "wẹ", "wá")))
    return [
        _stage_check("fidem_dental_lenition", has_d_dh is not None, "Lenição dental intervocálica d > δ > Ø.", "Faltou queda de d.", submitted, max_c, 11.0),
        _stage_check("fidem_spontaneous_diphthong", has_diph is not None, "Ditongação espontânea ẹ́ > éį > wá.", "Faltou ditongação espontânea.", submitted, max_c, 12.0),
    ]


def eval_telam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_diph = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("éį", "óį", "úę", "wẹ", "wá")))
    return [_stage_check("telam_spontaneous_diphthong", has_diph is not None, "Ditongação espontânea ẹ́ > éį > wá.", "Faltou ditongação espontânea.", submitted, max_c, 12.0)]


def eval_portam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    no_diph = not any(x in strip_brackets(s["form"]) for s in trace for x in ("úǫ", "uǫ", "œ"))
    return [CheckResult("portam_checked_o_blocked", "PASSED" if no_diph else "FAILED", "Sílaba travada (-rt-) bloqueou ditongação." if no_diph else "Erro: ditongou ŏ em sílaba travada.")]


def eval_mittere(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    no_diph = not any(x in strip_brackets(s["form"]) for s in trace for x in ("éį", "óį", "wá"))
    degem = _find_step(trace, lambda s: "tt" not in strip_brackets(s["form"]) and float(s["century_val"]) >= 7.0)
    return [
        CheckResult("mittere_checked_e_blocked", "PASSED" if no_diph else "FAILED", "Sílaba travada (-tt-) bloqueou ditongação." if no_diph else "Erro: ditongou ĭ em sílaba travada."),
        _stage_check("mittere_degemination", degem is not None, "Degeminação tt > t.", "Manteve geminada tt.", submitted, max_c, 8.0),
    ]


def eval_gaudia(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_zh = _find_step(trace, lambda s: "dž" in strip_brackets(s["form"]) or "ž" in strip_brackets(s["form"]))
    has_yod = _find_step(trace, lambda s: any(x in strip_brackets(s["form"]) for x in ("y", "į", "w")))
    return [
        _stage_check("gaudia_2nd_palat_g_a", has_zh is not None, "2ª palatalização g+a > dž > ž.", "Faltou dž/ž.", submitted, max_c, 6.0),
        _stage_check("gaudia_dy_false_palat_oi", has_yod is not None, "Falsa palatalização d+y > į e coalescência > wá.", "Faltou yod/coalescência.", submitted, max_c, 9.0),
    ]


def eval_skolam(trace: List[Dict[str, Any]], submitted: bool, max_c: float) -> List[CheckResult]:
    has_proth = _find_step(trace, lambda s: strip_brackets(s["form"]).startswith(("i", "ẹ", "e")) and float(s["century_val"]) >= 2.0)
    premature_loss = _find_step(trace, lambda s: float(s["century_val"]) < 12.5 and "s" not in strip_brackets(s["form"]))
    stage2_loss = _find_step(trace, lambda s: float(s["century_val"]) >= 12.5 and "s" not in strip_brackets(s["form"]))
    return [
        _stage_check("skolam_prothesis", has_proth is not None, "Prótese vocálica em /sk/.", "Faltou prótese vocálica.", submitted, max_c, 2.0),
        CheckResult("skolam_preserve_s_in_stage1", "PASSED" if premature_loss is None else "FAILED", "Conservou /s/ antes de /k/ nos sécs. XI-XII." if premature_loss is None else "Erro: apagou /s/ antes de surda no Estágio 1."),
        _stage_check("skolam_stage2_s_loss", stage2_loss is not None, "Queda de /s/ no Estágio 2 (séc. XIII).", "Não apagou /s/ no Estágio 2.", submitted, max_c, 13.0),
    ]


WORD_EVALUATORS: Dict[str, Callable[[List[Dict[str, Any]], bool, float], List[CheckResult]]] = {
    normalize_nfc(k): v
    for k, v in {
        # Núcleo anterior mantido / dev / prior_hibrido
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
        "[gentíles]": eval_gentiles,
        # Casos reservados (não executados)
        "[mansĭṓnem]": eval_mansionem,
        "[ĭngĕ́nĭŭm]": eval_ingenium,
        # 23 novas palavras da Suíte V5 (40 palavras)
        "[prŏ́bam]": eval_probam,
        "[ĭ́tĕrŭm]": eval_iterum,
        "[pawṓrem]": eval_pavorem,
        "[amī́kŭm]": eval_amicum,
        "[plā́gam]": eval_plagam,
        "[pakáre]": eval_pakare,
        "[ū́nŭm]": eval_unum,
        "[ĭnfántem]": eval_infantem,
        "[bŏ́nŭm]": eval_bonum,
        "[wīkī́nŭm]": eval_vikinum,
        "[fūsĭṓnem]": eval_fusionem,
        "[aukĕ́llos]": eval_aucellos,
        "[mĕ́lĭŭs]": eval_melius,
        "[fáktum]": eval_faktum,
        "[lū́nam]": eval_lunam,
        "[kā́usam]": eval_kausam,
        "[mū́rum]": eval_murum,
        "[fī́dem]": eval_fidem,
        "[tḗlam]": eval_telam,
        "[pŏ́rtam]": eval_portam,
        "[mĭ́ttĕre]": eval_mittere,
        "[gáudĭa]": eval_gaudia,
        "[skólam]": eval_skolam,
    }.items()
}


# ============================================================================
# 4. PIPELINE PRINCIPAL COM PARTIÇÕES ESTRITAS E CONTAGEM POR PALAVRA DISTINTA
# ============================================================================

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

    extra_expected_map: Dict[str, List[str]] = {}
    if suite_path is not None and suite_path.exists():
        with suite_path.open("r", encoding="utf-8") as sf:
            for item in json.load(sf):
                if "target_bourciez" in item:
                    extra_expected_map[normalize_nfc(item["latin"])] = [
                        normalize_nfc(x) for x in item["target_bourciez"]
                    ]

    evaluations: List[WordEvaluation] = []
    for rec in records:
        latin_nfc = normalize_nfc(str(rec.get("latin", "")))
        block = str(rec.get("block", ""))
        partition = classify_partition(latin_nfc, block)
        trace = rec.get("trace", [])
        submitted = bool(rec.get("submitted", False))
        max_c = max((float(s.get("century_val", -2.0)) for s in trace), default=-2.0)

        struct_checks = check_trace_structure_and_backtrack(rec, latin_nfc, extra_expected_map)
        phil_fn = WORD_EVALUATORS.get(latin_nfc)
        if phil_fn is None:
            phil_checks = [CheckResult("word_evaluator_lookup", "FAILED", f"Étimo {latin_nfc} sem avaliador cadastrado (fail-closed).")]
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
                philological_score=round(phil_score, 4),
                checks=all_checks,
            )
        )

    global_stats = _aggregate_subset(evaluations)
    dev_stats = _aggregate_subset([e for e in evaluations if e.partition == "dev"])
    prior_hibrido_stats = _aggregate_subset([e for e in evaluations if e.partition == "prior_hibrido"])
    held_out_stats = _aggregate_subset([e for e in evaluations if e.partition == "held_out"])

    summary = {
        "total_runs": global_stats["runs"],
        "distinct_words": global_stats["distinct_words"],
        "submitted_rate": global_stats["submitted_rate"],
        "structural_ok_rate": global_stats["structural_ok_rate"],
        "final_form_match_rate": global_stats["final_form_match_rate"],
        "completed_word_pass_rate": global_stats["completed_word_pass_rate"],
        "word_majority_pass_rate": global_stats["word_majority_pass_rate"],
        "mean_philological_score": global_stats["mean_philological_score"],
        "stratified": {
            "dev_subset": dev_stats,
            "prior_hibrido_subset": prior_hibrido_stats,
            "held_out_subset": held_out_stats,
        },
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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Avaliador filológico da Suíte V5 (40 palavras).")
    parser.add_argument("results_json", type=Path, help="Caminho para pact_panphon_suite_v2_results.json")
    parser.add_argument("--out", type=Path, default=Path("evaluation_report_v2.json"))
    parser.add_argument("--suite-json", type=Path, default=None, help="JSON da suíte para sobrescrever target_bourciez")
    args = parser.parse_args()
    rep = evaluate_results(args.results_json, args.out, suite_path=args.suite_json)
    print(
        f"Corridas={rep['total_runs']} ({rep['distinct_words']} palavras) | "
        f"Forma final={rep['final_form_match_rate']*100:.1f}% | "
        f"Aprovação completa={rep['completed_word_pass_rate']*100:.1f}%"
    )
