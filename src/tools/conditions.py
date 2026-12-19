"""Validador de condições fonológicas — B1.

check_conditions(rule_id, form) -> {"status": "ok|violated|unknown", "reasons": [...]}

Conservador: condição não interpretável -> "unknown" (não bloqueia), nunca falso "violated".
"""

from __future__ import annotations

import re
import unicodedata
from functools import lru_cache
from pathlib import Path
from typing import Any

from .check import _parse_units, _strip_brackets, _units
from .rules import BY_ID

# ---------- helpers phonétiques ----------

VOWEL_BASES = set("aeiouüœ")
NASAL_TILDE = "̃"
STRESS_ACUTE = "́"

def _norm(s: str) -> str:
    return unicodedata.normalize("NFC", s)

def _has_stress(unit) -> bool:
    return STRESS_ACUTE in "".join(unit.other_diacritics)

def _is_vowel(unit) -> bool:
    return unit.base in VOWEL_BASES

def _is_nasal(unit) -> bool:
    return NASAL_TILDE in "".join(unit.other_diacritics)

def _is_consonant(unit) -> bool:
    return not _is_vowel(unit)

def _quality(unit) -> str | None:
    """'closed' | 'open' | None"""
    marks = "".join(unit.other_diacritics)
    if "̣" in marks:
        return "closed"
    if "̨" in marks:
        return "open"
    return None

def _position_in_word(units: list, idx: int) -> str:
    """'initial' | 'final' | 'internal'"""
    if idx == 0:
        return "initial"
    if idx == len(units) - 1:
        return "final"
    return "internal"

def _syllable_type_around(units: list, vowel_idx: int) -> str:
    """Heurística simples: livre se a vogal não é seguida por consoante (ou consoante + r/l) na mesma sílaba.
    Retorna 'free' | 'checked' | 'unknown'.
    """
    # Esta é uma aproximação; a regra exata depende de hifenização que não temos.
    # Usamos: se a próxima unidade é consoante e não é r/l, tende a ser entravada.
    if vowel_idx + 1 >= len(units):
        return "free"  # final de palavra = livre (para monossílabos tônicos)
    nxt = units[vowel_idx + 1]
    if _is_consonant(nxt):
        if nxt.base in ("r", "l") and vowel_idx + 2 < len(units):
            # oclusiva + r/l passa à sílaba seguinte -> livre
            return "free"
        return "checked"
    return "free"

def _find_vowel_indices(units: list) -> list[int]:
    return [i for i, u in enumerate(units) if _is_vowel(u)]

def _stressed_vowel_idx(units: list) -> int | None:
    for i, u in enumerate(units):
        if _has_stress(u):
            return i
    return None

def _preceding_vowel(units: list, idx: int) -> int | None:
    """Índice da vogal imediatamente anterior a idx."""
    for i in range(idx - 1, -1, -1):
        if _is_vowel(units[i]):
            return i
    return None

def _following_vowel(units: list, idx: int) -> int | None:
    for i in range(idx + 1, len(units)):
        if _is_vowel(units[i]):
            return i
    return None

def _is_intervocalic(units: list, cons_idx: int) -> bool:
    """Consoante em cons_idx está entre duas vogais?"""
    return _preceding_vowel(units, cons_idx) is not None and _following_vowel(units, cons_idx) is not None

def _form_hash(form: str) -> str:
    return _strip_brackets(form)[:16]  # curto para `tried`


# ---------- predicate registry ----------

PREDICATES: dict[str, Any] = {}

def predicate(name: str):
    def deco(fn):
        PREDICATES[name] = fn
        return fn
    return deco


@predicate("initial")
def pred_initial(rule_id: str, form: str, units: list) -> str | None:
    """Vogal/consoante alvo em posição inicial."""
    # Implementado nas regras específicas que sabem qual som alvo
    return "unknown"


@predicate("final")
def pred_final(rule_id: str, form: str, units: list) -> str | None:
    return "unknown"


