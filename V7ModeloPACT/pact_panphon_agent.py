from __future__ import annotations

import copy
import difflib
import json
import re
import unicodedata
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

try:
    import panphon  # opcional: há fallback interno completo para traços
    _HAS_PANPHON = True
except ImportError:
    _HAS_PANPHON = False


# ============================================================================
# 1. INVENTÁRIO BOURCIEZ E NORMALIZAÇÃO ATÔMICA (NFD -> NFC)
# ============================================================================

IPA_ONLY_FORBIDDEN = {
    "ɛ": "ę", "ɔ": "ǫ", "ʃ": "š", "ʒ": "ž", "ɲ": "ṇ",
    "ŋ": "ṅ", "ʎ": "ḷ", "ʁ": "R", "ɥ": "ẅ", "ə": "e̥",
    "ˈ": "acento agudo sobre a vogal (ex.: á)",
    "ː": "mácron (ā) para vogal longa latina",
}

BOURCIEZ_VOWEL_BASES = set("aeiouyœæ")

BOURCIEZ_BASE_CHARS = set(
    "abdefghiklmnoprstuvwyz"
    "R"
    "Φβθδχγ"
    "œæ"
    "Ø"
)

VALID_COMBINING_MARKS = {
    "\u0301",  # agudo (tônica)
    "\u0304",  # mácron (longa)
    "\u0306",  # bráquia (breve)
    "\u0303",  # til (nasal - exclusivo de vogais)
    "\u0308",  # trema (palatalização / labio-palatal)
    "\u0302",  # circunflexo
    "\u030C",  # caron (š, ž)
    "\u0323",  # ponto subscrito (fechamento / palatal)
    "\u0328",  # ogonek (abertura)
    "\u0325",  # círculo subscrito (e̥)
    "\u032F",  # bráquia invertida subscrita (į, ų)
    "\u032E",  # bráquia subscrita (k̮, t̮)
    "\u0307",  # ponto sobrescrito (ṅ)
    "\u0335",  # traço médio (ł)
}

VOICELESS_TO_VOICED_CONSONANTS = {
    "p": {"b"},
    "t": {"d"},
    "k": {"g"},
    "f": {"v"},
    "s": {"z"},
}


def normalize_nfc(text: str) -> str:
    return unicodedata.normalize("NFC", text.strip())


def segment_bourciez_tokens(form: str) -> List[str]:
    """Agrupa cada caractere base com seus diacríticos combinantes (NFD -> NFC por token)."""
    clean = normalize_nfc(form).strip("[]()")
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


def describe_segment_edits(before: str, after: str) -> List[Dict[str, List[str]]]:
    old = segment_bourciez_tokens(before)
    new = segment_bourciez_tokens(after)
    return [{"removed": old[i1:i2], "added": new[j1:j2]}
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes()
            if tag != "equal"]


def check_bourciez_alphabet(form: str) -> Optional[str]:
    """Valida base (nfd_tok[0]) e diacríticos combinantes (nfd_tok[1:]) de cada token."""
    if not form or not form.strip():
        return "INVALID_SYMBOL: forma vazia."
    tokens = segment_bourciez_tokens(form)
    if not tokens:
        return "INVALID_SYMBOL: forma sem segmentos."

    for tok in tokens:
        nfd_tok = unicodedata.normalize("NFD", tok)
        base = nfd_tok[0]
        marks = nfd_tok[1:]
        if base in IPA_ONLY_FORBIDDEN:
            return (
                f"INVALID_SYMBOL: '{base}' pertence à API/externo; "
                f"em Bourciez use '{IPA_ONLY_FORBIDDEN[base]}'."
            )
        if base not in BOURCIEZ_BASE_CHARS:
            return f"INVALID_SYMBOL: caractere base '{base}' inválido em Bourciez."
        for m in marks:
            if m not in VALID_COMBINING_MARKS:
                return f"INVALID_SYMBOL: diacrítico U+{ord(m):04X} inválido em '{tok}'."
            if m == "\u0303" and base not in BOURCIEZ_VOWEL_BASES:
                return (
                    f"INVALID_SYMBOL: til de nasalização (U+0303) só é permitido sobre "
                    f"vogais, não sobre consoante '{base}' em '{tok}'."
                )
            if m == "\u0301" and base not in BOURCIEZ_VOWEL_BASES:
                return f"INVALID_SYMBOL: acento tônico só é permitido em vogal, não em '{tok}'."
    return None


# ============================================================================
# 2. INJETOR DE PISTAS PANPHON + EVIDÊNCIA DEFEASIBLE (HEPTATAX)
# ============================================================================

BOURCIEZ_TO_IPA = {
    "ę": "ɛ", "ǫ": "ɔ", "ẹ": "e", "ọ": "o", "œ̣": "ø", "œ̨": "œ",
    "ü": "y", "ẅ": "ɥ", "š": "ʃ", "ž": "ʒ", "ṇ": "ɲ", "ṅ": "ŋ",
    "ḷ": "ʎ", "R": "ʁ", "e̥": "ə", "β": "β", "γ": "ɣ", "δ": "ð",
    "į": "j", "ų": "w", "ł": "ɫ",
}

FALLBACK_FEATURES = {
    "p": "-syl -son -cont -voi +lab", "b": "-syl -son -cont +voi +lab",
    "t": "-syl -son -cont -voi +cor +ant", "d": "-syl -son -cont +voi +cor +ant",
    "k": "-syl -son -cont -voi +hi +back", "g": "-syl -son -cont +voi +hi +back",
    "f": "-syl -son +cont -voi +lab", "v": "-syl -son +cont +voi +lab",
    "s": "-syl -son +cont -voi +cor +strid", "z": "-syl -son +cont +voi +cor +strid",
    "š": "-syl -son +cont -voi +cor -ant +strid", "ž": "-syl -son +cont +voi +cor -ant +strid",
    "m": "-syl +son -cont +nas +lab", "n": "-syl +son -cont +nas +cor +ant",
    "ṇ": "-syl +son -cont +nas +cor +hi", "ṅ": "-syl +son -cont +nas +hi +back",
    "l": "-syl +son +cont +lat +cor", "ł": "-syl +son +cont +lat +back",
    "r": "-syl +son +cont +cor", "R": "-syl +son +cont +back",
    "y": "-syl +son +cont -cons +hi -back", "w": "-syl +son +cont -cons +hi +back +round",
    "β": "-syl -son +cont +voi +lab", "δ": "-syl -son +cont +voi +cor +ant",
    "γ": "-syl -son +cont +voi +hi +back",
}

