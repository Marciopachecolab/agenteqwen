"""Tests of avaliacao.py on made-up chains (letters, not real words)."""

import pytest

import avaliacao as av


def ficha(*formas, final=True):
    """A word with forms given as (alvo, marks, pending-note?)."""
    fs = []
    for k, f in enumerate(formas):
        alvo, marcas = (f, []) if isinstance(f, str) else f[:2]
        d = {"ordem": k + 1, "latim": k == 0, "alvo": alvo, "variantes": av.variantes(alvo), "marcas": marcas}
        if not isinstance(f, str) and len(f) > 2:
            d["nota"] = f[2]
        fs.append(d)
    ult = fs[-1]["alvo"]
    return {"id": "X", "formas": fs, "forma_final": ult if final else None,
            "variantes_final": av.variantes(ult) if final else []}


def test_igualdade_estrita_aceita_quantidade_omitida():
    assert av.igual("[pā́ta]", ["[páta]"])
    assert not av.igual("[pata]", ["[páta]"])            # stress must match
    assert not av.igual("[pat͜sa]", ["[patsa]"])          # tie must match (0.5 is not a hit)


def test_acerto_so_na_ordem():
    f = ficha("[aa]", "[ab]", "[bb]", "[bc]")
    r = av.avaliar_palavra(["[bc]", "[bb]", "[ab]"], f)     # reversed: only one can be in order
    assert r["acertos"] == 1


def test_etapas_a_mais_e_erros():
    f = ficha("[aa]", "[ab]", "[bb]", "[bc]")
    r = av.avaliar_palavra(["[ab]", "[xx]", "[bb]", "[yy]", "[bc]"], f)
    assert (r["acertos"], r["erros"], r["etapas_a_mais"]) == (3, 0, 2)
    assert r["final_ok"] is True


def test_resumida_nao_conta_como_erro():
    f = ficha("[aa]", "[ab]", ("[cd]", ["resumo"]), "[ce]")
    r = av.avaliar_palavra(["[ab]", "[cb]", "[cc]", "[ce]"], f)
    assert r["resumidas"] == 1 and r["erros"] == 0
    assert r["taxa"] == 1.0 and r["taxa_bruta"] == pytest.approx(2 / 3)


def test_suspeita_pendente_separada():
    f = ficha("[aa]", ("[ab]", ["grafia_suspeita"], "x — alvo pendente de decisão do usuário"), "[bb]")
    r = av.avaliar_palavra(["[bb]"], f)
    assert r["suspeitas"] == 1 and r["erros"] == 0


def test_repetidas_seguidas_contam_uma_vez():
    f = ficha("[aa]", "[ab]", "[ab]", "[bb]")
    r = av.avaliar_palavra(["[ab]", "[bb]"], f)
    assert (r["total"], r["acertos"], r["repetidas_fundidas"]) == (2, 2, 1)


def test_variantes_de_parenteses_contam_como_iguais():
    f = ficha("[aa]", "[ab(c)]")
    assert av.avaliar_palavra(["[ab]"], f)["final_ok"]
    assert av.avaliar_palavra(["[abc]"], f)["final_ok"]


def test_sem_forma_final():
    f = ficha("[aa]", "[ab]", final=False)
    assert av.avaliar_palavra(["[ab]"], f)["final_ok"] is None


@pytest.mark.parametrize("neg, formas, ok", [
    ({"tipo": "nunca_contem", "textos": ["łl"]}, [("[al]", None), ("[ałl]", 600)], False),
    ({"tipo": "nunca_contem", "textos": ["łl"]}, [("[al]", None), ("[ał]", 600)], True),
    ({"tipo": "todas_contem", "texto": "kl"}, [("[kla]", None), ("[kya]", 300)], False),
    ({"tipo": "ate_ano", "ano": 1200, "texto": "nf"}, [("[anf]", None), ("[anf]", 1100), ("[af]", 1600)], True),
    ({"tipo": "ate_ano", "ano": 1200, "texto": "nf"}, [("[anf]", None), ("[af]", 400)], False),
    ({"tipo": "ate_ano", "ano": 1199, "termina": "t"}, [("[pet]", None), ("[pe]", 1250)], True),
    ({"tipo": "no_ano", "ano": 600, "contem": "ǫ́", "nao_contem": "au̯"},
     [("[káu̯sa]", None), ("[kǫ́sa]", 500), ("[kọ́z]", 1100)], True),
    ({"tipo": "no_ano", "ano": 600, "contem": "ǫ́"}, [("[káu̯sa]", None), ("[kǫ́sa]", 700)], False),
    ({"tipo": "final", "contem": "wę̃", "nao_contem": "wã"}, [("[pa]", None), ("[pwę̃́]", 1600)], True),
    ({"tipo": "final", "nao_termina": ["r", "R"]}, [("[ma]", None), ("[mẹ́r]", 1200)], False),
    ({"tipo": "primeira_vogal", "vogais": ["i"]}, [("[kīwa]", None), ("[kẹva]", 300)], False),
])
def test_negativos(neg, formas, ok):
    assert av.checar_negativo(neg, formas)[0] is ok


def test_final_com_ligacao_opcional_nos_dois_lados():
    assert av.igual_final("[wazọ́]", ["[wazọ́z]", "[wazọ́]"])
    assert av.igual_final("[wazọ́z]", ["[wazọ́]"])          # validação: o Wiktionnaire não escreve o z
    assert not av.igual_final("[wazọ́s]", ["[wazọ́]"])