@predicate("intervocalic")
def pred_intervocalic(rule_id: str, form: str, units: list) -> str | None:
    """Som alvo (consoante) entre duas vogais."""
    # Precisa saber qual consoante a regra muda -> delegado a regras específicas
    return "unknown"


@predicate("before_r_l")
def pred_before_r_l(rule_id: str, form: str, units: list) -> str | None:
    return "unknown"


@predicate("after_palatal")
def pred_after_palatal(rule_id: str, form: str, units: list) -> str | None:
    """Vogal tônica livre precedida de consoante palatal (š, ž, l̮, n̮, y, ç)."""
    s = _strip_brackets(form)
    palatals = {"š", "ž", "l̦", "n̦", "y", "ç", "ẅ", "w"}
    # Heurística: se há palatal antes da vogal tônica
    stressed = _stressed_vowel_idx(units)
    if stressed is None:
        return "unknown"
    # Procurar consoante palatal imediatamente antes
    for i in range(stressed - 1, -1, -1):
        if _is_consonant(units[i]):
            ch = _norm(units[i].base)
            if ch in palatals:
                return "ok"
            break
    return "violated"


@predicate("tonic_free")
def pred_tonic_free(rule_id: str, form: str, units: list) -> str | None:
    stressed = _stressed_vowel_idx(units)
    if stressed is None:
        return "unknown"
    syl = _syllable_type_around(units, stressed)
    return "ok" if syl == "free" else "violated"


@predicate("tonic_checked")
def pred_tonic_checked(rule_id: str, form: str, units: list) -> str | None:
    stressed = _stressed_vowel_idx(units)
    if stressed is None:
        return "unknown"
    syl = _syllable_type_around(units, stressed)
    return "ok" if syl == "checked" else "violated"


@predicate("penultimate_atone")
def pred_penultimate_atone(rule_id: str, form: str, units: list) -> str | None:
    """Vogal penúltima átona em proparoxítono (heurística: 3+ sílabas, penúltima sem acento)."""
    vowel_idxs = _find_vowel_indices(units)
    if len(vowel_idxs) < 3:
        return "violated"  # não é proparoxítono
    penult = vowel_idxs[-2]
    if _has_stress(units[penult]):
        return "violated"
    return "ok"


@predicate("pretonic_internal")
def pred_pretonic_internal(rule_id: str, form: str, units: list) -> str | None:
    """Vogal pré-tônica interna (contrefinal) em sílaba aberta/fechada."""
    # Heurística: vogal antes da tônica, não inicial
    stressed = _stressed_vowel_idx(units)
    if stressed is None or stressed <= 1:
        return "violated"
    pretonic = stressed - 1
    # pular consoantes
    while pretonic >= 0 and _is_consonant(units[pretonic]):
        pretonic -= 1
    if pretonic <= 0:
        return "violated"
    syl = _syllable_type_around(units, pretonic)
    return "ok"  # distinção aberta/fechada é para o `change`, não para validar presença


# ---------- rule-specific condition checkers ----------

# Mapa rule_id -> lista de predicates que devem ser TODOS "ok"
RULE_CONDITIONS: dict[str, list[str]] = {
    # Sonorização: consoante surda intervocálica (incl. C+r)
    "sonorisation": ["intervocalic_target"],
    # b/w latinos: b intervocálico (nunca inicial), w intervocálico
    "b_w_spirant": ["b_not_initial", "w_intervocalic"],
    "w_init_beta": ["w_initial"],
    # Palatalização k+a posição forte
    "palat_ka": ["k_strong_position"],
    # g+a posição forte
    "palat_ga": ["g_strong_position"],
    # g (<k) > y após a,e,i devant a
    "g_a_y": ["g_from_k_after_aei_before_a"],
    # Bloqueio velar g/k + a após o,u
    "g_ou_amuis": ["velar_block_after_ou"],
    # Bartsch: á tônico livre após palatal
    "bartsch_1": ["a_tonic_free_after_palatal"],
    # a inicial livre após palatal
    "a_init_palat": ["a_initial_free_after_palatal"],
    # Ditongação condicionada ę + y/l̮/n̮
    "diph_cond_e": ["e_open_tonic_checked_by_palatal"],
    # Síncope penúltima
    "syncope_pen": ["penultimate_atone_proparox"],
    # Síncope pré-tônica
    "syncope_pret": ["pretonic_internal"],
    # Yod de transição
    "yod_transition": ["yod_transition_target"],
    # Nasalização pré-fechamento
    "nasal_prefermeture": ["nasal_preclosing_target"],
    # Coalescência yod vocalizado
    "coalesc_y": ["coalescence_yod_target"],
    # Vocalização l vélaire
    "vocal_l": ["l_velar_before_consonant"],
    # Queda final
    "amuis_fin": ["final_atone_not_a"],
    # Lei de posição
    "loi_position": ["loi_position_target"],
}


