"""fichas/latim.json: every measured word has a Latin input form with a source (D-12), and every
length or stress it states can be found in a saved source or in the skill."""

import json
import re
import unicodedata
from pathlib import Path

from fichas import gerar_latim as gl

RAIZ = Path(__file__).resolve().parents[1]
LATIM = {p["id"]: p for p in json.loads((RAIZ / "fichas" / "latim.json").read_text(encoding="utf-8"))["palavras"]}
FONTES = RAIZ / "fichas" / "fontes_latim"
GAFFIOT = json.loads((FONTES / "gaffiot.json").read_text(encoding="utf-8"))
nfc = lambda s: unicodedata.normalize("NFC", s)  # noqa: E731


def _medidas():
    cons = json.loads((RAIZ / "fichas" / "construcao.json").read_text(encoding="utf-8"))["palavras"]
    val = json.loads((RAIZ / "fichas" / "validacao.json").read_text(encoding="utf-8"))["fichas"]
    neg = json.loads((RAIZ / "fichas" / "negativos.json").read_text(encoding="utf-8"))["negativos"]
    return {p["id"] for p in cons} | {f["id"] for f in val if f["medida"]} | {n["etimo"].upper() for n in neg}


def test_toda_palavra_medida_tem_entrada_com_fonte():
    medidas = _medidas()
    assert len(medidas) == 89
    assert medidas <= set(LATIM)
    for k in medidas:
        e = LATIM[k]
        assert e["forma"].startswith("[") and e["forma"].endswith("]"), k
        assert e["fontes"] or e["forma_skill_literal"], k


def test_cada_vogal_tem_fonte_ou_incerto():
    for e in LATIM.values():
        for v in e["vogais"]:
            if v["quantidade"] in ("longa", "breve"):
                assert v["fonte"], (e["id"], v)
            else:
                assert v["quantidade"] in ("INCERTO", "ditongo"), (e["id"], v)
        assert e["incertas"] == sum(v["quantidade"] == "INCERTO" for v in e["vogais"])


def test_tonica_tem_fonte_ou_incerto():
    for e in LATIM.values():
        t = e["tonica"]
        if t["estado"] == "ok":
            assert t["fonte"] and t["posicao"] in gl.nucleos(e["grafia"]), e["id"]
        else:
            assert t["posicao"] is None and t["estado"] == "INCERTO", e["id"]


def _linha_da_skill(onde):
    arq, n = onde.rsplit(":", 1)
    return (gl.SKILL / arq).read_text(encoding="utf-8").splitlines()[int(n) - 1]


def test_marcas_citadas_existem_nas_fontes():
    """Each source string names where the mark is; the mark must be there."""
    vistos = 0
    for e in LATIM.values():
        citacoes = [(v["fonte"], v["quantidade"]) for v in e["vogais"] if v["quantidade"] in ("longa", "breve")]
        citacoes += [(o["fonte"], o["quantidade"]) for v in e["vogais"] for o in v.get("outras", [])]
        citacoes += [(o["fonte"], o["quantidade"]) for v in e["vogais"] for o in v.get("dicionario_ignorado", [])]
        for fonte, _ in citacoes:
            vistos += 1
            if fonte.startswith("decisão do usuário: "):
                continue  # checked in test_decisoes_vem_da_curadoria
            m = re.match(r"skill ([\w/.-]+\.md:\d+): (.+)$", fonte)
            if m:
                assert nfc(m.group(2)) in nfc(_linha_da_skill(m.group(1))), fonte
                continue
            if fonte.startswith("skill p"):
                assert nfc(fonte.split(": ", 1)[1]) == nfc(e["forma_skill_literal"]), fonte
                continue
            if fonte.startswith("skill reference-guide §5"):
                continue  # the index étymon: checked below against the validation file
            m = re.match(r"Gaffiot (.+?): (.+)$", fonte)
            if m:
                v = GAFFIOT["verbetes"][m.group(1)]
                assert v is not None, fonte
                assert m.group(2) in gl.formas_gaffiot(v), fonte
                continue
            m = re.match(r"Wiktionnaire (\S+) \(quadro[^)]*\): (.+)$", fonte)
            if m:
                titulo = m.group(1).rsplit("/", 1)[1]
                w = json.loads((FONTES / f"wikt_{_titulo(titulo)}.json").read_text(encoding="utf-8"))
                assert m.group(2) in w["tabela_la"], fonte
                continue
            m = re.match(r"Wiktionnaire (\S+) \(pron\. \\(.+)\\\)$", fonte)
            if m:
                w = json.loads((FONTES / f"wikt_{_titulo(m.group(1).rsplit('/', 1)[1])}.json").read_text(encoding="utf-8"))
                assert m.group(2) in w["pron_la"], fonte
                continue
            m = re.match(r"Wiktionnaire (\S+): (.+)$", fonte)
            if m:
                w = json.loads((FONTES / f"wikt_{_titulo(m.group(1).rsplit('/', 1)[1])}.json").read_text(encoding="utf-8"))
                assert any(f"'''{m.group(2)}'''" in c for c in w["cabecas_la"]), fonte
                continue
            if fonte.startswith("regra da skill, chapters/ch01-notions-de-base.md:51"):
                assert "sempre breve" in _linha_da_skill("chapters/ch01-notions-de-base.md:51")
                continue
            raise AssertionError(f"fonte sem forma conhecida: {fonte}")
    assert vistos > 100


