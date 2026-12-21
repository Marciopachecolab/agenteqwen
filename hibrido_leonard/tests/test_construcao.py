"""Tests of fichas/construcao.json: the 24 worked examples, as the skill writes them."""

import json
import unicodedata
from pathlib import Path

import pytest

from fichas.gerar_construcao import construir, texto_capitulo
from motor.notacao import skill_para_projeto, variantes

RAIZ = Path(__file__).resolve().parents[1]
DADOS = json.loads((RAIZ / "fichas" / "construcao.json").read_text(encoding="utf-8"))
PALAVRAS = DADOS["palavras"]
nfc = lambda s: unicodedata.normalize("NFC", s)  # noqa: E731

# Etyma kept out of building (DECISOES.md D-8): test, and dev as listed in resultados.txt l. 12.
RESERVADOS = {"MANSIONEM", "INGENIUM", "CANES", "REGEM", "CANTARE", "BONITATEM", "PUGNOS",
              "PECCATOS", "CINEREM", "MELIOREM", "CALIDUM"}
PROIBIDOS = set("jŋˈˌːəʃʒɲʎʀð")       # evaluation.py FORBIDDEN_IPA_CHARS, plus skill-only signs

FINAIS = {  # agreed in Phase 2 (ESTADO.md), skill notation
    "SACRAMENTUM": "[sęʀmã́]", "VIDERE": "[vwáʀ]", "PROBAM": "[pʀœ̨́v]", "VOLERE": "[vulwáʀ]",
    "NOCTEM": "[nẅí]", "PLACERE": "[plẹzíʀ]", "POSTIUS": "[pẅí(z)]", "LOCUM": "[lyœ̣́]",
    "INFANTEM": "[ãfã́]", "AMANT": "[ę́m(ə)]", "PUNCTUM": "[pwę̃́]", "CASTELLOS": "[šatọ́(z)]",
    "OCULOS": "[yœ̣́(z)]", "MANDUCARE": "[mãžẹ́]", "NEPOTEM": "[n(ə)vœ̣́]", "POTET": "[pœ̣́]",
    "AUCELLOS": "[wazọ́z]", "VIGILARE": "[vẹyẹ́]", "SAPIATIS": "[sašẹ́(z)]", "COXAS": "[kẅís]",
    "NUMERUM": "[nǫ̃́bʀ(ə)]", "CIVITATEM": "[sitẹ́]", "CONSILIUM": "[kǫ̃sę́y]",
}


def todas_as_formas():
    for p in PALAVRAS:
        for f in p["formas"]:
            yield p, f


def test_arquivo_gerado_pelo_codigo():
    assert construir() == DADOS


def test_24_palavras_23_com_forma_final():
    assert len(PALAVRAS) == 24
    sem = [p["id"] for p in PALAVRAS if p["forma_final"] is None]
    assert sem == ["AMATUM"]


def test_nenhum_etimo_reservado():
    assert not {p["id"] for p in PALAVRAS} & RESERVADOS


@pytest.mark.parametrize("pid", [p["id"] for p in PALAVRAS])
def test_formas_literais_existem_no_capitulo(pid):
    p = next(x for x in PALAVRAS if x["id"] == pid)
    texto = nfc(texto_capitulo(p["capitulo"]))
    for f in p["formas"] + p["excluidas"]:
        assert f["literal"] in texto, f["literal"]


def test_capitulo_13_cortado_antes_de_ingenium():
    assert "INGENIUM" not in texto_capitulo("ch13-exercices-de-synthese.md").split("### 2.")[1]


def test_conversao_pela_funcao_geral():
    for p, f in todas_as_formas():
        assert f["convertida"] == skill_para_projeto(f["literal"], latim=f["latim"])


def test_alvo_so_difere_com_motivo_registrado():
    for p, f in todas_as_formas():
        if f["alvo"] != f["convertida"]:
            assert "nota" in f and "D-7" in f["nota"], (p["id"], f["literal"])


def test_variantes_vem_do_alvo():
    for p, f in todas_as_formas():
        assert f["variantes"] == variantes(f["alvo"])


def test_alvos_sem_simbolo_proibido():
    for p, f in todas_as_formas():
        assert not set(unicodedata.normalize("NFD", f["alvo"])) & PROIBIDOS, (p["id"], f["alvo"])


def test_formas_finais_combinadas():
    for p in PALAVRAS:
        if p["id"] in FINAIS:
            assert p["forma_final"] == skill_para_projeto(FINAIS[p["id"]]), p["id"]


def test_dois_acentos_so_em_infantem_e_civitatem():
    com = {p["id"] for p, f in todas_as_formas() if "dois_acentos" in f["marcas"]}
    assert com == {"INFANTEM", "CIVITATEM"}


def test_quantidades_tem_origem():
    for p in PALAVRAS:
        for q in p["quantidades"]:
            assert q["origem"] == "desconhecida" or q["origem"].startswith("skill, p")
            assert (q["quantidade"] == "não marcada") == (q["origem"] == "desconhecida")