DEFEASIBLE_PERIOD_HINTS = [
    (-2.0, 1.9, "Queda de -m final; síncope precoce; w > β."),
    (2.0, 4.9, "Abertura de breves / fechamento de iniciais; síncope pretônica; sonorização intervocálica (séc. IV²); palatalização k+e/i ou n+y."),
    (5.0, 8.5, "Ditongação espontânea de vogais tônicas livres; espirantização d > δ (sécs. VI-VIII); apócope de finais (exceto -a); simplificação de geminadas."),
    (8.6, 12.9, "Nasalização vocálica diante de N; queda de δ/θ; queda de /s/ Estágio 1 antes de sonora/nasal/líquida (sécs. XI-XII); vocalização ł > ų."),
    (13.0, 16.9, "Queda de /s/ Estágio 2 antes de surda (séc. XIII); simplificação de africadas (tš>š, ts>s); monotongação."),
    (17.0, 18.5, "Desnasalização parcial diante de consoante nasal implosiva; r apico-alveolar > R dorso-velar; queda de e mudo final."),
]


class PanPhonHintInjector:
    def __init__(self) -> None:
        self.ft = panphon.FeatureTable() if _HAS_PANPHON else None

    def _strip_prosody(self, tok: str) -> str:
        nfd = unicodedata.normalize("NFD", tok)
        stripped = "".join(c for c in nfd if c not in {"\u0301", "\u0304", "\u0306"})
        return unicodedata.normalize("NFC", stripped)

    def _bourciez_tok_to_ipa(self, tok: str) -> str:
        nfd = unicodedata.normalize("NFD", tok)
        base = nfd[0]
        key = self._strip_prosody(tok)
        if key in BOURCIEZ_TO_IPA:
            return BOURCIEZ_TO_IPA[key]
        if base in BOURCIEZ_TO_IPA:
            return BOURCIEZ_TO_IPA[base]
        return key

    def describe_word_features(self, form: str) -> str:
        tokens = segment_bourciez_tokens(form)
        parts: List[str] = []
        for tok in tokens:
            nfd = unicodedata.normalize("NFD", tok)
            base = nfd[0]
            tonic = " [TÔNICA]" if "\u0301" in nfd else ""
            qty = " [LONGA]" if "\u0304" in nfd else (" [BREVE]" if "\u0306" in nfd else "")
            nasal = " [NASAL]" if "\u0303" in nfd else ""
            ipa = self._bourciez_tok_to_ipa(tok)

            if self.ft is not None:
                seg = self.ft.fts(ipa)
                if seg is not None:
                    key_fts = [
                        k for k in ("syl", "son", "cons", "cont", "nas", "voi", "ant", "cor", "lab", "hi", "back", "round")
                        if seg.data.get(k, 0) == 1
                    ]
                    feat_str = "+" + " +".join(key_fts) if key_fts else "neutro"
                    parts.append(f"{tok}({feat_str}{tonic}{qty}{nasal})")
                    continue

            key_no_pros = self._strip_prosody(tok)
            if key_no_pros in FALLBACK_FEATURES:
                fb = FALLBACK_FEATURES[key_no_pros]
            elif base in BOURCIEZ_VOWEL_BASES:
                fb = "+syl +son +cont -cons"
            else:
                fb = "-syl +cons"
            parts.append(f"{tok}({fb}{tonic}{qty}{nasal})")

        intervoc: List[str] = []
        for i in range(1, len(tokens) - 1):
            b_prev = unicodedata.normalize("NFD", tokens[i - 1])[0]
            b_curr = unicodedata.normalize("NFD", tokens[i])[0]
            b_next = unicodedata.normalize("NFD", tokens[i + 1])[0]
            if b_prev in BOURCIEZ_VOWEL_BASES and b_curr not in BOURCIEZ_VOWEL_BASES and b_next in BOURCIEZ_VOWEL_BASES:
                intervoc.append(f"{tokens[i - 1]}_{tokens[i]}_{tokens[i + 1]}")

        ctx_note = f" | Intervocálicos: {', '.join(intervoc)}" if intervoc else ""
        source = "PanPhon com fallback por segmento" if self.ft is not None else "fallback simplificado (PanPhon indisponível)"
        return f"Segmentos [{source}]: " + " ".join(parts) + ctx_note

    def get_defeasible_hints(self, century_val: float) -> str:
        hints = [h for lo, hi, h in DEFEASIBLE_PERIOD_HINTS if lo <= century_val <= hi]
        if not hints and century_val < 2.0:
            hints = [DEFEASIBLE_PERIOD_HINTS[0][2]]
        elif not hints:
            hints = [DEFEASIBLE_PERIOD_HINTS[-1][2]]
        return "Pistas cronológicas (revisáveis): " + " ".join(hints)


# ============================================================================
# 3. PARSER DE SÉCULOS, INVARIANTES HISTÓRICOS E VERIFICADOR MÍNIMO
# ============================================================================

ROMAN_MAP = {"I": 1, "V": 5, "X": 10}

KNOWN_RULE_FAMILIES = {
    "syncope", "apocope", "sonorisation", "lenition", "spirantisation",
    "palatalisation", "despalatalisation", "diphtongaison", "monophtongaison",
    "coalescence", "nasalisation", "desnasalisation", "vocalisation",
    "assimilation", "dissimilation", "simplification", "gemination",
    "degemination", "prothese", "epenthese", "amuissement", "amuïssement",
    "ouverture", "fermeture", "reduction", "bartsch", "differenciation",
    "assourdissement", "desafrication", "chute", "effacement", "relachement",
    "renforcement", "metathese", "neutralisation", "deplacement",
}