def _titulo(t):
    from urllib.parse import unquote
    return unquote(t)


def test_etimo_do_indice_citado_e_o_da_validacao():
    val = {f["id"]: f for f in json.loads((RAIZ / "fichas" / "validacao.json").read_text(encoding="utf-8"))["fichas"]}
    for e in LATIM.values():
        for v in e["vogais"]:
            for f in [v.get("fonte") or ""] + [o["fonte"] for o in v.get("outras", [])]:
                if f.startswith("skill reference-guide §5"):
                    assert f.endswith(": " + val[e["id"]]["etimo"]), f


def test_latim_json_e_o_que_o_gerador_produz():
    assert gl.construir() == json.loads((RAIZ / "fichas" / "latim.json").read_text(encoding="utf-8"))


def test_n_velar_por_regra_geral():
    """skill ch01:14: n antes de k, g > ṅ; reference-guide:96: o mesmo para g antes de n."""
    assert gl.projeto("punctum", {}, None) == "[puṅktum]"
    assert gl.projeto("pungit", {}, None) == "[puṅgit]"
    assert gl.projeto("insignias", {}, None) == "[insiṅnias]"
    assert gl.projeto("infantem", {}, None) == "[infantem]"
    for k in ("PUNCTUM", "PUNGIT", "SANCTUM", "INSIGNIAS"):
        assert "ṅ" in LATIM[k]["forma"] and "ṅ" in LATIM[k]["forma_motor"], k


def test_antes_de_nasal_so_vale_a_skill():
    vistos = set()
    for e in LATIM.values():
        for v in e["vogais"]:
            if v["quantidade"] != "ditongo" and gl.antes_de_nasal(e["grafia"], v["posicao"]):
                vistos.add(e["id"])
                if v["quantidade"] != "INCERTO":
                    assert v["fonte"].startswith(("skill ", "decisão do usuário")), (e["id"], v)
                assert all(not o["fonte"].startswith("Gaffiot") for o in v["outras"]), (e["id"], v)
    assert {"INFANTEM", "PUNCTUM", "INSIGNIAS", "GENTEM", "SANCTUM", "PREHENSIONEM", "CONSILIUM"} <= vistos
    assert LATIM["INFANTEM"]["vogais"][0]["dicionario_ignorado"]   # the Gaffiot ī is kept as information


def test_forma_motor_trata_incerto_como_breve():
    for e in LATIM.values():
        incertas = [v["posicao"] for v in e["vogais"] if v["quantidade"] == "INCERTO"]
        assert gl.projeto(e["grafia"], {**{p: "breve" for p in incertas},
                                         **{v["posicao"]: v["quantidade"] for v in e["vogais"]
                                            if v["quantidade"] in ("longa", "breve")}},
                          e["tonica"]["posicao"]) == e["forma_motor"], e["id"]


def test_decisoes_vem_da_curadoria():
    cur = {c["id"]: c for c in json.loads((RAIZ / "fichas" / "curadoria_latim.json").read_text(encoding="utf-8"))["palavras"]}
    for e in LATIM.values():
        dec = cur[e["id"]].get("decisao", {})
        for p, d in dec.get("vogais", {}).items():
            v = next(x for x in e["vogais"] if x["posicao"] == int(p))
            assert v["quantidade"] == d["quantidade"] and v["fonte"].startswith("decisão do usuário"), e["id"]
        if "tonica" in dec:
            assert e["tonica"]["posicao"] == dec["tonica"]["posicao"], e["id"]
        for d in e["divergencias"]:
            assert "resolvida" in d or e["estado"] == "revisar", e["id"]
