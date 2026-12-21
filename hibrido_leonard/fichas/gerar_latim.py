"""Builds fichas/latim.json: the Latin input form of every measured word, with the source of
each vowel length and of the stress.

Sources, in this order (DECISOES.md D-12):
  1. skill: the Latin form of the worked example (the 24), and étymon spellings with length marks
     found in the skill's files (index étymon, chapters);
  2. Gaffiot 2016 (gaffiot.fr), the chosen entry: headword and the forms its \\des gives;
  3. Wiktionnaire: page of the form itself (Latin headword), then the lemma's inflection table,
     then the lemma's pronunciation;
  4. Wiktionnaire table convention, only for an ending vowel: the table marks long endings
     (clavōs, clavī), so an ending without a mark is taken as short — labelled as such.
A vowel no source gives is INCERTO. Disagreeing sources are listed in "divergencias".
A dictionary mark is carried to the word only inside the shared stem: the vowel and the letter
after it must be the same in both forms (vĭdĕō says nothing of the e of videre).
Stress: skill (acute), else Wiktionnaire pronunciation, else the Latin stress rule of the skill
(ch01, pp. 11–13) from the lengths, else INCERTO.

Run: python -X utf8 -B -I fichas/gerar_latim.py [--baixar CAMINHO_DO_app.js]
"""

import hashlib
import html
import json
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.error
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
SKILL = RAIZ.parent / ".agents" / "skills" / "leonard-phonetique-historique"
FONTES = AQUI / "fontes_latim"
SAIDA = AQUI / "latim.json"
UA = "hibrido-leonard-validacao/0.1 (pesquisa de fonetica historica)"
GAFFIOT_URL = "https://gaffiot.fr/ (Gaffiot 2016, texto embutido no aplicativo)"
MACRON, BREVE, ACUTE, NONSYL = "\u0304", "\u0306", "\u0301", "\u032f"
VOG = "aeiouy"
VELAR = "\u1E45"   # ṅ


def nfd(s):
    return unicodedata.normalize("NFD", s)


def nu(s):
    """lower case, no marks, æ -> ae, œ -> oe."""
    s = s.replace("æ", "ae").replace("œ", "oe").replace("Æ", "ae").replace("Œ", "oe")
    return "".join(c for c in nfd(s) if not unicodedata.combining(c)).lower()


def letras(s):
    """[(letter, {marks})] of a written form; æ/œ split in two letters."""
    s = s.replace("æ", "ae").replace("œ", "oe")
    out = []
    for c in nfd(s):
        if unicodedata.combining(c) and out:
            out[-1][1].add(c)
        elif c.isalpha():
            out.append([c.lower(), set()])
    return out


def nucleos(grafia):
    """Positions of the syllabic vowels of a Latin spelling (j, v are consonants; the 2nd
    letter of au, ae, oe is not a nucleus)."""
    g = nu(grafia)
    pos, i = [], 0
    while i < len(g):
        if g[i] in VOG:
            pos.append(i)
            if g[i:i + 2] in ("au", "ae", "oe"):
                i += 1
        i += 1
    return pos


def ditongo(grafia, p):
    return nu(grafia)[p:p + 2] in ("au", "ae", "oe")


def q_de(marks):
    return "longa" if MACRON in marks else "breve" if BREVE in marks else None


# ---------------- sources ----------------

