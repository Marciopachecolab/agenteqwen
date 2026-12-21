"""Builds fichas/validacao.json: the 65 validation fichas with their modern pronunciation.

  - the list comes from reference-guide §5 (90 fichas) by code, minus fichas/curadoria_validacao.json "fora";
  - the modern word is the last form of the index column, unless curadoria_validacao says otherwise;
  - the pronunciation is read from fr.wiktionary.org (action=raw), French section, headword lines,
    template {{pron|...|fr}}; every one given there is an accepted variant. The page is saved in
    fichas/fontes_wiktionnaire/ (data only) with its link. No page or no pron: INCERTO.
  - register marks (vieilli, archaïsme, littéraire...) and English loans are read from the same page;
  - contaminated: the etymon (diacritics removed, final M dropped) found in the example column
    of src/tools/rules_v3.csv, in qwen14/verificacao_motor/verificar_motor.py or in fichas/negativos.json.
    Mentions in the skill's chapters are counted apart, for information.
No dev or test file is read.

Run: python -X utf8 -B -I fichas/gerar_validacao.py [--baixar]
"""

import csv
import json
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
sys.path.insert(0, str(RAIZ))
from motor.notacao import api_para_projeto, ligacao_opcional, variantes  # noqa: E402

PRINCIPAL = RAIZ.parent
SKILL = PRINCIPAL / ".agents" / "skills" / "leonard-phonetique-historique"
FONTES = AQUI / "fontes_wiktionnaire"
SAIDA = AQUI / "validacao.json"
UA = "hibrido-leonard-validacao/0.1 (pesquisa de fonetica historica)"
REGISTROS = ["vieilli", "vieux", "archaïsme", "désuet", "littéraire", "rare", "régional", "Moyen Âge"]


def sem_diacriticos(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))


def chave(etimo):
    """*MA(N)SIONEM -> MASIONEM; diacritics and * removed."""
    e = sem_diacriticos(etimo).upper().replace("*", "")
    return re.sub(r"\([^)]*\)", "", e)


def indice():
    linhas = (SKILL / "reference-guide.md").read_text(encoding="utf-8").splitlines()
    out = []
    for ln in linhas:
        m = re.match(r"^\| (\d+) \| `([^`]+)` \| (.+?) \| ([^|]+) \| [^|]+ \| (\d+) \|", ln)
        if m:
            out.append({"n": int(m.group(1)), "etimo": m.group(2), "formas_indice": m.group(3).strip(),
                        "pagina": m.group(4).strip(), "capitulo": int(m.group(5))})
    assert len(out) == 90, len(out)
    return out


def ultima_forma(col):
    m = re.search(r"refait en `([^`]+)`", col)
    if m:
        return m.group(1).lower()
    col = re.sub(r"\*\([^)]*\)\*", "", col)
    formas = re.findall(r"[A-ZÀ-ÜŒ][A-ZÀ-ÜŒ']+", col.replace("`", " "))
    return formas[-1].lower()


def baixar(palavra):
    arq = FONTES / f"{palavra}.wikitext"
    if arq.exists():
        return arq.read_text(encoding="utf-8")
    url = "https://fr.wiktionary.org/w/index.php?" + urllib.parse.urlencode({"title": palavra, "action": "raw"})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            texto = r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        texto = f"#ERRO HTTP {e.code}"
    arq.write_text(texto, encoding="utf-8", newline="\n")
    time.sleep(1.0)
    return texto


def secao_fr(texto):
    m = re.search(r"^== *\{\{langue\|fr\}\} *==", texto, re.M)
    if not m:
        return ""
    fim = re.search(r"^== *\{\{langue\|", texto[m.end():], re.M)
    return texto[m.end(): m.end() + fim.start()] if fim else texto[m.end():]


def _prons_da_linha(ln):
    out = []
    for t in re.findall(r"\{\{pron\|([^}]*)\}\}", ln):
        args = t.split("|")
        if args[-1] != "fr":
            continue
        out += [x.strip() for x in args[:-1] if x.strip() and "=" not in x]
    return out


def ler_pagina(palavra, texto):
    """First headword line of the French section whose bold word is the page title:
    every pronunciation on it. Others on the page are kept apart, for review."""
    fr = secao_fr(texto)
    linhas = fr.splitlines()
    cabecas = [i for i, ln in enumerate(linhas) if ln.startswith(f"'''{palavra}'''") and _prons_da_linha(ln)]
    prons, outras, registros = [], [], []
    if cabecas:
        prons = list(dict.fromkeys(_prons_da_linha(linhas[cabecas[0]])))
        for i in cabecas[1:]:
            outras += [x for x in _prons_da_linha(linhas[i]) if x not in prons and x not in outras]
        for ln in linhas[cabecas[0] + 1:]:
            if ln.startswith("# "):
                registros = [r for r in REGISTROS if "{{" + r in ln]
                break
    antes = fr[: fr.find(linhas[cabecas[0]])] if cabecas else fr
    etim = re.findall(r"=== *\{\{S\|étymologie\}\} *===(.*?)(?=\n===)", antes, re.S)
    etim = etim[-1] if etim else ""
    etim = next((ln for ln in etim.splitlines() if ln.startswith(":")), "")   # first entry only
    return {
        "link": "https://fr.wiktionary.org/wiki/" + urllib.parse.quote(palavra),
        "api": prons, "outras_pronuncias_na_pagina": outras,
        "registros_primeira_acepcao": registros,
        "emprestimo_ingles": bool(re.search(r"^:[^{]*(?:\{\{(?:laé|siècle|R)\|[^}]*\}\}\s*)*(?:De l’|Emprunté à l’|De l\'|Emprunté de l’)\{\{étyl\|en\|fr", etim)),
        "sem_secao_francesa": not fr,
    }