def _roman_to_int(roman: str) -> Optional[int]:
    total, prev = 0, 0
    for ch in reversed(roman.upper()):
        val = ROMAN_MAP.get(ch)
        if val is None:
            return None
        total += -val if val < prev else val
        prev = val
    return total


def parse_century_to_float(label: str) -> Optional[float]:
    txt = label.strip().upper()
    if txt in {"LATIN", "LATIN CLASSIQUE", "CL"}:
        return -2.0
    if txt == "MF":
        return 14.5
    if txt == "FM":
        return 18.0
    m = re.search(r"\b([IVX]+)(?:ER|E|ÈME)?\b", txt)
    if not m:
        return None
    century = _roman_to_int(m.group(1))
    if century is None:
        return None
    if "AV." in txt or "AV " in txt:
        return -float(century)
    sub = 0.1 if ("¹" in txt or ".1" in txt) else (0.2 if ("²" in txt or ".2" in txt) else 0.0)
    return float(century) + sub


def count_tonic_vowels(form: str) -> int:
    return sum(1 for tok in segment_bourciez_tokens(form)
               if unicodedata.normalize("NFD", tok)[0] in BOURCIEZ_VOWEL_BASES
               and "\u0301" in unicodedata.normalize("NFD", tok))


def token_edit_distance(a: List[str], b: List[str]) -> int:
    """Distância de Levenshtein em nível de segmento Bourciez."""
    m, n = len(a), len(b)
    dp = list(range(n + 1))
    for i in range(1, m + 1):
        prev = dp[0]
        dp[0] = i
        for j in range(1, n + 1):
            cur = dp[j]
            if a[i - 1] == b[j - 1]:
                dp[j] = prev
            else:
                dp[j] = 1 + min(prev, dp[j], dp[j - 1])
            prev = cur
    return dp[n]


def _is_intervocalic_at(tokens: List[str], idx: int) -> bool:
    if idx <= 0 or idx >= len(tokens) - 1:
        return False
    b_prev = unicodedata.normalize("NFD", tokens[idx - 1])[0]
    b_curr = unicodedata.normalize("NFD", tokens[idx])[0]
    b_next = unicodedata.normalize("NFD", tokens[idx + 1])[0]
    return b_prev in BOURCIEZ_VOWEL_BASES and b_curr not in BOURCIEZ_VOWEL_BASES and b_next in BOURCIEZ_VOWEL_BASES