# Funções especiais por regra (o alvo varia)

def check_intervocalic_target(rule_id: str, form: str, units: list) -> str:
    """Para sonorisation: p/t/k/f/s alvos devem ser intervocálicos."""
    s = _strip_brackets(form)
    targets = {"p", "t", "k", "f", "s", "pr", "tr", "kr", "kw"}
    # Procurar ocorrência de alvo que seja intervocálica
    for i, u in enumerate(units):
        if _is_consonant(u) and u.base in ("p", "t", "k", "f", "s"):
            if _is_intervocalic(units, i):
                return "ok"
    return "violated"

def check_b_not_initial(rule_id: str, form: str, units: list) -> str:
    for i, u in enumerate(units):
        if u.base == "b" and i == 0:
            return "violated"
    return "ok"

def check_w_intervocalic(rule_id: str, form: str, units: list) -> str:
    for i, u in enumerate(units):
        if u.base == "w" and _is_intervocalic(units, i):
            return "ok"
    return "violated"

def check_w_initial(rule_id: str, form: str, units: list) -> str:
    if units and units[0].base == "w":
        return "ok"
    return "violated"

def check_k_strong_position(rule_id: str, form: str, units: list) -> str:
    """k + a em posição forte = inicial ou após consoante."""
    s = _strip_brackets(form)
    # Procurar "ka" ou "k a" com k no início ou após consoante
    for i, u in enumerate(units):
        if u.base == "k":
            # Verificar se próximo é 'a' (vogal alvo)
            nxt = _following_vowel(units, i)
            if nxt is not None and units[nxt].base == "a":
                if i == 0 or _is_consonant(units[i - 1]):
                    return "ok"
                return "violated"
    return "unknown"

def check_g_strong_position(rule_id: str, form: str, units: list) -> str:
    for i, u in enumerate(units):
        if u.base == "g":
            nxt = _following_vowel(units, i)
            if nxt is not None and units[nxt].base == "a":
                if i == 0 or _is_consonant(units[i - 1]):
                    return "ok"
                return "violated"
    return "unknown"

def check_g_from_k_after_aei_before_a(rule_id: str, form: str, units: list) -> str:
    """g (<k) após a,e,i e devant a."""
    for i, u in enumerate(units):
        if u.base == "g":
            nxt = _following_vowel(units, i)
            if nxt is not None and units[nxt].base == "a":
                prev_v = _preceding_vowel(units, i)
                if prev_v is not None and units[prev_v].base in ("a", "e", "i"):
                    return "ok"
                return "violated"
    return "unknown"

def check_velar_block_after_ou(rule_id: str, form: str, units: list) -> str:
    """g/k + a após o/u -> bloqueio."""
    for i, u in enumerate(units):
        if u.base in ("k", "g"):
            nxt = _following_vowel(units, i)
            if nxt is not None and units[nxt].base == "a":
                prev_v = _preceding_vowel(units, i)
                if prev_v is not None and units[prev_v].base in ("o", "u", "ọ", "ǫ", "ọ́", "ǫ́"):
                    return "violated"  # bloqueio velar
    return "ok"

