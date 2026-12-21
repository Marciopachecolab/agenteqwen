"""Phase 4, lot 3 (IIe s.: prothese, kt_ps, boulev_voc_e_o, the y palatalizations, yod_transition): one positive and
one negative example per rule, from the skill, never from dev, test or the validation set (DECISOES.md D-15).
Where the skill has no example outside the validation set (k + y, simple s + y, nny), the form is constructed and
marked so; the rule itself is the chapter line cited."""

import pytest

from motor import regras as R


def _passos(forma, nome):
    w = R.parse(forma)
    res = getattr(R, "r_" + nome)([s.copy() for s in w])
    if res is None:
        return [R.show(w)]
    forms = res if res and isinstance(res[0], list) else [res]
    return [R.show(f) for f in forms]


def _apos(forma, *nomes):
    w = R.parse(forma)
    for n in nomes:
        work = [s.copy() for s in w]
        res = getattr(R, "r_" + n)(work)
        w = work if res is None else (res[-1] if res and isinstance(res[0], list) else res)
    return R.show(w)


def _vis(forma):
    return R.show(R.parse(forma))


# ---- prothese: ĭ before initial s + stop, IIe s. (ch01 l. 42, l. 120–121) ----

def test_protese_diante_de_s_oclusiva():
    assert _apos("[skŏ́la]", "prothese") == _vis("[ĭskŏ́la]")            # SCHÓLA > école (ch01 l. 121)
    assert _apos("[spátha]", "prothese") == _vis("[ĭspátha]")           # SPÁTHA > épée (reference-guide l. 117)


def test_sem_protese_diante_de_s_vogal():
    assert _apos("[salū́te]", "prothese") == _vis("[salū́te]")


# ---- kt_ps: kty > tty, IIe s. (ch10 l. 45, l. 72, l. 89); ps > ss has no Léonard source: removed (INCERTA) ----

def test_kty_vira_tty():
    assert _apos("[lĕktyṓne]", "kt_ps") == _vis("[lĕttyṓne]")           # LECTIÓNE > leçon (ch10 l. 45, l. 72)


def test_kt_sem_y_fica():
    assert _apos("[nŏ́kte]", "kt_ps") == _vis("[nŏ́kte]")                # NOCTEM (24): kt > yt é outra regra (ch11)


def test_ps_nao_muda_mais():
    assert _apos("[ĭ́pse]", "kt_ps") == _vis("[ĭ́pse]")


# ---- boulev_voc_e_o: ĕ > ę, ŏ > ǫ, ē > ẹ, ō > ọ, IIe s. (ch01 l. 31, l. 76–80); final atonic e, o unmarked (D-4) ----

def test_changement_vocalico_da_tonica():
    assert _apos("[fĕ́rŭ]", "boulev_voc_e_o") == _vis("[fę́rŭ]")         # FĔ́RU > fier (ch01 l. 116)
    assert _apos("[flṓre]", "boulev_voc_e_o") == _vis("[flọ́re]")        # FLṒRE > fleur (ch01 l. 80); -e final sem marca


def test_e_o_finais_atonas_ficam_sem_marca():
    # D-4: ĕ and ō finals carry no timbre mark (VOLERE [vọlẹ́re], CASTELLOS [kastę́llos], OCULOS [ǫ́klos])
    assert _apos("[nŏ́kte]", "boulev_voc_e_o") == _vis("[nǫ́kte]")
    assert _apos("[kastĕ́llŏs]", "boulev_voc_e_o") == _vis("[kastę́llos]")


def test_i_breve_nao_e_desta_regra():
    assert _apos("[fĭ́de]", "boulev_voc_e_o") == _vis("[fĭ́de]")          # ĭ > ẹ é do IIIe s. (ch01 l. 76)


# ---- palat_ky: k + y > k̮ > t̮ > t͜s, every position; between vowels the k doubles: kk̮ > tt̮ > tt͜s (ch10 l. 18, l. 79) ----

def test_k_y_forte_cadeia():
    # constructed (the skill's only k + y words are DULCIAM and GLACIAM, validation)
    assert _passos("[láṅkya]", "palat_ky") == [_vis("[láṅk̮a]"), _vis("[láṅt̮a]"), _vis("[láṅt͜sa]")]


def test_k_y_intervocalico_gemina_sem_yod_de_transicao():
    # constructed; 'k + y intervocálico gemina kky, sem yod de transição' (ch10 l. 18, l. 69)
    assert _passos("[fákya]", "palat_ky") == [_vis("[fákk̮a]"), _vis("[fátt̮a]"), _vis("[fátt͜sa]")]
    assert _apos("[fákya]", "palat_ky", "yod_transition") == _vis("[fátt͜sa]")