def check_rule_plausibility(
    rule_name: str,
    prev_tokens: List[str],
    new_tokens: List[str],
    strict_rule_names: bool = True,
) -> Optional[str]:
    """
    Verificação histórica/estrutural leve:
    - Rejeita nomes vazios ou fora das famílias diacrônicas conhecidas;
    - Limita a distância de edição por passo (<= 3 segmentos);
    - Checa pré-condições contextuais locais (no segmento efetivamente alterado):
      * nasalisation exige til em VOGAL (não consoante) e consoante nasal próxima;
      * sonorisation_intervocalique exige que o segmento alterado esteja em V_V.
    """
    r_low = unicodedata.normalize("NFKD", rule_name.strip().lower()).encode("ascii", "ignore").decode("ascii")
    # Sinônimos explícitos, sem relaxar as verificações da família correspondente.
    for source, target in (("sincope", "syncope"), ("queda", "chute"),
                           ("sonorizacao", "sonorisation"), ("nasalizacao", "nasalisation"),
                           ("palatalizacao", "palatalisation"), ("vocalizacao", "vocalisation"),
                           ("espirantizacao", "spirantisation"), ("lenicao", "lenition")):
        r_low = re.sub(r"\b" + source + r"\b", target, r_low)
    if not r_low or len(r_low) < 3:
        return "RULE_ERROR: nome de regra vazio ou curto demais."

    if strict_rule_names and not any(fam in r_low for fam in KNOWN_RULE_FAMILIES):
        return (
            f"RULE_ERROR: '{rule_name}' não pertence a nenhuma família diacrônica reconhecida "
            f"(ex.: syncope, sonorisation, palatalisation, diphtongaison, nasalisation, apocope, ouverture, fermeture)."
        )

    families = {fam for fam in KNOWN_RULE_FAMILIES if re.search(r"(?<![a-z])" + re.escape(fam) + r"(?![a-z])", r_low)}
    if not families:
        return "RULE_ERROR: família de regra não identificada como termo independente."
    if len(families) > 1:
        return "RULE_UNSUPPORTED: declare uma única família de regra por etapa."

    dist = token_edit_distance(prev_tokens, new_tokens)
    if dist > 3:
        return (
            f"STEP_GRANULARITY_ERROR: a transição alterou {dist} segmentos de uma vez "
            f"(máximo permitido por turno: 3). Aplique uma mudança fonética por vez."
        )

    edits = [(tag, i1, i2, j1, j2) for tag, i1, i2, j1, j2 in
             difflib.SequenceMatcher(None, prev_tokens, new_tokens, autojunk=False).get_opcodes() if tag != "equal"]
    if not edits:
        return "RULE_CONTEXT_ERROR: não houve alteração de segmentos."

    # Uma especificação explícita no nome não pode apontar para outro segmento.
    source = re.search(r"\b(?:de|do|da)\s*/([^/]+)/", rule_name, flags=re.IGNORECASE)
    if "/" in rule_name and not source:
        return "RULE_UNSUPPORTED: segmentos declarados sem sintaxe inequívoca 'de /origem/'."
    if source:
        declared = segment_bourciez_tokens(source.group(1))
        removed = [token for _, i1, i2, _, _ in edits for token in prev_tokens[i1:i2]]
        if not declared or not all(token in removed for token in declared):
            return f"RULE_CONTEXT_ERROR: segmento declarado /{source.group(1)}/ não corresponde ao segmento alterado."
        destination = re.search(r"\b(?:para|por|en)\s*/([^/]+)/", rule_name, flags=re.IGNORECASE)
        if destination:
            declared_after = segment_bourciez_tokens(destination.group(1))
            added = [token for _, _, _, j1, j2 in edits for token in new_tokens[j1:j2]]
            if not declared_after or not all(token in added for token in declared_after):
                return f"RULE_CONTEXT_ERROR: segmento de destino /{destination.group(1)}/ não corresponde à alteração."

    # Só estas famílias possuem verificações locais de alteração neste piloto.
    # Uma família reconhecida pelo nome, sem uma regra específica, não basta.
    is_final_m = "chute" in r_low and re.search(r"(?:^|\s)-?m\s+final\b", r_low)
    if not ("syncope" in r_low or "apocope" in r_low or is_final_m or
            ("nasalisation" in r_low and "desnasalisation" not in r_low) or
            ("sonorisation" in r_low and "intervocal" in r_low)):
        return "RULE_UNSUPPORTED: família sem verificação específica de transição; não é possível aprovar com segurança."

    if "syncope" in r_low:
        if len(edits) != 1:
            return "RULE_CONTEXT_ERROR: síncope exige uma única supressão interna de vogal átona."
        tag, i1, i2, j1, j2 = edits[0]
        if (tag != "delete" or i2 - i1 != 1 or not (0 < i1 < len(prev_tokens) - 1)
            or unicodedata.normalize("NFD", prev_tokens[i1])[0] not in BOURCIEZ_VOWEL_BASES
            or "\u0301" in unicodedata.normalize("NFD", prev_tokens[i1])
            or unicodedata.normalize("NFD", prev_tokens[i1 - 1])[0] in BOURCIEZ_VOWEL_BASES
            or unicodedata.normalize("NFD", prev_tokens[i1 + 1])[0] in BOURCIEZ_VOWEL_BASES):
            return "RULE_CONTEXT_ERROR: síncope exige apagar somente uma vogal átona interna entre consoantes."

    if "apocope" in r_low:
        if (len(edits) != 1 or edits[0][0] != "delete" or edits[0][2] != len(prev_tokens)
            or any("\u0301" in unicodedata.normalize("NFD", tok) for tok in prev_tokens[edits[0][1]:edits[0][2]])):
            return "RULE_CONTEXT_ERROR: apócope exige apenas supressão final sem apagar a vogal tônica."

    if "chute" in r_low and re.search(r"(?:^|\s)-?m\s+final\b", r_low):
        if not prev_tokens or unicodedata.normalize("NFD", prev_tokens[-1])[0] != "m" or new_tokens != prev_tokens[:-1]:
            return "RULE_CONTEXT_ERROR: queda de m final exige remover exatamente o m no fim da forma."

    if ("syncope" in r_low or "apocope" in r_low or "chute" in r_low or "amuissement" in r_low) and len(new_tokens) >= len(prev_tokens):
        return f"RULE_COHERENCE_ERROR: '{rule_name}' deve reduzir o número de segmentos."

    if ("prothese" in r_low or "epenthese" in r_low) and len(new_tokens) <= len(prev_tokens):
        return f"RULE_COHERENCE_ERROR: '{rule_name}' deve inserir ao menos um segmento."

    if "nasalisation" in r_low and "desnasalisation" not in r_low:
        nasalized = []
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, prev_tokens, new_tokens, autojunk=False).get_opcodes():
            if tag == "replace" and i2 - i1 == j2 - j1:
                for i, j in zip(range(i1, i2), range(j1, j2)):
                    old = unicodedata.normalize("NFD", prev_tokens[i])
                    new = unicodedata.normalize("NFD", new_tokens[j])
                    if "\u0303" in new and "\u0303" not in old and new.replace("\u0303", "") == old:
                        nasalized.append(i)
        if len(edits) != 1 or len(nasalized) != 1 or edits[0][2] - edits[0][1] != 1 or edits[0][4] - edits[0][3] != 1 or any(
            not any(0 <= j < len(prev_tokens) and unicodedata.normalize("NFD", prev_tokens[j])[0] in {"m", "n"}
                    for j in (i - 1, i + 1)) for i in nasalized
        ):
            return "RULE_CONTEXT_ERROR: nasalizacao exige vogal modificada adjacente a nasal."
        has_nasal_cons = any(
            unicodedata.normalize("NFD", t)[0] in {"m", "n", "ṇ", "ṅ"} or t in {"ṇ", "ṅ"}
            for t in prev_tokens
        )
        has_nasal_vowel_out = any(
            "\u0303" in unicodedata.normalize("NFD", t)
            and unicodedata.normalize("NFD", t)[0] in BOURCIEZ_VOWEL_BASES
            for t in new_tokens
        )
        if not has_nasal_cons or not has_nasal_vowel_out:
            return (
                f"RULE_CONTEXT_ERROR: '{rule_name}' exige consoante nasal no contexto "
                f"e vogal nasalizada (til sobre vogal) na saída."
            )

    if "sonorisation" in r_low and "intervocal" in r_low:
        changes = [(i1, i2, j1, j2) for tag, i1, i2, j1, j2 in
                   difflib.SequenceMatcher(None, prev_tokens, new_tokens, autojunk=False).get_opcodes() if tag != "equal"]
        if len(changes) != 1 or any(i2 - i1 != 1 or j2 - j1 != 1 or
                              not _is_intervocalic_at(prev_tokens, i1) or
                              unicodedata.normalize("NFD", new_tokens[j1])[0] not in
                              VOICELESS_TO_VOICED_CONSONANTS.get(unicodedata.normalize("NFD", prev_tokens[i1])[0], set())
                              for i1, i2, j1, j2 in changes):
            return "RULE_CONTEXT_ERROR: sonorizacao exige uma troca surda-sonora valida em contexto intervocalico."
        sm = difflib.SequenceMatcher(None, prev_tokens, new_tokens)
        changed_prev_indices: List[int] = []
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                continue
            for idx in range(i1, i2):
                changed_prev_indices.append(idx)

        if not changed_prev_indices:
            return f"RULE_CONTEXT_ERROR: '{rule_name}' não alterou nenhum segmento."

        # Exige que ao menos um segmento alterado esteja de fato em posição intervocálica
        # e proíbe alterar consoante inicial (idx == 0) ou final (idx == len - 1) sob esta regra.
        if any(idx == 0 or idx == len(prev_tokens) - 1 for idx in changed_prev_indices):
            return (
                f"RULE_CONTEXT_ERROR: '{rule_name}' não pode alterar segmento inicial ou final "
                f"(não é posição intervocálica)."
            )
        if not any(_is_intervocalic_at(prev_tokens, idx) for idx in changed_prev_indices):
            return (
                f"RULE_CONTEXT_ERROR: '{rule_name}' exige que o segmento efetivamente alterado "
                f"esteja entre duas vogais (V_V)."
            )

    return None