def check_a_tonic_free_after_palatal(rule_id: str, form: str, units: list) -> str:
    stressed = _stressed_vowel_idx(units)
    if stressed is None:
        return "unknown"
    if units[stressed].base != "a":
        return "violated"
    syl = _syllable_type_around(units, stressed)
    if syl != "free":
        return "violated"
    # Palatal antes: inclui consoantes palatalizadas (breve below ̮)
    palatals = {"š", "ž", "l̦", "n̦", "y", "ç", "ẅ", "w", "s̮", "z̮", "t̮", "d̮"}
    for i in range(stressed - 1, -1, -1):
        if _is_consonant(units[i]):
            ch = _norm(units[i].base)
            marks = "".join(units[i].other_diacritics)
            if ch in palatals or "̮" in marks:
                return "ok"
            break
    return "violated"

def check_a_initial_free_after_palatal(rule_id: str, form: str, units: list) -> str:
    if not units or not _is_vowel(units[0]) or units[0].base != "a":
        return "violated"
    # Palatal na palavra (inclui palatalizadas com ̮)
    palatals = {"š", "ž", "l̦", "n̦", "y", "ç", "ẅ", "w", "s̮", "z̮", "t̮", "d̮"}
    for u in units:
        if _is_consonant(u):
            ch = _norm(u.base)
            marks = "".join(u.other_diacritics)
            if ch in palatals or "̮" in marks:
                return "ok"
    return "unknown"

def check_e_open_tonic_checked_by_palatal(rule_id: str, form: str, units: list) -> str:
    """ę/ǫ aberto tônico entravado por y/l̮/n̮ (ou consoante palatalizada)."""
    stressed = _stressed_vowel_idx(units)
    if stressed is None:
        return "unknown"
    u = units[stressed]
    if _quality(u) != "open" or u.base not in ("e", "ę", "o", "ǫ"):
        return "violated"
    syl = _syllable_type_around(units, stressed)
    if syl != "checked":
        return "violated"
    # Verificar y/l̮/n̮ ou consoante palatalizada após a vogal
    for i in range(stressed + 1, len(units)):
        if _is_consonant(units[i]):
            ch = _norm(units[i].base)
            marks = "".join(units[i].other_diacritics)
            if ch in ("y", "l̦", "n̦") or "̮" in marks:
                return "ok"
            break
    return "violated"

def check_yod_transition_target(rule_id: str, form: str, units: list) -> str:
    """yod de transição: consoante palatalizada intervocálica (k̮/t̮, s̮, etc.)."""
    for i, u in enumerate(units):
        marks = "".join(u.other_diacritics)
        if "̮" in marks and _is_consonant(u):  # breve below = palatalizada
            if _is_intervocalic(units, i):
                return "ok"
    return "unknown"

def check_nasal_preclosing_target(rule_id: str, form: str, units: list) -> str:
    """ę/ǫ abertas, e 2º elem. de áę, devant m/n/n̮."""
    for i, u in enumerate(units):
        if _is_vowel(u):
            q = _quality(u)
            if q == "open" and u.base in ("e", "o", "ę", "ǫ"):
                # Verificar se próximo é m/n/n̮
                if i + 1 < len(units):
                    nxt = units[i + 1]
                    if nxt.base in ("m", "n") or _norm(nxt.base) == "n̦":
                        return "ok"
    return "unknown"

def check_coalescence_yod_target(rule_id: str, form: str, units: list) -> str:
    """yod vocalizado em i̯ devant consonne ou final."""
    for i, u in enumerate(units):
        if u.base == "y" or _norm(u.base) == "y":
            # Verificar se seguido de consoante ou final
            if i + 1 >= len(units) or _is_consonant(units[i + 1]):
                return "ok"
    return "unknown"

def check_l_velar_before_consonant(rule_id: str, form: str, units: list) -> str:
    for i, u in enumerate(units):
        if _norm(u.base) == "l":
            if i + 1 < len(units) and _is_consonant(units[i + 1]):
                return "ok"
    return "unknown"


