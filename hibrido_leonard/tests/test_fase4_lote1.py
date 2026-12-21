"""Phase 4, lot 1 (époque archaïque – fin du Ier s. av. J.-C.): one positive and one negative example per rule,
taken from the skill, never from dev, test or the validation set (DECISOES.md D-15)."""

import json
import unicodedata
from pathlib import Path

from motor import regras as R

RAIZ = Path(__file__).resolve().parents[1]
nfc = lambda s: unicodedata.normalize("NFC", s)  # noqa: E731


def _apos(forma, *nomes):
    w = R.parse(forma)
    for n in nomes:
        work = [s.copy() for s in w]
        res = getattr(R, "r_" + n)(work)
        w = work if res is None else (res[-1] if res and isinstance(res[0], list) else res)
    return R.show(w)


def _vis(forma):
    return R.show(R.parse(forma))


# ---- amuis_m_final: -m final falls in polysyllables, Ier s. av. J.-C.; monosyllables keep it (ch01 l. 41) ----

def test_m_final_cai_em_polissilabo():
    assert _apos("[fĕ́rŭm]", "amuis_m_final") == _vis("[fĕ́rŭ]")        # FĔ́RUM > fier (ch01 l. 115)


def test_m_final_fica_em_monossilabo():
    assert _apos("[rĕ́m]", "amuis_m_final") == _vis("[rĕ́m]")            # RĔM > rien (ch01 l. 41)


# ---- amuis_n_s: the prefix marks (decision 2 of the Phase 4 message; D-15) ----

def _ids(arquivo, chave):
    return [p["id"] for p in json.loads((RAIZ / "fichas" / arquivo).read_text(encoding="utf-8"))[chave]]


def test_toda_palavra_ins_cons_coms_tem_marca_com_fonte():
    prefixos = json.loads((RAIZ / "fichas" / "prefixos.json").read_text(encoding="utf-8"))["prefixos"]
    alvo = [i for i in _ids("construcao.json", "palavras") + _ids("validacao.json", "fichas")
            if i.startswith(("INS", "CONS", "COMS"))]
    assert alvo, "nenhuma palavra ins-/cons-/coms-"
    for i in alvo:
        assert i in prefixos, i
        assert prefixos[i]["fonte"].strip(), i
        assert prefixos[i]["prefixo"] in ("in-", "con-", "com-", None), i


def test_marca_de_insignias_e_in():
    prefixos = json.loads((RAIZ / "fichas" / "prefixos.json").read_text(encoding="utf-8"))["prefixos"]
    assert prefixos["INSIGNIAS"]["prefixo"] == "in-"
    assert "Gaffiot" in prefixos["INSIGNIAS"]["fonte"]


# ---- syncope_pen: penultimate atonic vowel of proparoxytones (ch02 l. 18, l. 85–87) ----

def test_sincope_latina_entre_m_e_n():
    assert _apos("[dŏ́mĭnu]", "syncope_pen_early") == _vis("[dŏ́mnu]")    # DÓMĬNU > dan (ch02 l. 85)


def test_sincope_precoce_entre_n_e_consoante():
    assert _apos("[gĕ́nĭtu]", "syncope_pen_early") == _vis("[gĕ́ntu]")    # GÉNĬTU > gent (ch02 l. 86)


def test_sincope_tardia_nao_entra_cedo():
    # TÉPĬDU > tiède: the penultimate stays until the 5th c. (ch02 l. 20, l. 87)
    assert _apos("[tĕ́pĭdu]", "syncope_pen_early") == _vis("[tĕ́pĭdu]")
    assert _apos("[tĕ́pĭdu]", "syncope_pen_late") == _vis("[tĕ́pdu]")


# ---- hiatus_y_w: atonic ĭ, ĕ in hiatus > y; ŭ > w (ch01 l. 40) ----

def test_u_atono_em_hiato_vira_w():
    assert _apos("[ákŭa]", "hiatus_y_w") == _vis("[ákwa]")              # ÁQŬA > [ákwa] (ch01 l. 40)


def test_e_atono_em_hiato_vira_y():
    assert _apos("[árĕa]", "hiatus_y_w") == _vis("[árya]")              # ÁRĔA > aire (ch10 l. 49)


def test_tonica_de_paroxitono_em_hiato_nao_muda():
    assert _apos("[wĭ́a]", "hiatus_y_w", "hiatus_accent") == _vis("[wĭ́a]")   # VĬ́A > voie (ch01 l. 40)


# ---- hiatus_accent: stressed ĭ/ĕ in hiatus of a proparoxytone: the accent moves to the next vowel (ch01 l. 40) ----

def test_acento_desliza_no_proparoxitono():
    assert _apos("[mulĭ́ĕre]", "hiatus_y_w", "hiatus_accent") == _vis("[mulyére]")   # MULĬ́ĔRE (ch01 l. 40)


# ---- contamination record (rule 9; D-15): validation words only, not already marked, with where they were read ----

def test_contaminadas_fase4_sao_da_validacao_e_novas():
    cont = json.loads((RAIZ / "fichas" / "contaminadas_fase4.json").read_text(encoding="utf-8"))["palavras"]
    fichas = {f["id"]: f for f in json.loads((RAIZ / "fichas" / "validacao.json").read_text(encoding="utf-8"))["fichas"]}
    for i, v in cont.items():
        assert i in fichas, i
        assert "contaminada" not in (fichas[i].get("marcas") or []), i
        assert v["lido"] and v["quando"], i