@dataclass
class DerivationState:
    form: str
    century_label: str
    century_val: float
    rule_applied: str


@dataclass
class MinimalPhoneticVerifier:
    initial_form: str
    initial_century: str = "Latin"
    min_submit_century: float = 17.0
    min_steps_before_submit: int = 3
    max_century_jump_per_step: float = 8.0
    strict_rule_names: bool = True
    history: List[DerivationState] = field(default_factory=list)
    invalid_branches: List[str] = field(default_factory=list)
    validated_cache: Dict[Tuple[str, str], str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.initial_form = normalize_nfc(self.initial_form)
        err = check_bourciez_alphabet(self.initial_form)
        if err:
            raise ValueError(f"Étimo inicial inválido: {err}")
        if not self.initial_form.startswith("[") or not self.initial_form.endswith("]") or count_tonic_vowels(self.initial_form) != 1:
            raise ValueError("Étimo inicial deve estar entre colchetes e ter exatamente uma vogal tônica.")
        c_val = parse_century_to_float(self.initial_century) or -2.0
        self.history.append(DerivationState(self.initial_form, self.initial_century, c_val, "INIT"))

    @property
    def current(self) -> DerivationState:
        return self.history[-1]

    def verify_step(
        self,
        action_type: str,
        rule_name: str,
        declared_century: str,
        new_form: str,
        backtrack_steps: int = 1,
    ) -> Tuple[bool, str]:
        act = action_type.strip().upper()
        new_form_nfc = normalize_nfc(new_form)

        if act == "BACKTRACK":
            if backtrack_steps < 1:
                return False, "BACKTRACK_ERROR: backtrack_steps deve ser >= 1."
            if len(self.history) <= backtrack_steps:
                return False, "BACKTRACK_ERROR: sem estados anteriores suficientes para recuar."
            failed = self.current
            self.invalid_branches.append(f"{failed.century_label} {failed.form} ({failed.rule_applied})")
            for _ in range(backtrack_steps):
                self.history.pop()
            return True, f"STATE_RESTORED: {self.current.century_label} {self.current.form}. Ramo descartado."

        if act == "SUBMIT":
            applied_steps = len(self.history) - 1
            if applied_steps < self.min_steps_before_submit:
                return (
                    False,
                    f"EARLY_SUBMIT: apenas {applied_steps} etapa(s) aplicada(s); "
                    f"são necessárias ao menos {self.min_steps_before_submit} etapas históricas antes de submeter.",
                )
            if self.current.century_val < self.min_submit_century:
                return (
                    False,
                    f"EARLY_SUBMIT: parado em {self.current.century_label} {self.current.form}; "
                    f"avance até o francês moderno (séc. XVII-XVIII).",
                )
            return True, f"SUBMIT_RECORDED: {self.current.century_label} {self.current.form}; aguarda avaliação independente."

        if act != "APPLY":
            return False, f"ACTION_ERROR: ação '{action_type}' inválida."

        err_alpha = check_bourciez_alphabet(new_form_nfc)
        if err_alpha:
            return False, err_alpha

        c_val = parse_century_to_float(declared_century)
        if c_val is None:
            return False, f"CHRONOLOGY_ERROR: século '{declared_century}' inválido."
        if c_val < self.current.century_val:
            return False, f"CHRONOLOGY_ERROR: {declared_century} < {self.current.century_label}. Use BACKTRACK."
        if (c_val - self.current.century_val) > self.max_century_jump_per_step:
            return (
                False,
                f"CHRONOLOGY_JUMP_ERROR: salto de {self.current.century_label} para {declared_century} "
                f"excede o limite de {self.max_century_jump_per_step:.0f} séculos por etapa; "
                f"máximo numérico a partir do estado atual: {self.current.century_val + self.max_century_jump_per_step:g}. "
                "Escolha uma etapa anterior fundamentada ou ABSTAIN; não invente datas.",
            )

        if not new_form_nfc.startswith("[") or not new_form_nfc.endswith("]"):
            return False, "PROSODY_ERROR: a forma deve vir entre colchetes, ex.: [bọntáte]."
        if new_form_nfc == self.current.form:
            return False, "NO_OP_ERROR: a forma não mudou."
        if count_tonic_vowels(new_form_nfc) != 1:
            return False, f"PROSODY_ERROR: deve haver exatamente 1 vogal tônica com acento agudo em {new_form_nfc}."

        prev_toks = segment_bourciez_tokens(self.current.form)
        new_toks = segment_bourciez_tokens(new_form_nfc)
        err_rule = check_rule_plausibility(
            rule_name, prev_toks, new_toks, strict_rule_names=self.strict_rule_names
        )
        if err_rule:
            return False, err_rule

        self.validated_cache[(self.current.form, rule_name)] = new_form_nfc
        self.history.append(DerivationState(new_form_nfc, declared_century, c_val, rule_name))
        return True, f"OK: {declared_century} {new_form_nfc}."


# ============================================================================
# 4. PROXY PACT + CLIENTE OLLAMA + AUDITOR BINÁRIO ESTRITO (FAIL-CLOSED)
# ============================================================================

@dataclass
class OllamaConfig:
    model: str = "qwen3:8b"
    auditor_model: Optional[str] = None
    base_url: str = "http://localhost:11434"
    temperature: float = 0.2
    num_ctx: int = 4096
    auditor_num_ctx: int = 4096
    num_predict: int = 768
    enable_thinking: bool = False
    timeout_sec: int = 120
    seed: Optional[int] = None
    top_p: Optional[float] = None
    top_k: Optional[int] = None


@dataclass
class PactTurn:
    action: str
    state: str
    result: str
    raw_summary: str


@dataclass
class AgentStepCall:
    action_type: str
    rule_name: str
    declared_century: str
    new_form: str
    backtrack_steps: int = 1
    raw_json: str = ""


def parse_strict_bool(val: Any) -> Optional[bool]:
    if isinstance(val, bool):
        return val
    if isinstance(val, str):
        low = val.strip().lower()
        if low == "true":
            return True
        if low == "false":
            return False
    return None


def parse_pact_and_step(output: str) -> Tuple[Optional[PactTurn], Optional[AgentStepCall], Optional[str]]:
    no_think = re.sub(r"<think>.*?</think>", "", output, flags=re.DOTALL).strip()
    m_sum = re.search(r"<summary>(.*?)</summary>", no_think, flags=re.DOTALL)
    if not m_sum:
        return None, None, "FORMAT_ERROR: bloco <summary> ausente."

    block = m_sum.group(1)
    fields: Dict[str, str] = {}
    for tag in ("action", "state", "result"):
        m_tag = re.search(rf"<{tag}>(.*?)</{tag}>", block, flags=re.DOTALL)
        if not m_tag or not m_tag.group(1).strip():
            return None, None, f"FORMAT_ERROR: <{tag}> ausente ou vazio."
        fields[tag] = m_tag.group(1).strip()

    m_step = re.search(r"<step>\s*(\{.*?\})\s*</step>", no_think, flags=re.DOTALL)
    if not m_step:
        return (
            PactTurn(fields["action"], fields["state"], fields["result"], f"<summary>{block}</summary>"),
            None,
            "FORMAT_ERROR: <step>{...}</step> ausente.",
        )

    try:
        data = json.loads(m_step.group(1))
    except json.JSONDecodeError as exc:
        return None, None, f"FORMAT_ERROR: JSON inválido em <step>: {exc}"
    if not isinstance(data, dict):
        return None, None, "FORMAT_ERROR: <step> deve conter um objeto JSON."

    for req in ("action_type", "rule_name", "century", "new_form"):
        if req not in data:
            return None, None, f"FORMAT_ERROR: campo '{req}' ausente em <step>."

    if not isinstance(data.get("backtrack_steps", 1), int) or isinstance(data.get("backtrack_steps", 1), bool):
        return None, None, "FORMAT_ERROR: backtrack_steps deve ser inteiro."
    step = AgentStepCall(
        action_type=str(data["action_type"]),
        rule_name=str(data["rule_name"]),
        declared_century=str(data["century"]),
        new_form=str(data["new_form"]),
        backtrack_steps=int(data.get("backtrack_steps", 1)),
        raw_json=m_step.group(1),
    )
    return PactTurn(fields["action"], fields["state"], fields["result"], f"<summary>{block}</summary>"), step, None


def call_ollama_chat(
    messages: List[Dict[str, str]],
    cfg: OllamaConfig,
    model_override: Optional[str] = None,
    role: str = "proposer",
) -> Tuple[str, Dict[str, Any]]:
    url = f"{cfg.base_url.rstrip('/')}/api/chat"
    payload: Dict[str, Any] = {
        "model": model_override or cfg.model,
        "messages": messages,
        "stream": False,
        "think": cfg.enable_thinking,
        "options": {
            "temperature": cfg.temperature,
            "num_ctx": cfg.auditor_num_ctx if role == "auditor" else cfg.num_ctx,
            "num_predict": cfg.num_predict,
        },
    }
    for key, value in (("seed", cfg.seed), ("top_p", cfg.top_p), ("top_k", cfg.top_k)):
        if value is not None:
            payload["options"][key] = value
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=cfg.timeout_sec) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Erro ao conectar ao Ollama ({url}): {exc}") from exc

    stats = {
        "prompt_tokens": int(body.get("prompt_eval_count", 0)),
        "completion_tokens": int(body.get("eval_count", 0)),
        "done_reason": body.get("done_reason"),
        "total_duration_ns": body.get("total_duration"),
        "load_duration_ns": body.get("load_duration"),
        "prompt_eval_duration_ns": body.get("prompt_eval_duration"),
        "eval_duration_ns": body.get("eval_duration"),
        "model": body.get("model", model_override or cfg.model),
        "role": role,
        "requested_ctx": cfg.auditor_num_ctx if role == "auditor" else cfg.num_ctx,
    }
    return body.get("message", {}).get("content", ""), stats