def check_penultimate_atone_proparox(rule_id: str, form: str, units: list) -> str:
    """Vogal penúltima átona em proparoxítono (3+ sílabas, penúltima sem acento)."""
    vowel_idxs = _find_vowel_indices(units)
    if len(vowel_idxs) < 3:
        return "violated"
    penult = vowel_idxs[-2]
    if _has_stress(units[penult]):
        return "violated"
    return "ok"


def check_pretonic_internal(rule_id: str, form: str, units: list) -> str:
    """Vogal pré-tônica interna (contrefinal) em sílaba aberta/fechada."""
    stressed = _stressed_vowel_idx(units)
    if stressed is None or stressed <= 1:
        return "violated"
    pretonic = stressed - 1
    while pretonic >= 0 and _is_consonant(units[pretonic]):
        pretonic -= 1
    if pretonic <= 0:
        return "violated"
    return "ok"

def check_final_atone_not_a(rule_id: str, form: str, units: list) -> str:
    """Vogal final átona ≠ a (exceções à parte)."""
    vowel_idxs = _find_vowel_indices(units)
    if not vowel_idxs:
        return "unknown"
    last_v = vowel_idxs[-1]
    if units[last_v].base == "a":
        return "violated"
    return "ok"

def check_loi_position_target(rule_id: str, form: str, units: list) -> str:
    """Lei de posição: vogal média tônica (ẹ/œ̣) em sílaba aberta vs fechada."""
    stressed = _stressed_vowel_idx(units)
    if stressed is None:
        return "unknown"
    u = units[stressed]
    if u.base not in ("e", "o", "ẹ", "ọ", "œ̣"):
        return "unknown"
    syl = _syllable_type_around(units, stressed)
    return "ok"  # A regra aplica-se sempre que há média tônica


# Dispatcher de checkers especiais

SPECIAL_CHECKERS = {
    "intervocalic_target": check_intervocalic_target,
    "b_not_initial": check_b_not_initial,
    "w_intervocalic": check_w_intervocalic,
    "w_initial": check_w_initial,
    "k_strong_position": check_k_strong_position,
    "g_strong_position": check_g_strong_position,
    "g_from_k_after_aei_before_a": check_g_from_k_after_aei_before_a,
    "velar_block_after_ou": check_velar_block_after_ou,
    "a_tonic_free_after_palatal": check_a_tonic_free_after_palatal,
    "a_initial_free_after_palatal": check_a_initial_free_after_palatal,
    "e_open_tonic_checked_by_palatal": check_e_open_tonic_checked_by_palatal,
    "yod_transition_target": check_yod_transition_target,
    "nasal_preclosing_target": check_nasal_preclosing_target,
    "coalescence_yod_target": check_coalescence_yod_target,
    "l_velar_before_consonant": check_l_velar_before_consonant,
    "final_atone_not_a": check_final_atone_not_a,
    "loi_position_target": check_loi_position_target,
    "penultimate_atone_proparox": check_penultimate_atone_proparox,
    "pretonic_internal": check_pretonic_internal,
}


def _parse_change_left(change: str) -> list[str]:
    """Extract the left-hand side (source) of a rule's change field.
    
    e.g., "p > b ; t > d ; k > g" -> ["p", "t", "k"]
    Handles: "V + p > V + b" -> ["V", "p"], "k + a > k̮" -> ["k", "a"]
    Returns list of sound patterns that must be present in the form.
    """
    patterns = set()
    for alt in change.split(";"):
        stages = re.sub(r"\([^)]*\)", " ", alt).split(">")
        if len(stages) < 2:
            continue
        left = stages[0]
        left = re.sub(r"\([^)]*\)", " ", left)
        # Split by +, /, , and whitespace, keep meaningful tokens
        tokens = re.split(r"[\s+/,]+", left)
        for token in tokens:
            token = token.strip()
            if token and token not in ("V", "C", "Ø", "ø", "∅", "0"):
                patterns.add(token)
    return list(patterns)


