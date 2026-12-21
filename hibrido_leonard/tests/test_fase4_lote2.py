"""Phase 4, lot 2 (Ier s.; ae_ouv of the IIe s. comes here because it shared r_ae_oe, rule 4): one positive and
one negative example per rule, from the skill, never from dev, test or the validation set (DECISOES.md D-15)."""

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


def _notas(forma, nome):
    R.CONTEXTO.update(prefixo=None, notas=[])
    try:
        _apos(forma, nome)
        return list(R.CONTEXTO["notas"])
    finally:
        R.CONTEXTO.update(prefixo=None, notas=[])


# ---- amuis_h: h > Ø, Ier s. ap. J.-C. (ch01 l. 41) ----

def test_h_cai():
    assert _apos("[hṓra]", "amuis_h") == _vis("[ṓra]")                  # HÓRA > heure (ch02 l. 90)


def test_sem_h_nada_muda():
    assert _apos("[ṓra]", "amuis_h") == _vis("[ṓra]")


# ---- b_w_spirant: intervocalic b, w > β, also in br, wr; never initial (ch08 l. 14, l. 18) ----

def test_b_e_br_intervocalicos_viram_beta():
    assert _apos("[abḗre]", "b_w_spirant") == _vis("[aβḗre]")           # HABÉRE > avoir (ch08 l. 16)
    assert _apos("[lábra]", "b_w_spirant") == _vis("[láβra]")           # LÁBRA > lèvre (ch08 l. 18)


def test_b_inicial_fica():
    assert _apos("[bĭ́bat]", "b_w_spirant") == _vis("[bĭ́βat]")          # BÍBAT > boive: só o 2º b (ch08 l. 16)


# ---- w_init_beta: Latin initial w > β, Ier s. (ch12 l. 16) ----

def test_w_inicial_vira_beta():
    assert _apos("[walṓre]", "w_init_beta") == _vis("[βalṓre]")         # VALÓRE > valeur (ch12 l. 16)


def test_w_nao_inicial_nao_e_desta_regra():
    assert _apos("[lawā́re]", "w_init_beta") == _vis("[lawā́re]")        # LAVÁRE: w intervocálico (ch08 l. 16)


# ---- dy_gy: d + y in every position and intervocalic g + y > yy, Ier s. (ch11 l. 14–15, l. 64–65) ----

def test_gy_intervocalico_vira_yy():
    assert _apos("[ekságyu]", "dy_gy") == _vis("[eksáyyu]")             # EXÁGĬU > essai (ch11 l. 15)


def test_dy_forte_vira_yy():
    assert _apos("[órdyu]", "dy_gy") == _vis("[óryyu]")                 # HÓRDEU > orge (ch11 l. 14)


def test_gy_forte_fica_e_registra_incerta():
    # g + y after a consonant: no example and no rule in the source (V3: 'gy fort non documenté')
    assert _apos("[árgyu]", "dy_gy") == _vis("[árgyu]")
    assert any("INCERTA dy_gy" in n for n in _notas("[árgyu]", "dy_gy"))


def test_d_antes_de_vogal_fica():
    assert _apos("[wĭdḗre]", "dy_gy") == _vis("[wĭdḗre]")               # VIDERE (24): d + vogal


# ---- ae_oe (oe > ẹ, Ier s.) and ae_ouv (ae > ę, IIe s.) (ch01 l. 82–84; reference-guide l. 116, l. 146) ----

def test_oe_vira_e_fechado():
    assert _apos("[póe̯na]", "ae_oe") == _vis("[pẹ́na]")                 # PÓENA > peine (ch01 l. 82)


def test_ae_nao_muda_no_primeiro_seculo():
    assert _apos("[gráe̯kos]", "ae_oe") == _vis("[gráe̯kos]")            # ae > ę só no IIe s. (ch01 l. 84)


def test_ae_vira_e_aberto_no_segundo_seculo():
    assert _apos("[gráe̯kos]", "ae_ouv") == _vis("[grę́kos]")             # GRÁECOS > grieus: ę́ ditonga (ch05 l. 25)


def test_oe_nao_e_desta_regra():
    assert _apos("[póe̯na]", "ae_ouv") == _vis("[póe̯na]")


# ---- mny_mmy: mny > mmy before the IIe s. (ch11 l. 20, l. 53, l. 68) ----

def test_mny_vira_mmy():
    assert _apos("[sŏ́mnyu]", "mny_mmy") == _vis("[sŏ́mmyu]")            # SÓMNĬU > songe (ch11 l. 53)


def test_mn_sem_y_fica():
    assert _apos("[sŏ́mnu]", "mny_mmy") == _vis("[sŏ́mnu]")              # SÓMNU > somme (ch02 l. 28)