PROPOSER_SYSTEM = """Você é o Cronologista e Executor de fonética histórica (latim -> francês moderno, notação de Bourciez / Léonard 2019).
Proponha UMA mudança fonética por turno, com o resultado intermediário fonético, não a ortografia moderna. A forma deve estar entre colchetes e conter uma vogal tônica com acento agudo. O verificador aceita apenas transições específicas: syncope de vogal átona entre consoantes, apocope final, chute de m final, sonorisation intervocalique e nasalisation adjacente a nasal. As demais estão não implementadas; se forem necessárias, use ABSTAIN em vez de dar outro nome à regra.
Respeite a sequência e as pistas cronológicas. O verificador representa Latin como -2 e permite no máximo oito séculos por etapa: do estado inicial o século VII é rejeitado. Não invente etapas ou datas para contornar o limite; se não souber uma etapa fundamentada, use ABSTAIN. Após uma rejeição, altere a proposta ou use ABSTAIN; não repita a mesma transição. Use BACKTRACK se houver erro anterior ou SUBMIT após o séc. XVII.
Responda SEMPRE com:
<summary>
  <action>Regra e ação proposta</action>
  <state>Forma atual, século e traço PanPhon relevante</state>
  <result>Nova forma em Bourciez</result>
</summary>
<step>{"action_type": "APPLY", "rule_name": "nome", "century": "IVe s.¹", "new_form": "[forma]", "backtrack_steps": 1}</step>"""