def baixar_wikt(titulo):
    arq = FONTES / f"wikt_{titulo}.json"
    if arq.exists():
        return json.loads(arq.read_text(encoding="utf-8"))
    url = "https://fr.wiktionary.org/w/api.php?" + urllib.parse.urlencode(
        {"action": "parse", "page": titulo, "prop": "text|wikitext", "format": "json", "formatversion": "2"})
    for tentativa in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as r:
                d = json.loads(r.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or tentativa == 5:
                raise SystemExit(f"Wiktionnaire {titulo}: {e}")   # nothing cached; run again later
            time.sleep(10 * (tentativa + 1))
    time.sleep(3.0)
    out = {"titulo": titulo, "link": "https://fr.wiktionary.org/wiki/" + urllib.parse.quote(titulo)}
    if "error" in d:
        out["erro"] = d["error"].get("info", "?")
    else:
        h, w = d["parse"]["text"], d["parse"]["wikitext"]
        m = re.search(r"^== *\{\{langue\|la\}\} *==", w, re.M)
        la = ""
        if m:
            la = w[m.end():]
            f = re.search(r"^== *\{\{langue\|", la, re.M)
            la = la[:f.start()] if f else la
        out["cabecas_la"] = [ln for ln in la.splitlines() if ln.startswith("'''")][:4]
        out["definicoes_la"] = [ln for ln in la.splitlines() if ln.startswith("# ")][:4]
        out["pron_la"] = re.findall(r"\{\{pron\|([^|}]+)\|la\}\}", la)[:3]
        a = h.find('id="Latin"')
        sec = h[a:] if a >= 0 else ""
        b = re.search(r'<h2[^>]*id="(?!Latin)', sec[20:])
        sec = sec[:b.start() + 20] if b else sec
        cel = []
        for t in re.findall(r'<table[^>]*class="[^"]*flextable[^"]*"[^>]*>(.*?)</table>', sec, re.S):
            for c in re.findall(r"<td[^>]*>(.*?)</td>", t, re.S):
                txt = html.unescape(re.sub(r"<[^>]+>", " ", c))
                cel += [x for x in re.split(r"[\s,/]+", txt) if x and re.fullmatch(r"[a-zA-Zāēīōūȳăĕĭŏŭæœ\u0304\u0306]+", x)]
        out["tabela_la"] = list(dict.fromkeys(cel))
    (arq).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return out


def extrair_gaffiot(app_js, cabecas):
    t = Path(app_js).read_text(encoding="utf-8", errors="replace")
    dados = {"fonte": GAFFIOT_URL, "sha256_app_js": hashlib.sha256(Path(app_js).read_bytes()).hexdigest(), "verbetes": {}}
    for c in cabecas:
        m = re.search(r"\\\\entree\{" + re.escape(c) + r",?\}([^`]{0,400})", t)
        if m:
            corpo = m.group(1)
            cab = re.split(r"\\\\gen\{|\\\\pp\{| : ", corpo)[0]
            d = re.search(r"\\\\des\{([^}]*)\}", cab)
            gl = re.sub(r"\\\\[a-z]+\{([^}]*)\}", r"\1", corpo)
            resto = corpo[len(cab):].lstrip("\\")
            dados["verbetes"][c] = {"entree": c, "des": d.group(1) if d else "", "cabeca": re.sub(r"\s+", " ", cab)[:160],
                                    "substantivo": resto.startswith("gen{"),
                                    "inicio": re.sub(r"\s+", " ", gl)[:160]}
        else:
            dados["verbetes"][c] = None
    (FONTES / "gaffiot.json").write_text(json.dumps(dados, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


# Endings a Gaffiot \des gives after the headword (unmarked spelling). Anything else is a whole word.
DESINENCIAS_VERBO = {"avi", "atum", "are", "ere", "ire", "ii", "ui", "itum", "ivi", "atus", "ari"}
DESINENCIAS_CURTAS = {"a", "um", "ae", "i", "e", "is", "us"}          # replace the headword's own ending
DESINENCIAS_NOME = {"atis", "otis", "onis", "oris", "utis", "ii", "us", "ei", "gra", "grum", "tis"}


def formas_gaffiot(v):
    r"""Headword and the forms its \des gives: whole words as they are, endings put on the stem.
    Verb (some \des ending is a verb ending): -or drops 'or'; an ending in a- drops 'ō'; otherwise
    a vowel + ō drops both (vĭdĕō + ēre -> vĭdēre), else 'ō' alone (mittō + ĕre -> mittĕre).
    Noun or adjective: a short ending replaces the headword's -us/-um/-is/-a/-e (ămīcus + ī -> ămīcī);
    a longer one starts at the last same letter of the headword (nĕpōs + ōtis -> nĕpōtis)."""
    head = re.sub(r"^\d+ ", "", v["entree"]).strip(", ")
    frags = []
    for x in v["des"].split(","):
        x = x.strip(" .")
        if x and re.search(r"[a-zāēīōūăĕĭŏŭæ]", x):
            frags.append(x.split()[0])
    verbo = any(nu(f) in DESINENCIAS_VERBO - DESINENCIAS_NOME for f in frags)   # "ĭī" alone is not enough
    uh = nu(head)
    out = []
    for frag in frags:
        uf = nu(frag)
        if verbo and uf in DESINENCIAS_VERBO:
            if uh.endswith("or"):
                n = 2
            elif uf.startswith("a"):
                n = 1
            elif len(uh) >= 2 and uh[-2] in VOG:
                n = 2
            else:
                n = 1
            out.append(head[: _corte(head, n)] + frag)
        elif not verbo and uf in DESINENCIAS_CURTAS:
            fim = next((e for e in ("us", "um", "is", "a", "e") if uh.endswith(e)), None)
            if fim:
                out.append(head[: _corte(head, len(fim))] + frag)
        elif not verbo and uf in DESINENCIAS_NOME:
            k = uh.rfind(uf[0], 1)
            out.append(head[: _corte(head, len(uh) - k)] + frag if k > 0 else head[: _corte(head, 1)] + frag)
        elif v.get("substantivo") and uf not in DESINENCIAS_VERBO | DESINENCIAS_CURTAS | DESINENCIAS_NOME:
            out.append(frag)                                   # a noun's genitive: noctis, gentis
        # a verb's whole words are perfect or supine stems (vīdī, pūnctum): not the present stem
    return out + [head]


def _corte(marcado, n_letras_fim):
    """Index in the marked string that leaves out its last n letters."""
    ls = [i for i, c in enumerate(nfd(marcado)) if not unicodedata.combining(c)]
    s = nfd(marcado)
    return len(unicodedata.normalize("NFC", s[: ls[len(ls) - n_letras_fim]]))


def _nucleos_pron(p):
    return [k for k in range(len(p)) if p[k] in VOG and p[k + 1:k + 2] != NONSYL]


def pron_para_marcado(titulo, pron):
    """Wiktionnaire IPA of a lemma ('ˈmit.toː') put on its spelling: 'mĭttō'. None if vowels do not line up."""
    p = pron.replace(".", "").replace("ˈ", "").replace("ˌ", "")
    pn, nuc = _nucleos_pron(p), nucleos(titulo)
    if len(pn) != len(nuc):
        return None
    ls = list(nu(titulo))
    for k, kp in zip(nuc, pn):
        ls[k] = ls[k] + (MACRON if p[kp + 1:kp + 2] == "ː" else BREVE)
    return unicodedata.normalize("NFC", "".join(ls))


def tonica_pron(titulo, pron):
    """Position (in the spelling) of the vowel the IPA stresses, or None."""
    if "ˈ" not in pron:
        return None
    antes = pron[:pron.index("ˈ")].replace(".", "").replace("ˌ", "")
    nuc = nucleos(titulo)
    i = len(_nucleos_pron(antes))
    if len(_nucleos_pron(pron.replace(".", "").replace("ˈ", "").replace("ˌ", ""))) != len(nuc):
        return None
    return nuc[i]


def evid_prefixo(marcado, grafia, p):
    """Mark of the stem vowel at p, if the forms share that vowel and the letter after it.
    Never for a vowel in the last syllable of either form: a final syllable shortens on its own
    (hŏnŏr / honōrem, ămō / amăt), so a longer or shorter form says nothing about it.
    A one-syllable source is kept (gēns / gentem)."""
    nt, ns = nucleos(grafia), nucleos("".join(x[0] for x in letras(marcado)))
    if p >= nt[-1] or (len(ns) > 1 and p >= ns[-1]):
        return None
    a, b = letras(marcado), nu(grafia)
    ua = "".join(x[0] for x in a)
    L = 0
    while L < min(len(ua), len(b)) and ua[L] == b[L]:
        L += 1
    if p + 1 < L:
        return q_de(a[p][1])
    return None


def evid_exata(marcado, grafia, p, convencao=False):
    a = letras(marcado)
    if "".join(x[0] for x in a) != nu(grafia):
        return None
    q = q_de(a[p][1])
    if q is None and convencao and p > nucleos(grafia)[-2 if len(nucleos(grafia)) > 1 else -1] and p == nucleos(grafia)[-1]:
        return "breve"
    return q


def evid_por_vogais(marcado, grafia, cortar_m=True):
    """Skill spellings ([kīwĭtátem], MĬ́TTĔRE): vowels lined up one by one, when counts match."""
    s = nfd(marcado)
    vs = []
    i = 0
    while i < len(s):
        c = s[i]
        j = i + 1
        mk = set()
        while j < len(s) and unicodedata.combining(s[j]):
            mk.add(s[j])
            j += 1
        if c.lower() in VOG and NONSYL not in mk:
            vs.append(mk)
        i = j
    nuc = nucleos(grafia)
    if len(vs) != len(nuc):
        return None
    return {p: (q_de(m), ACUTE in m) for p, m in zip(nuc, vs)}


# ---------------- skill ----------------

def tokens_skill():
    out = []
    for p in sorted(SKILL.rglob("*.md")):
        t = p.read_text(encoding="utf-8")
        if p.name.startswith("ch13"):
            t = t[: t.index("### 3.")]
        for n, ln in enumerate(t.splitlines(), 1):
            for tok in re.findall(r"[\*A-ZÀ-ÜĀ-ž\u0300-\u036f]{3,}", ln):
                if re.search("[\u0301\u0304\u0306]", nfd(tok)):
                    out.append((unicodedata.normalize("NFC", tok), f"{p.relative_to(SKILL).as_posix()}:{n}"))
    return out


def skill_para_palavra(grafia, toks, extra):
    g = nu(grafia)
    alvo = {g, g[:-1] if g.endswith("m") else g}
    achados = []
    for tok, onde in toks + extra:
        u = nu(tok).replace("*", "")
        if u in alvo:
            achados.append((tok, onde))
    return list(dict.fromkeys(achados))


# ---------------- stress ----------------

def tonica_regra(grafia, quant):
    """Latin stress rule (skill ch01, pp. 11–13): 2 syllables -> 1st; else penult if heavy, else antepenult."""
    nuc = nucleos(grafia)
    g = nu(grafia)
    if len(nuc) == 1:
        return nuc[0], "monossílabo"
    if len(nuc) == 2:
        return nuc[0], "regra: dissílabo, tônica na 1ª"
    pen, ult = nuc[-2], nuc[-1]
    ini = pen + (2 if ditongo(grafia, pen) else 1)
    cons = g[ini:ult].replace("h", "")
    n = len(cons) + cons.count("x")
    if g[pen + 1:pen + 2] in tuple(VOG) and not ditongo(grafia, pen):
        return nuc[-3], "regra: penúltima em hiato (breve, ch01:51) -> antepenúltima"
    if ditongo(grafia, pen) or quant.get(pen) == "longa":
        return pen, "regra: penúltima longa"
    if n >= 2:
        if len(cons) == 2 and cons[0] in "pbtdcg" and cons[1] in "lr":
            return None, "regra: penúltima antes de muta cum liquida (indecidível)"
        return pen, "regra: penúltima fechada"
    if quant.get(pen) == "breve":
        return nuc[-3], "regra: penúltima breve e aberta"
    return None, "regra: quantidade da penúltima desconhecida"


# ---------------- writing ----------------

def projeto(grafia, quant, tonica):
    g = nu(grafia)
    out, i = [], 0
    while i < len(g):
        c = g[i]
        if i in quant or i in [tonica]:
            mk = ""
            if quant.get(i) == "longa":
                mk += MACRON
            elif quant.get(i) == "breve":
                mk += BREVE
            if i == tonica:
                mk += ACUTE
            out.append(c + mk)
            if g[i:i + 2] in ("au", "ae", "oe"):
                out.append(g[i + 1] + NONSYL)
                i += 1
        elif g[i:i + 2] in ("au", "ae", "oe"):
            out.append(c + g[i + 1] + NONSYL)
            i += 1
        elif (c == "n" and g[i + 1:i + 2] in ("c", "k", "g", "q", "x")) or (c == "g" and g[i + 1:i + 2] == "n"):
            out.append(VELAR)   # skill ch01:14 "n antes de k, g" > ṅ; reference-guide:96 "assim como g antes de n"
        else:
            out.append({"c": "k", "v": "w", "j": "y", "x": "ks", "q": "k"}.get(c, c))
        i += 1
    return "[" + unicodedata.normalize("NFC", "".join(out)) + "]"


def antes_de_nasal(grafia, p):
    """The vowel at p stands before nasal + consonant (nf, ns, nct, mb, nn...)."""
    g = nu(grafia)
    return g[p + 1:p + 2] in ("n", "m") and p + 2 < len(g) and g[p + 2] not in VOG


# ---------------- build ----------------

def construir():
    cur = json.loads((AQUI / "curadoria_latim.json").read_text(encoding="utf-8"))["palavras"]
    cons = {p["id"]: p for p in json.loads((AQUI / "construcao.json").read_text(encoding="utf-8"))["palavras"]}
    val = {f["id"]: f for f in json.loads((AQUI / "validacao.json").read_text(encoding="utf-8"))["fichas"]}
    gaf = json.loads((FONTES / "gaffiot.json").read_text(encoding="utf-8"))
    toks = tokens_skill()
    saida = []
    for c in cur:
        g = c["grafia"]
        nuc = nucleos(g)
        ev = {p: [] for p in nuc}            # p -> [(source, quantity)]
        ton = []                             # [(source, position)]
        dois_acentos = []                    # skill tokens with two acute accents: no stress from them
        literal = None
        if c["grupo"] == "construcao" and cons[c["id"]]["latim_skill"]:
            literal = cons[c["id"]]["latim_skill"]
            pag = cons[c["id"]]["paginas"]
            m = evid_por_vogais(literal, g)
            if m is None:
                raise SystemExit(f"{c['id']}: as vogais de {literal} não se alinham com {g}")
            dois = sum(ac for _, ac in m.values()) > 1
            if dois:
                dois_acentos.append(f"skill {pag}: {literal}")
            for p, (q, ac) in m.items():
                if q:
                    ev[p].append((f"skill {pag}: {literal}", q))
                if ac and not dois:
                    ton.append((f"skill {pag}: {literal}", p))
        usados_skill = []
        extra = []
        if c["id"] in val:
            extra.append((val[c["id"]]["etimo"], f"reference-guide §5, ficha {val[c['id']]['n']}"))
        for tok, onde in skill_para_palavra(g, toks, extra):
            m = evid_por_vogais(tok.replace("*", ""), g)
            if m is None:
                continue
            usados_skill.append((tok, onde))
            dois = sum(ac for _, ac in m.values()) > 1
            if dois:
                dois_acentos.append(f"skill {onde}: {tok}")
            for p, (q, ac) in m.items():
                if q:
                    ev[p].append((f"skill {onde}: {tok}", q))
                if ac and not dois:
                    ton.append((f"skill {onde}: {tok}", p))
        gn = nu(g)
        for p in nuc:   # hiatus: skill ch01:51, "cuja primeira vogal é sempre breve em latim clássico"
            if not ditongo(g, p) and p + 1 < len(gn) and gn[p + 1] in VOG:
                ev[p].append(("regra da skill, chapters/ch01-notions-de-base.md:51 (vogal em hiato é breve)", "breve"))
        ton_pron = []
        fontes = []
        if literal:
            fontes.append({"tipo": "skill, exemplo trabalhado", "onde": cons[c["id"]]["paginas"], "forma": literal})
        for tok, onde in usados_skill:
            fontes.append({"tipo": "skill", "onde": onde, "forma": tok})
        v = gaf["verbetes"].get(c["gaffiot"]) if c["gaffiot"] else None
        if c["gaffiot"]:
            fontes.append({"tipo": "Gaffiot 2016", "verbete": c["gaffiot"], "des": v["des"] if v else None,
                           "sentido": v["inicio"] if v else None, "achado": bool(v)})
        if v:
            for f in formas_gaffiot(v):
                for p in nuc:
                    q = evid_prefixo(f, g, p) if nu(f) != nu(g) else evid_exata(f, g, p)
                    if q:
                        ev[p].append((f"Gaffiot {c['gaffiot']}: {f}", q))
        wf = json.loads((FONTES / f"wikt_{nu(g)}.json").read_text(encoding="utf-8")) if (FONTES / f"wikt_{nu(g)}.json").exists() else None
        if wf and not wf.get("erro") and wf.get("cabecas_la"):
            lema_ok = c["wiktionnaire"] and any(c["wiktionnaire"] in d for d in wf.get("definicoes_la", []))
            fontes.append({"tipo": "Wiktionnaire, página da forma", "link": wf["link"], "cabeca": wf["cabecas_la"][0],
                           "definicao": (wf.get("definicoes_la") or [""])[0], "do_lema_escolhido": bool(lema_ok)})
            if lema_ok:
                for pr in wf.get("pron_la", []):
                    if tonica_pron(g, pr) is not None:
                        ton_pron.append((f"Wiktionnaire {wf['link']} (pron. \\{pr}\\)", tonica_pron(g, pr)))
                cab = re.search(r"'''([^']+)'''", wf["cabecas_la"][0]).group(1)
                for p in nuc:
                    q = evid_exata(cab, g, p)
                    if q:
                        ev[p].append((f"Wiktionnaire {wf['link']}: {cab}", q))
        wl = None
        if c["wiktionnaire"]:
            wl = json.loads((FONTES / f"wikt_{c['wiktionnaire']}.json").read_text(encoding="utf-8"))
            fontes.append({"tipo": "Wiktionnaire, lema", "link": wl["link"], "erro": wl.get("erro"),
                           "pron": wl.get("pron_la"), "tabela": bool(wl.get("tabela_la"))})
            cel = [x for x in wl.get("tabela_la", []) if nu(x) == nu(g)]
            marca_longas = any(MACRON in nfd(x) for x in wl.get("tabela_la", []))
            for x in cel:
                for p in nuc:
                    q = evid_exata(x, g, p)
                    if q:
                        ev[p].append((f"Wiktionnaire {wl['link']} (quadro): {x}", q))
            for pr in wl.get("pron_la", []):
                mk = pron_para_marcado(c["wiktionnaire"], pr) if "ː" in pr else None   # no ː: length not marked
                if mk:
                    for p in nuc:
                        q = evid_prefixo(mk, g, p) if nu(mk) != nu(g) else evid_exata(mk, g, p)
                        if q:
                            ev[p].append((f"Wiktionnaire {wl['link']} (pron. \\{pr}\\)", q))
                    if nu(c["wiktionnaire"]) == nu(g) and tonica_pron(g, pr) is not None:
                        ton_pron.append((f"Wiktionnaire {wl['link']} (pron. \\{pr}\\)", tonica_pron(g, pr)))
            if cel and marca_longas:
                for x in cel:
                    for p in nuc:
                        if not any(q for _, q in ev[p]) and evid_exata(x, g, p, convencao=True) == "breve" and q_de(letras(x)[p][1]) is None:
                            ev[p].append((f"Wiktionnaire {wl['link']} (quadro, desinência sem macron = breve por convenção): {x}", "breve"))
        quant, vogais, diverg = {}, [], []
        decisao = c.get("decisao", {})
        dec_vogais = decisao.get("vogais", {})
        for p in nuc:
            if ditongo(g, p):
                vogais.append({"posicao": p, "vogal": nu(g)[p:p + 2], "quantidade": "ditongo", "fonte": "ditongo"})
                continue
            qs, ignorado = ev[p], []
            if antes_de_nasal(g, p):   # D-13: before nasal + consonant only the skill counts
                ignorado = [x for x in qs if not x[0].startswith("skill ")]
                qs = [x for x in qs if x[0].startswith("skill ")]
            dec = dec_vogais.get(str(p))
            if dec:
                qs = [(f"decisão do usuário: {dec['motivo']}", dec["quantidade"])] + qs
            escolhida = qs[0] if qs else None
            if len({q for _, q in qs}) > 1:
                d = {"posicao": p, "vogal": nu(g)[p], "fontes": [{"fonte": s, "quantidade": q} for s, q in qs]}
                if dec:
                    d["resolvida"] = dec["motivo"]
                diverg.append(d)
            if escolhida:
                quant[p] = escolhida[1]
            vogais.append({"posicao": p, "vogal": nu(g)[p], "quantidade": escolhida[1] if escolhida else "INCERTO",
                           "fonte": escolhida[0] if escolhida else None,
                           "outras": [{"fonte": s, "quantidade": q} for s, q in qs[1:]],
                           "dicionario_ignorado": [{"fonte": s, "quantidade": q} for s, q in ignorado]})
        regra_pos, regra_txt = tonica_regra(g, quant)
        todas = ton + ton_pron
        if "tonica" in decisao:
            todas = [(f"decisão do usuário: {decisao['tonica']['motivo']}", decisao["tonica"]["posicao"])] + todas
        if todas:
            tpos, tfonte = todas[0][1], todas[0][0]
            if len({p for _, p in todas}) > 1:
                d = {"tonica": [{"fonte": s, "posicao": p} for s, p in todas]}
                if "tonica" in decisao:
                    d["resolvida"] = decisao["tonica"]["motivo"]
                diverg.append(d)
        else:
            tpos, tfonte = regra_pos, regra_txt
        if todas and regra_pos is not None and regra_pos != tpos:
            diverg.append({"tonica_regra_x_fonte": {"fonte": tfonte, "posicao": tpos, "regra": regra_pos},
                           **({"resolvida": decisao["tonica"]["motivo"]} if "tonica" in decisao else {})})
        if dois_acentos:
            diverg.append({"dois_acentos_sem_tonica": dois_acentos,
                           **({"resolvida": decisao["tonica"]["motivo"]} if "tonica" in decisao else {})})
        incertas = [x for x in vogais if x["quantidade"] == "INCERTO"]
        saida.append({
            "id": c["id"], "grupo": c["grupo"], "grafia": g, "nota": c["nota"],
            "forma": projeto(g, quant, tpos), "forma_skill_literal": literal,
            "forma_motor": projeto(g, {**{v["posicao"]: "breve" for v in vogais if v["quantidade"] == "INCERTO"}, **quant}, tpos),
            "tonica": {"posicao": tpos, "fonte": tfonte if tpos is not None else None,
                       "outras": [{"fonte": s, "posicao": p} for s, p in todas[1:]],
                       "estado": "ok" if tpos is not None else "INCERTO", "regra": regra_txt},
            "vogais": vogais, "incertas": len(incertas), "divergencias": diverg, "fontes": fontes,
            "estado": "ok" if not incertas and tpos is not None and not [d for d in diverg if "resolvida" not in d] else "revisar",
        })
    return {"_sobre": "Gerado por fichas/gerar_latim.py a partir da skill, do Gaffiot 2016 e do Wiktionnaire (D-12). Não editar à mão.",
            "forma_motor": "a forma de entrada do motor: cada vogal INCERTO tratada como breve (convenção D-13)",
            "palavras": saida}


if __name__ == "__main__":
    FONTES.mkdir(exist_ok=True)
    cur = json.loads((AQUI / "curadoria_latim.json").read_text(encoding="utf-8"))["palavras"]
    if "--baixar" in sys.argv:
        extrair_gaffiot(sys.argv[sys.argv.index("--baixar") + 1], sorted({c["gaffiot"] for c in cur if c["gaffiot"]}))
        for t in sorted({c["wiktionnaire"] for c in cur if c["wiktionnaire"]} | {nu(c["grafia"]) for c in cur}):
            baixar_wikt(t)
    d = construir()
    SAIDA.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    ps = d["palavras"]
    print(f"{len(ps)} palavras; ok {sum(p['estado'] == 'ok' for p in ps)}; revisar {sum(p['estado'] != 'ok' for p in ps)}")
