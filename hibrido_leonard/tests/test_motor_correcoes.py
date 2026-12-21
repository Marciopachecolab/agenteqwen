"""The four Loop 6 errors corrected in Phase 3 (DECISOES.md D-14), each tested before its fix."""

import unicodedata

from motor import regras as R

nfc = lambda s: unicodedata.normalize("NFC", s)  # noqa: E731


def _apos(forma, *nomes):
    w = R.parse(forma)
    for n in nomes:
        work = [s.copy() for s in w]
        res = getattr(R, "r_" + n)(work)
        w = work if res is None else res
    return R.show(w)


# ---- 1. r_boulev_quant: the new length must not erase the Latin length (ch01 pp. 9–11) ----

def test_i_breve_tonico_livre_vira_e_fechado():
    assert _apos("[fĭ́dem]", "boulev_quant", "boulev_voc_i") == nfc("[fẹ́dem]")


def test_i_longo_atono_nao_muda():
    # CIVITATEM: ī átono fica i; ĭ átono vira ẹ
    assert _apos("[kīwĭtā́tĕm]", "boulev_quant", "boulev_voc_i") == nfc("[kiwẹtátem]")


def test_u_longo_atono_nao_vira_o():
    assert _apos("[mandūkā́re]", "boulev_quant", "boulev_voc_u") == nfc("[mandukáre]")


def test_duracao_nova_fica_registrada_a_parte():
    w = R.parse("[kīwĭtā́tĕm]")
    R.r_boulev_quant(w)
    vog = [s for s in w if s.vowel]
    assert [s.q for s in vog] == ["long", "short", "long", "short"]
    assert [s.dur for s in vog] == ["short", "short", "long", "short"]


# ---- 2. r_amuis_n_s: n falls before s only; prefixes by a mark, never by letters (ch01 l. 41, l. 59) ----

def _amuis(forma, prefixo=None):
    R.CONTEXTO.update(prefixo=prefixo, notas=[])
    try:
        w = R.parse(forma)
        res = R.r_amuis_n_s([s.copy() for s in w])
        return (R.show(res) if res is not None else R.show(w)), list(R.CONTEXTO["notas"])
    finally:
        R.CONTEXTO.update(prefixo=None, notas=[])


def _vis(forma):
    return R.show(R.parse(forma))


def test_n_antes_de_f_nunca_cai():
    assert _amuis("[ĭnfā́ntĕm]")[0] == _vis("[ĭnfā́ntĕm]")


def test_n_antes_de_s_cai():
    assert _amuis("[mḗnsem]")[0] == _vis("[mḗsem]")      # MÉ(N)SE > mois (ch03 l. 13, p. 31)


def test_prefixo_marcado_conserva_o_n():
    assert _amuis("[kōnsĭ́lĭŭm]", prefixo="con-")[0] == _vis("[kōnsĭ́lĭŭm]")


def test_ins_sem_marca_aplica_a_regra_e_registra_incerto():
    forma, notas = _amuis("[ī́nsŭla]")                   # INSULA > île: só as letras não bastam
    assert forma == _vis("[ī́sŭla]")
    assert any("INCERTO" in n for n in notas)


def test_consilium_conserva_o_n_pela_marca_do_arquivo():
    from motor.derivacao import derivar
    d = derivar("CONSILIUM")
    assert not [p for p in d["passos"] if p["regra"] == "amuis_n_s"]
    assert d["prefixo"] == "con-" and not d["notas"]


# ---- 3. r_kg_preconson: never in a word-initial group (ch11 l. 31-32, l. 73-74; ch10 l. 40) ----

import pytest


@pytest.mark.parametrize("forma", ["[klártátę]", "[krū́du]", "[gránde]", "[glánde]"])
def test_grupo_inicial_nao_muda(forma):
    assert _apos(forma, "kg_preconson") == _vis(forma)


@pytest.mark.parametrize("forma, esperado", [
    ("[fáktŭs]", "[fáytŭs]"),      # k + t implosivo: FÁCTUS > faits (ch11 l. 32)
    ("[kǫ́ksas]", "[kǫ́ysas]"),      # k + s implosivo: CÓXAS > cuisses (ch11 l. 32)
    ("[nígru]", "[níyru]"),        # gr intervocálico: NÍGRU > noir (ch11 l. 31)
    ("[βẹgláre]", "[βẹyláre]"),    # gl intervocálico: VIGILARE (ch10 l. 40, l. 108)
])
def test_grupos_que_a_skill_sustenta_continuam(forma, esperado):
    assert _apos(forma, "kg_preconson") == _vis(esperado)


# ---- 4. r_velar_l: no ł inside ll nor before y; l̮ untouched (ch07 l. 74; ch10 l. 39) ----

@pytest.mark.parametrize("forma", [
    "[kastę́llǫs]",   # ll: the geminate simplifies before velarization (ch07 l. 74)
    "[fílyu]",       # l + y > l̮, not ł (ch10 l. 39)
    "[fíl̮u]",        # l̮ is not l
])
def test_l_que_nao_velariza(forma):
    assert _apos(forma, "velar_l") == _vis(forma)


def test_l_simples_diante_de_s_velariza():
    assert _apos("[tšastę́ls]", "velar_l") == _vis("[tšastę́łs]")   # ch07 l. 74
