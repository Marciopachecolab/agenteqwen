"""Tests of motor/notacao.py: general conversions, never per word.

Each case names the source of the sign: the skill's notation note (ch01, l. 4) or the
conversion table of the task prompt.
"""

import unicodedata

import pytest

from motor.notacao import api_para_projeto, ligacao_opcional, sem_ligacao, skill_para_projeto, variantes


def nfc(s):
    return unicodedata.normalize("NFC", s)


@pytest.mark.parametrize("skill, projeto", [
    ("[l̦]", "[l̮]"), ("[ḷ]", "[l̮]"),           # l mouillé, both skill spellings
    ("[n̦]", "[n̮]"), ("[ṇ]", "[n̮]"),
    ("[k̦]", "[k̮]"), ("[g̦]", "[g̮]"), ("[d̦]", "[d̮]"),
    ("[ț]", "[t̮]"), ("[ṭ]", "[t̮]"),
    ("[ș]", "[s̮]"), ("[ṣ]", "[s̮]"),
    ("[z̦]", "[z̮]"), ("[ẓ]", "[z̮]"),
    ("[į]", "[i̯]"), ("[ų]", "[u̯]"), ("[ị̯]", "[i̯]"),
    ("[ð]", "[δ]"), ("[ʀ]", "[R]"), ("[ə]", "[e̥]"),
])
def test_signos_isolados(skill, projeto):
    assert skill_para_projeto(skill) == nfc(projeto)


def test_vogais_com_ponto_e_ogonek_ficam():
    # ẹ ọ œ̣ (fermé) and ę ǫ (ouvert) are vowel qualities, not consonant marks
    assert skill_para_projeto("[ẹọœ̣ęǫ]") == nfc("[ẹọœ̣ęǫ]")


def test_i_com_ponto_perde_o_ponto():
    assert skill_para_projeto("[mandžị́ęr]").startswith(nfc("[mand͜ží"))


@pytest.mark.parametrize("skill, projeto", [
    ("[țsiftáte]", "[t̮͜siftáte]"),
    ("[tšastę́llos]", "[t͜šastę́llos]"),
    ("[playdz̦ẹ́re]", "[playd͜z̮ẹ́re]"),
    ("[manddžáre]", "[mandd͜žáre]"),
    ("[sapțšátẹs]", "[sapt̮͜šátẹs]"),
    ("[pǫ́stĭŭs]", "[pǫ́stĭŭs]"),               # s + t is not an affricate
])
def test_ligadura_das_africadas(skill, projeto):
    assert skill_para_projeto(skill) == nfc(projeto)


@pytest.mark.parametrize("skill, projeto", [
    ("[úǫl̦os]", "[úǫ̯l̮os]"),                  # stressed vowel + plain vowel: 2nd is the glide
    ("[púǫδet]", "[púǫ̯δet]"),
    ("[țsiftáęδə]", "[t̮͜siftáę̯δe̥]"),
    ("[vəẹ́i̯r]", "[ve̥ẹ́i̯r]"),                 # unstressed + stressed: hiatus, untouched
    ("[ví-ə]", "[ví-e̥]"),                      # ə is never a glide
])
def test_glide_no_segundo_elemento(skill, projeto):
    assert skill_para_projeto(skill, latim=False) == nfc(projeto)


def test_forma_latina_nao_ganha_glide():
    # in Latin a stressed vowel before another vowel is a hiatus (MÉA)
    assert skill_para_projeto("[méa]", latim=True) == nfc("[méa]")


def test_idempotente():
    for s in ["[t̮͜siftáę̯δe̥]", "[l̮]", "[R]"]:
        assert skill_para_projeto(nfc(s), latim=False) == nfc(s)


def test_variantes_dos_parenteses():
    assert sorted(variantes("[pẅí(z)]")) == sorted([nfc("[pẅí]"), nfc("[pẅíz]")])
    assert len(variantes("[a(b)c(d)]")) == 4
    assert variantes("[sitẹ́]") == [nfc("[sitẹ́]")]


@pytest.mark.parametrize("api, projeto", [
    ("\\ʃa.to\\", "[šatọ́]"),
    ("/pɥi/", "[pẅí]"),
    ("\\ljø\\", "[lyœ̣́]"),
    ("\\pʁœv\\", "[pRœ̨́v]"),
    ("\\ɑ̃.fɑ̃\\", "[ãfã́]"),
    ("\\nɔ̃bʁ\\", "[nǫ̃́bR]"),
    ("\\pwɛ̃\\", "[pwę̃́]"),
    ("\\mɑ̃.ʒe\\", "[mãžẹ́]"),
    ("\\vɛ.je\\", "[vęyẹ́]"),
    ("\\kɔ̃.sɛj\\", "[kǫ̃sę́y]"),
    ("\\ʃɑ.lɔ̃ʒ\\", "[šâlǫ̃́ž]"),
    ("\\ɡaɲ\\", "[gán̮]"),
    ("\\ɛm\\", "[ę́m]"),
    ("\\pə.tit\\", "[pe̥tít]"),
    ("\\ʒœn\\", "[žœ̨́n]"),
    ("\\ʃa.toː\\", "[šatọ́]"),
])
def test_api_para_projeto(api, projeto):
    assert api_para_projeto(api) == nfc(projeto)


def test_api_rejeita_simbolo_desconhecido():
    with pytest.raises(ValueError):
        api_para_projeto("\\ʔa\\")


@pytest.mark.parametrize("forma, esperada", [
    ("[wazọ́z]", "[wazọ́]"),          # AUCELLOS: z de ligação depois de vogal
    ("[pẅíz]", "[pẅí]"),
    ("[kẅís]", "[kẅís]"),            # s não é a consoante de ligação escrita pela skill
    ("[ãfã́]", "[ãfã́]"),
    ("[pRœ̨́v]", "[pRœ̨́v]"),
    ("[bRaz]", "[bRa]"),
    ("[ẹkz]", "[ẹkz]"),              # z depois de consoante fica
])
def test_sem_ligacao(forma, esperada):
    n = lambda s: unicodedata.normalize("NFC", s)  # noqa: E731
    assert sem_ligacao(n(forma)) == n(esperada)


def test_ligacao_opcional_acrescenta_sem_repetir():
    assert ligacao_opcional(["[wazọ́z]"]) == ["[wazọ́z]", "[wazọ́]"]
    assert ligacao_opcional(["[pẅíz]", "[pẅí]"]) == ["[pẅíz]", "[pẅí]"]
    assert ligacao_opcional(["[ãfã́]"]) == ["[ãfã́]"]
