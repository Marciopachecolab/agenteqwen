"""Tests of fichas/validacao.json: list, sources and conversion. No engine is run here."""

import json
from pathlib import Path

from fichas import gerar_validacao as gv
from motor.notacao import api_para_projeto

RAIZ = Path(__file__).resolve().parents[1]
DADOS = json.loads((RAIZ / "fichas" / "validacao.json").read_text(encoding="utf-8"))
FICHAS = DADOS["fichas"]
CONSTRUCAO = {p["id"] for p in json.loads((RAIZ / "fichas" / "construcao.json").read_text(encoding="utf-8"))["palavras"]}
RESERVADOS = {"MASIONEM", "MANSIONEM", "INGENIUM", "CANES", "REGEM", "CANTARE", "BONITATEM", "PUGNOS",
              "PECCATOS", "CINEREM", "MELIOREM", "CALIDUM"}


def test_arquivo_gerado_pelo_codigo():
    assert gv.construir(baixar_paginas=False) == DADOS


def test_65_fichas_sem_construcao_nem_reservadas():
    ids = [f["id"] for f in FICHAS]
    assert len(ids) == 65 == len(set(ids))
    assert not set(ids) & CONSTRUCAO
    assert not set(ids) & RESERVADOS


def test_toda_ficha_ok_tem_link_e_pagina_guardada():
    for f in FICHAS:
        for w, pg in f["paginas_wiktionnaire"].items():
            assert pg["link"].startswith("https://fr.wiktionary.org/wiki/")
            assert (RAIZ / "fichas" / "fontes_wiktionnaire" / f"{w}.wikitext").exists()
        if f["estado"] == "ok":
            assert f["paginas_wiktionnaire"][f["palavra_moderna"]]["api"]


def test_alvos_pela_conversao_geral():
    for f in FICHAS:
        pg = f["paginas_wiktionnaire"].get(f["palavra_moderna"])
        if pg:
            esperados = [api_para_projeto(p) for p in pg["api"]]
            if f["pronuncia_tlfi"]:
                esperados = list(dict.fromkeys(esperados + [api_para_projeto(f["pronuncia_tlfi"]["api"])]))
            assert f["alvos"] == esperados


def test_incerto_tem_motivo():
    for f in FICHAS:
        assert (f["estado"] == "INCERTO") == bool(f["motivo_incerto"])


def test_marcas_vem_de_fonte():
    for f in FICHAS:
        if "asterisco" in f["marcas"]:
            assert f["etimo"].startswith("*")
        if "refeita_por_analogia" in f["marcas"]:
            assert f["refeita_motivo"].startswith("índice, ficha")
        if "contaminada" in f["marcas"]:
            assert f["contaminada_por"]


def test_pronuncia_do_tlfi_esta_no_arquivo_salvo():
    usadas = [f for f in FICHAS if f["pronuncia_tlfi"]]
    assert {f["id"] for f in usadas} == {"MACULAM", "TALIATU"}
    for f in usadas:
        t = (RAIZ / f["pronuncia_tlfi"]["arquivo"]).read_text(encoding="utf-8")
        assert f["pronuncia_tlfi"]["citacao"].split("orthographe ")[1] in t


def test_calumniam_fora_da_medida():
    fora = [f["id"] for f in FICHAS if not f["medida"]]
    assert fora == ["CALUMNIAM"]
    assert sum(f["medida"] for f in FICHAS) == 64
