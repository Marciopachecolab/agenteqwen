"""motor/escritor.py: the engine's segments written with the 2nd element of a diphthong marked (D-5)."""

import unicodedata

from motor.escritor import escrever

nfc = lambda s: unicodedata.normalize("NFC", s)  # noqa: E731


def test_segundo_elemento_do_ditongo_recebe_glide():
    assert escrever("[kastíęllǫs]") == nfc("[kastíę̯llǫs]")


def test_glide_ja_marcado_nao_duplica():
    assert escrever("[sẹ́i̯]") == nfc("[sẹ́i̯]")


def test_e_central_nao_vira_glide():
    assert escrever("[pátre̥]") == nfc("[pátre̥]")
    assert escrever("[víe̥]") == nfc("[víe̥]")


def test_forma_sem_ditongo_nao_muda():
    assert escrever("[šatọ́]") == nfc("[šatọ́]")


def test_mesma_regra_dos_alvos():
    from motor.notacao import skill_para_projeto
    for f in ["[púǫδet]", "[tšastę́a̯u̯s]", "[țsiftáęδə]"]:
        assert escrever(skill_para_projeto(f, latim=True)) == skill_para_projeto(f)


def test_derivar_escreve_e_guarda_a_forma_bruta():
    from motor.derivacao import derivar
    d = derivar("CASTELLOS")
    assert all(p["forma"] == escrever(p["forma_bruta"]) for p in d["passos"])
    assert d["final"] == escrever(d["final_bruta"])
