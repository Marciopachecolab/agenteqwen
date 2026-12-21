"""Phase 4, lot 4 (IIe s.: palat_ssy; ae_ouv was done in lot 2 with ae_oe, rule 4): one positive and one negative
example, from the skill, never from dev, test or the validation set (DECISOES.md D-15)."""

from motor import regras as R


def _apos(forma, *nomes):
    w = R.parse(forma)
    for n in nomes:
        work = [s.copy() for s in w]
        res = getattr(R, "r_" + n)(work)
        w = work if res is None else (res[-1] if res and isinstance(res[0], list) else res)
    return R.show(w)


def _vis(forma):
    return R.show(R.parse(forma))


# ---- palat_ssy: ss + y > sș > șș > yșș, IIe s.; no voicing (ch10 l. 48, l. 92) ----

def test_ss_y_cadeia_completa():
    # MESSIÓNE > moisson (ch10 l. 48): palat_sy gives sș, palat_ssy șș, yod_transition yșș
    assert _apos("[messyṓne]", "palat_sy", "palat_ssy") == _vis("[mes̮s̮ṓne]")
    assert _apos("[messyṓne]", "palat_sy", "palat_ssy", "yod_transition") == _vis("[meys̮s̮ṓne]")


def test_s_molhado_simples_nao_e_desta_regra():
    assert _apos("[kamís̮a]", "palat_ssy") == _vis("[kamís̮a]")


def test_ordem_no_catalogo():
    ordem = [rid for rid, *_ in R.ORDER]
    assert ordem.index("palat_sy") < ordem.index("palat_ssy") < ordem.index("yod_transition")


def test_derivacao_inteira_ate_o_yod():
    # in a whole derivation the changement vocalique of the IIe s. also acts (ę, ọ́): check the chain's order
    passos = [(s["rule_id"], s["form"]) for s in R.derive("messione", "[messyṓne]")["steps"]]
    regras = [r for r, _ in passos]
    i = regras.index("palat_sy")
    assert regras[i:i + 3] == ["palat_sy", "palat_ssy", "yod_transition"]
    assert passos[i + 2][1].endswith(_vis("[ys̮s̮ọ́ne]")[1:])