def converter(prons):
    out, erros = [], []
    for p in prons:
        try:
            out.append(api_para_projeto(p))
        except ValueError as e:
            erros.append(str(e))
    return out, erros


def textos_de_contaminacao():
    rows = list(csv.DictReader(open(PRINCIPAL / "src" / "tools" / "rules_v3.csv", encoding="utf-8-sig")))
    exemplos = " ".join(r["example"] for r in rows)
    verif = (PRINCIPAL / "qwen14" / "verificacao_motor" / "verificar_motor.py").read_text(encoding="utf-8")
    negs = " ".join(n["etimo"] for n in json.loads((AQUI / "negativos.json").read_text(encoding="utf-8"))["negativos"])
    caps = " ".join(p.read_text(encoding="utf-8") for p in sorted((SKILL / "chapters").glob("ch*.md")))
    norm = lambda s: sem_diacriticos(s).upper()  # noqa: E731
    return {"catalogo_v3": norm(exemplos), "verificar_motor": norm(verif), "negativos": norm(negs)}, norm(caps)


def achado(texto, etimo):
    radical = chave(etimo)
    radical = radical[:-1] if radical.endswith("M") else radical
    return bool(re.search(r"\b" + re.escape(radical), texto))


def construir(baixar_paginas):
    cur = json.loads((AQUI / "curadoria_validacao.json").read_text(encoding="utf-8"))
    fora = set(cur["fora"]["ids"])
    fontes_cont, capitulos = textos_de_contaminacao()
    fichas = []
    for f in indice():
        k = chave(f["etimo"])
        if k in fora or k.replace("MASIONEM", "MANSIONEM") in fora:
            continue
        over = cur["palavra_moderna"].get(k, {})
        palavra = over.get("palavra") or ultima_forma(f["formas_indice"])
        consultas = [palavra] + over.get("consultar_tambem", [])
        paginas = {}
        for w in consultas:
            arq = FONTES / f"{w}.wikitext"
            if baixar_paginas or arq.exists():
                paginas[w] = ler_pagina(w, baixar(w))
        pg = paginas.get(palavra)
        alvos, erros = converter(pg["api"]) if pg else ([], [])
        tlfi = cur.get("pronuncias_tlfi", {}).get(k)
        if tlfi:
            alvos = list(dict.fromkeys(alvos + [api_para_projeto(tlfi["api"])]))
        marcas = []
        if f["etimo"].startswith("*"):
            marcas.append("asterisco")
        if k in cur["refeitas"]:
            marcas.append("refeita_por_analogia")
        if pg and pg["registros_primeira_acepcao"]:
            marcas.append("forma_antiga_ou_marcada")
        if pg and pg["emprestimo_ingles"]:
            marcas.append("emprestimo_ingles")
        cont = [nome for nome, txt in fontes_cont.items() if achado(txt, f["etimo"])]
        if k in cur.get("contaminadas_extra", {}):
            cont.append("lida: " + cur["contaminadas_extra"][k])
        if cont:
            marcas.append("contaminada")
        estado = "ok" if alvos and not erros else "INCERTO"
        motivo_incerto = None
        if not alvos:
            motivo_incerto = "sem pronúncia francesa na página" if pg else "página não consultada"
        elif erros:
            motivo_incerto = "sinal API sem conversão"
        if pg and pg["emprestimo_ingles"]:
            estado, motivo_incerto = "INCERTO", "a palavra moderna é empréstimo do inglês, não descende do étimo"
        medida = k not in cur.get("fora_da_medida", {})
        fichas.append({
            **f, "id": k, "medida": medida, "motivo_fora": None if medida else cur["fora_da_medida"][k],
            "pronuncia_tlfi": tlfi, "palavra_moderna": palavra, "motivo_palavra": over.get("motivo"),
            "refeita_motivo": cur["refeitas"].get(k), "paginas_wiktionnaire": paginas,
            "alvos": alvos, "variantes": ligacao_opcional([v for a in alvos for v in variantes(a)]),
            "erros_conversao": erros, "estado": estado, "motivo_incerto": motivo_incerto, "marcas": marcas,
            "contaminada_por": cont, "citada_nos_capitulos": achado(capitulos, f["etimo"]),
        })
    return {"_sobre": "Gerado por fichas/gerar_validacao.py. Não editar à mão.", "fichas": fichas}


if __name__ == "__main__":
    FONTES.mkdir(exist_ok=True)
    dados = construir("--baixar" in sys.argv)
    SAIDA.write_text(json.dumps(dados, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    fs = dados["fichas"]
    med = [f for f in fs if f["medida"]]
    print(f"{len(fs)} fichas; medidas {len(med)}; ok {sum(f['estado'] == 'ok' for f in med)}; "
          f"INCERTO {sum(f['estado'] != 'ok' for f in med)}; fora da medida {len(fs) - len(med)}")