AUDITOR_SYSTEM = """Você é o Auditor Filológico Binário. Avalie APENAS a transição proposta (não a execute nem reescreva).
Compare as formas e identifique exatamente os segmentos removidos e adicionados. Em cada lista, escreva um segmento por string, sem colchetes; se nada foi removido ou adicionado, use lista vazia.
Responda em JSON estrito com booleanos reais (true/false, nunca strings) e uma razão curta:
1. "chronology_ok": a regra proposta respeita a cronologia relativa diante das alternativas do período?
2. "phonetic_context_ok": o contexto PanPhon atual realmente satisfaz a condição da regra?
3. "approved": true somente se ambas forem true.
Formato: {"chronology_ok": true, "phonetic_context_ok": true, "approved": true, "reason": "...", "observed_changes": [{"removed": ["e"], "added": []}]}"""


@dataclass
class LoopResult:
    submitted: bool
    turns_used: int
    final_form: str
    final_century: str
    trace: List[DerivationState]
    total_prompt_tokens: int
    total_completion_tokens: int
    invalid_branches: List[str] = field(default_factory=list)
    events: List[Dict[str, Any]] = field(default_factory=list)
    calls: List[Dict[str, Any]] = field(default_factory=list)
    finish_reason: str = "max_turns"


class PactPanPhonAgent:
    def __init__(self, cfg: Optional[OllamaConfig] = None, max_turns: int = 30, use_auditor: bool = True) -> None:
        self.cfg = cfg or OllamaConfig()
        self.max_turns = max_turns
        self.use_auditor = use_auditor
        self.injector = PanPhonHintInjector()

    def _run_binary_auditor(
        self,
        current: DerivationState,
        panphon_desc: str,
        step: AgentStepCall,
    ) -> Tuple[bool, str, Dict[str, int]]:
        prompt = (
            f"Estado atual: {current.century_label} {current.form}\n"
            f"{panphon_desc}\n"
            f"Transição PROPOSTA (ainda não executada): regra='{step.rule_name}', "
            f"século='{step.declared_century}', saída='{step.new_form}'."
        )
        raw, stats = call_ollama_chat(
            [{"role": "system", "content": AUDITOR_SYSTEM}, {"role": "user", "content": prompt}],
            self.cfg,
            model_override=self.cfg.auditor_model, role="auditor",
        )
        expected_changes = describe_segment_edits(current.form, step.new_form)
        if stats.get("done_reason") == "length":
            return False, "AUDITOR_OUTPUT_TRUNCATED: resposta excedeu o limite; transição não aprovada.", stats
        approved, reason = self.parse_auditor_verdict(raw, expected_changes)
        return approved, reason, stats

    @staticmethod
    def parse_auditor_verdict(raw: str, expected_changes: List[Dict[str, List[str]]]) -> Tuple[bool, str]:
        m = re.search(r"\{.*\}", raw, flags=re.DOTALL)
        if not m:
            return False, "AUDITOR_FORMAT_ERROR: resposta sem JSON válido (fail-closed)."
        try:
            verdict = json.loads(m.group(0))
        except json.JSONDecodeError as exc:
            return False, f"AUDITOR_FORMAT_ERROR: JSON inválido ({exc}) (fail-closed)."

        if not isinstance(verdict, dict):
            return False, "AUDITOR_FORMAT_ERROR: veredito deve ser um objeto JSON."

        chron = parse_strict_bool(verdict.get("chronology_ok"))
        phon = parse_strict_bool(verdict.get("phonetic_context_ok"))
        appr = parse_strict_bool(verdict.get("approved"))
        if chron is None or phon is None or appr is None:
            return False, "AUDITOR_FORMAT_ERROR: campos booleanos ausentes ou inválidos (fail-closed)."

        changes = verdict.get("observed_changes")
        if not isinstance(changes, list) or any(
            not isinstance(item, dict) or set(item) != {"removed", "added"} or
            not all(isinstance(item[k], list) and all(isinstance(v, str) for v in item[k])
                    for k in ("removed", "added")) for item in changes
        ):
            return False, "AUDITOR_FORMAT_ERROR: observed_changes ausente ou inválido."
        normalized = [{k: [normalize_nfc(v) for v in item[k]] for k in ("removed", "added")} for item in changes]
        if normalized != expected_changes:
            return False, f"AUDITOR_CHANGE_MISMATCH: alterações declaradas {normalized}; esperado {expected_changes}."

        approved = bool(chron and phon and appr)
        reason = str(verdict.get("reason", "")).strip() or ("Aprovado." if approved else "Rejeitado pelo auditor.")
        return approved, "Justificativa do auditor não verificada semanticamente: " + reason

    def run(self, initial_form: str, target_hint: Optional[str] = None) -> LoopResult:
        verifier = MinimalPhoneticVerifier(initial_form=initial_form, initial_century="Latin")
        pact_history: List[Tuple[str, str]] = []
        p_tok = c_tok = 0
        events: List[Dict[str, Any]] = []
        calls: List[Dict[str, Any]] = []
        last_rejection: Optional[Tuple[str, ...]] = None
        repeated_rejections = 0

        def repeated(key: Tuple[str, ...]) -> bool:
            nonlocal last_rejection, repeated_rejections
            repeated_rejections = repeated_rejections + 1 if key == last_rejection else 1
            last_rejection = key
            return repeated_rejections >= 3

        hint = f" (alvo moderno: {target_hint})" if target_hint else ""
        base_prompt = (
            f"Derive {verifier.current.form}{hint} até o francês moderno.\n"
            f"Estado: Latin {verifier.current.form}\n"
            f"{self.injector.describe_word_features(verifier.current.form)}\n"
            f"{self.injector.get_defeasible_hints(-2.0)}"
        )

        for turn in range(1, self.max_turns + 1):
            msgs = [{"role": "system", "content": PROPOSER_SYSTEM}, {"role": "user", "content": base_prompt}]
            # Limita o histórico reenviado; o registro completo permanece em events.
            for a_msg, u_msg in pact_history[-6:]:
                msgs.append({"role": "assistant", "content": a_msg})
                msgs.append({"role": "user", "content": u_msg})
            accepted_trace = "; ".join(f"{s.century_label} {s.form} ({s.rule_applied})" for s in verifier.history)
            msgs.append({"role": "user", "content": f"Estado confirmado agora: {verifier.current.century_label} {verifier.current.form}. "
                         f"Etapas aceitas: {accepted_trace}. Não repita uma proposta rejeitada."})

            try:
                raw_out, stats = call_ollama_chat(msgs, self.cfg)
            except Exception as exc:
                events.append({"turn": turn, "event": "provider_error", "detail": str(exc)})
                return LoopResult(False, turn, verifier.current.form, verifier.current.century_label,
                                  verifier.history, p_tok, c_tok, verifier.invalid_branches, events, calls, "provider_error")
            calls.append({"turn": turn, **stats})
            p_tok += stats["prompt_tokens"]
            c_tok += stats["completion_tokens"]

            if stats.get("done_reason") == "length":
                pact_turn, step, parse_err = None, None, "OUTPUT_TRUNCATED: resposta atingiu o limite de tokens; nenhum passo foi executado."
            else:
                pact_turn, step, parse_err = parse_pact_and_step(raw_out)
            if parse_err or pact_turn is None or step is None:
                events.append({"turn": turn, "event": "format_error", "detail": parse_err,
                               "response": raw_out, "done_reason": stats.get("done_reason")})
                err_sum = (
                    pact_turn.raw_summary
                    if pact_turn
                    else "<summary><action>RETRY</action><state>Erro</state><result>Corrigir formato</result></summary>"
                )
                pact_history.append((err_sum, f"VERIFIER_REJECTED: {parse_err}"))
                if repeated(("format_error", str(parse_err), raw_out)):
                    events.append({"turn": turn, "event": "repetition_stop", "detail": "Mesmo erro de formato repetido três vezes."})
                    return LoopResult(False, turn, verifier.current.form, verifier.current.century_label,
                                      verifier.history, p_tok, c_tok, verifier.invalid_branches, events, calls, "repeated_rejection")
                continue

            compact_a = f"{pact_turn.raw_summary}\n<step>{step.raw_json}</step>"
            panphon_desc = self.injector.describe_word_features(verifier.current.form)

            if step.action_type.strip().upper() == "ABSTAIN":
                events.append({"turn": turn, "event": "abstained", "step": step.raw_json})
                return LoopResult(False, turn, verifier.current.form, verifier.current.century_label,
                                  verifier.history, p_tok, c_tok, verifier.invalid_branches, events, calls, "abstained")

            # Avalia em cópia: uma rejeição do auditor nunca pode alterar o estado confirmado.
            tentative = copy.deepcopy(verifier)
            ok, feedback = tentative.verify_step(
                step.action_type, step.rule_name, step.declared_century, step.new_form, step.backtrack_steps
            )
            if not ok:
                events.append({"turn": turn, "event": "verifier_rejected", "step": step.raw_json,
                               "detail": feedback, "state": verifier.current.form})
                pact_history.append((compact_a, f"VERIFIER_REJECTED: {feedback}\nEstado mantido: {verifier.current.century_label} {verifier.current.form}. Não repita a proposta."))
                code = feedback.split(":", 1)[0]
                key = ("verifier", step.action_type.strip().upper(), normalize_nfc(step.new_form), code)
                if code not in {"NO_OP_ERROR", "INVALID_SYMBOL"}:
                    key += (step.rule_name.strip().lower(),)
                if repeated(key):
                    events.append({"turn": turn, "event": "repetition_stop", "detail": "Mesmo resultado com o mesmo tipo de rejeição em três tentativas consecutivas."})
                    return LoopResult(False, turn, verifier.current.form, verifier.current.century_label,
                                      verifier.history, p_tok, c_tok, verifier.invalid_branches, events, calls, "repeated_rejection")
                continue

            if self.use_auditor and step.action_type.strip().upper() == "APPLY":
                try:
                    approved, reason, a_stats = self._run_binary_auditor(verifier.current, panphon_desc, step)
                except Exception as exc:
                    events.append({"turn": turn, "event": "auditor_error", "detail": str(exc)})
                    return LoopResult(False, turn, verifier.current.form, verifier.current.century_label,
                                      verifier.history, p_tok, c_tok, verifier.invalid_branches, events, calls, "auditor_error")
                calls.append({"turn": turn, **a_stats})
                events.append({"turn": turn, "event": "auditor_verdict", "approved": approved, "detail": reason})
                p_tok += a_stats["prompt_tokens"]
                c_tok += a_stats["completion_tokens"]
                if not approved:
                    events.append({"turn": turn, "event": "auditor_rejected", "step": step.raw_json, "detail": reason})
                    pact_history.append(
                        (compact_a, f"AUDITOR_REJECTED: {reason}\nEstado mantido: {verifier.current.century_label} {verifier.current.form}")
                    )
                    key = ("auditor", step.action_type.strip().upper(), step.rule_name.strip().lower(), normalize_nfc(step.new_form))
                    if repeated(key):
                        events.append({"turn": turn, "event": "repetition_stop", "detail": "Mesma transição rejeitada pelo auditor três vezes."})
                        return LoopResult(False, turn, verifier.current.form, verifier.current.century_label,
                                          verifier.history, p_tok, c_tok, verifier.invalid_branches, events, calls, "repeated_rejection")
                    continue

            verifier = tentative
            last_rejection = None
            repeated_rejections = 0
            events.append({"turn": turn, "event": "accepted",
                           "step": step.raw_json, "detail": feedback, "state": verifier.current.form})

            next_panphon = self.injector.describe_word_features(verifier.current.form)
            next_hints = self.injector.get_defeasible_hints(verifier.current.century_val)
            u_feedback = (
                f"{'VERIFIER_OK' if ok else 'VERIFIER_REJECTED'}: {feedback}\n"
                f"Estado: {verifier.current.century_label} {verifier.current.form}\n"
                f"{next_panphon}\n{next_hints}"
            )
            pact_history.append((compact_a, u_feedback))

            if ok and step.action_type.strip().upper() == "SUBMIT":
                return LoopResult(
                    True, turn, verifier.current.form, verifier.current.century_label,
                    verifier.history, p_tok, c_tok, verifier.invalid_branches, events, calls, "submitted"
                )

        return LoopResult(
            False, self.max_turns, verifier.current.form, verifier.current.century_label,
            verifier.history, p_tok, c_tok, verifier.invalid_branches, events, calls, "max_turns"
        )