def test_k_antes_de_vogal_nao_e_desta_regra():
    assert _apos("[plakḗre]", "palat_ky") == _vis("[plakḗre]")          # PLACERE (24): k + e é do IIIe s.


# ---- palat_ty: t + y > t̮ > t͜s; between vowels with a transition yod: t̮ > yt̮ > yt͜s (ch10 l. 45–46, l. 89–90) ----

def test_t_y_forte_sem_yod():
    assert _passos("[fŏ́rtya]", "palat_ty") == [_vis("[fŏ́rt̮a]"), _vis("[fŏ́rt͜sa]")]     # FÓRTĬA > force (ch10 l. 45)
    assert _apos("[altyā́re]", "palat_ty", "yod_transition") == _vis("[alt͜sā́re]")      # ALTIÁRE > hausser (ch11 l. 55)


def test_t_y_intervocalico_com_yod():
    assert _passos("[pŏtyṓne]", "palat_ty") == [_vis("[pŏt̮ṓne]"), _vis("[pŏyt̮ṓne]"), _vis("[pŏyt͜sṓne]")]  # POTIÓNE (ch10 l. 46)


def test_tty_de_kty_segue_a_via_forte():
    assert _apos("[lĕttyṓne]", "palat_ty", "yod_transition") == _vis("[lĕtt͜sṓne]")    # LECTIÓNE (ch10 l. 72)


def test_t_antes_de_vogal_fica():
    assert _apos("[pŏ́tĕt]", "palat_ty") == _vis("[pŏ́tĕt]")              # POTET (24)


# ---- palat_ly: l + y > l̮, no transition yod (ch10 l. 39, l. 69) ----

def test_l_y_vira_l_molhado_sem_yod():
    assert _apos("[fílya]", "palat_ly", "yod_transition") == _vis("[fíl̮a]")          # FÍLĬA > fille (ch10 l. 39)


def test_l_antes_de_vogal_fica():
    assert _apos("[fílu]", "palat_ly") == _vis("[fílu]")


# ---- palat_ny: n + y > n̮; nn + y > n̮n̮; no transition yod (ch10 l. 29–30) ----

def test_n_y_vira_n_molhado_sem_yod():
    assert _apos("[wínya]", "palat_ny", "yod_transition") == _vis("[wín̮a]")          # VÍNEA > vigne
    assert _apos("[sẹnyṓre]", "palat_ny", "yod_transition") == _vis("[sẹn̮ṓre]")      # SENIÓRE


def test_nn_y_vira_n_molhado_geminado():
    # constructed (the skill's only nny word is SUNNIU, validation): 'nny > n̮n̮' (ch10 l. 30)
    assert _apos("[kánnya]", "palat_ny", "yod_transition") == _vis("[kán̮n̮a]")


def test_n_antes_de_vogal_fica():
    assert _apos("[lúna]", "palat_ny") == _vis("[lúna]")


# ---- palat_sy: s + y > s̮ (between vowels the transition yod comes from yod_transition) (ch10 l. 47–48) ----

def test_s_y_intervocalico():
    # constructed (the skill's simple s + y words are validation or test words): 's > ș > yș' (ch10 l. 47)
    assert _apos("[kamísya]", "palat_sy", "yod_transition") == _vis("[kamíys̮a]")


def test_ss_y_primeiro_passo():
    assert _apos("[messyṓne]", "palat_sy") == _vis("[mess̮ṓne]")        # MESSIÓNE > moisson: 'ss > sș' (ch10 l. 48)


def test_s_antes_de_vogal_fica():
    assert _apos("[kásu]", "palat_sy") == _vis("[kásu]")


# ---- palat_ry: r + y > r̮, transition yod (ch10 l. 49, l. 93) ----

def test_r_y_com_yod():
    assert _apos("[árya]", "palat_ry", "yod_transition") == _vis("[áyr̮a]")           # ÁRĔA > aire (ch10 l. 49)


def test_r_antes_de_vogal_fica():
    assert _apos("[ára]", "palat_ry") == _vis("[ára]")


def test_palat_ry_no_segundo_seculo():
    assert R.TABLE["palat_ry"]["date_start"] == "100"


# ---- yod_transition: before a palatalized intervocalic consonant, never before l̮, n̮ (simple or double) (ch10 l. 118) ----

@pytest.mark.parametrize("forma", ["[fíl̮a]", "[wín̮a]", "[kán̮n̮a]"])
def test_sem_yod_diante_de_l_n_molhados(forma):
    assert _apos(forma, "yod_transition") == _vis(forma)