def _sounds_in_form(form: str) -> set[str]:
    """Return set of all sound patterns present in the form (with diacritics)."""
    units = _units(form)
    sounds = set()
    for u in units:
        # Full sound with all diacritics
        sound = _norm(u.base + "".join(sorted(u.other_diacritics)))
        sounds.add(sound)
        # Base sound without diacritics
        sounds.add(u.base)
        # Also add base + each diacritic individually
        for d in u.other_diacritics:
            sounds.add(_norm(u.base + d))
    return sounds


def can_change(rule_id: str, form: str) -> bool:
    """Quick pre-filter: can this rule potentially apply to this form?
    
    Conservative: returns True if the rule MIGHT apply (i.e., its left-hand side
    pattern could match the form), False only if we're CERTAIN it cannot apply.
    """
    if rule_id not in BY_ID:
        return False
    rule = BY_ID[rule_id]
    change = rule.get("change", "")
    if not change:
        return False
    
    patterns = _parse_change_left(change)
    if not patterns:
        return True  # Unknown pattern, be conservative
    
    form_sounds = _sounds_in_form(form)
    
    # Check if any pattern could match
    for pattern in patterns:
        if pattern in ("V", "C"):
            # Generic vowel/consonant - likely present
            return True
        if pattern in _sounds_in_form(form):
            return True
    return False


def check_conditions(rule_id: str, form: str) -> dict:
    """Interface principal.

    Retorna:
        {"status": "ok|violated|unknown", "reasons": [str]}
    """
    if rule_id not in BY_ID:
        return {"status": "unknown", "reasons": [f"rule {rule_id} not found"]}

    units = _units(form)

    # 1. Checkers especiais declarados em RULE_CONDITIONS
    required = RULE_CONDITIONS.get(rule_id, [])
    reasons = []
    overall = "ok"

    for pred_name in required:
        checker = SPECIAL_CHECKERS.get(pred_name)
        if checker is None:
            reasons.append(f"{pred_name}: no checker implemented")
            overall = "unknown"
            continue
        try:
            result = checker(rule_id, form, units)
        except Exception as e:
            reasons.append(f"{pred_name}: error {e}")
            overall = "unknown"
            continue

        if result == "violated":
            reasons.append(f"{pred_name}: violated")
            overall = "violated"
        elif result == "unknown":
            reasons.append(f"{pred_name}: unknown")
            if overall == "ok":
                overall = "unknown"
        else:  # "ok"
            reasons.append(f"{pred_name}: ok")

    # 2. Para regras sem configuração, tentar predições genéricas (placeholder)
    if not required:
        return {"status": "unknown", "reasons": ["no condition spec for this rule"]}

    return {"status": overall, "reasons": reasons}



if __name__ == "__main__":
    import sys, json
    test_cases = [
        ("sonorisation", "[rípa]"),
        ("sonorisation", "[kantā́rē]"),
        ("b_w_spirant", "[bŏnĭtā́tĕ]"),
        ("b_w_spirant", "[kláwŭ]"),
        ("palat_ka", "[kantā́rē]"),
        ("palat_ka", "[ámika]"),
        ("g_a_y", "[amíga]"),
        ("g_a_y", "[amíga]"),  # a,e,i + a
        ("g_ou_amuis", "[d͜žogátŭ]"),
        ("bartsch_1", "[bayz̮áre]"),
        ("a_init_palat", "[tšavállos]"),
        ("diph_cond_e", "[mę́yyŭ]"),
        ("syncope_pen", "[ánĭma]"),
        ("syncope_pret", "[bŏnĭtā́tĕ]"),
        ("yod_transition", "[bays̮áre]"),
        ("vocal_l", "[áłba]"),
        ("amuis_fin", "[ønœ̣́r]"),
        ("loi_position", "[ǫnœ̣́r]"),
    ]
    for rid, form in test_cases:
        res = check_conditions(rid, form)
        print(f"{rid:20s} {form:20s} -> {res['status']:10s} {res['reasons']}")

if __name__ == "__main__":
    pass
