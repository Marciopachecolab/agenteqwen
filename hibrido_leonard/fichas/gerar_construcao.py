"""Builds fichas/construcao.json from the worked examples of the skill, by code.

Manual choices (exclusions, corrected targets, suspect spellings) come only from
fichas/curadoria.json, each with its reason. The rest is general:
  - forms are the [...] inside backticks, in reading order;
  - century labels are bold or backtick text with a century in it; a label with
    "a / b / c" goes to its forms by position when the counts match;
  - conversion to the project's notation is motor.notacao.skill_para_projeto;
  - "resumo" marks a step whose form differs from the previous one in more than one place.

Chapter 13 is cut before "### 3." (INGENIUM belongs to test: DECISOES.md D-8).

Run: python -X utf8 -B fichas/gerar_construcao.py
"""

import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from motor.notacao import _units, ligacao_opcional, skill_para_projeto, variantes  # noqa: E402

CAPITULOS = AQUI.parents[1] / ".agents" / "skills" / "leonard-phonetique-historique" / "chapters"
CURADORIA = AQUI / "curadoria.json"
SAIDA = AQUI / "construcao.json"

CRASE = re.compile(r"`([^`]*)`")
NEGRITO = re.compile(r"\*\*(.+?)\*\*")
SECULO = re.compile(r"Latin|MF|\b[IVX]+ᵉ")
ACUTE, MACRON, BREVE, NONSYL = "\u0301", "\u0304", "\u0306", "\u032f"


def texto_capitulo(nome: str) -> str:
    """The chapter text, cut before INGENIUM in chapter 13."""
    t = (CAPITULOS / nome).read_text(encoding="utf-8")
    if nome.startswith("ch13"):
        t = t[:t.index("### 3.")]
    return t


def bloco(texto: str, inicio: str, fim) -> list:
    a = texto.index("## Worked Example")
    b = texto.find("## Key Takeaways", a)
    sec = texto[a:b if b != -1 else len(texto)]
    i = sec.index(inicio)
    j = sec.index(fim, i + len(inicio)) if fim else len(sec)
    return sec[:i], sec[i:j].splitlines()


def paginas(antes: str, linhas: list) -> str:
    for linha in [linhas[0]] + antes.splitlines()[::-1]:
        m = re.search(r"\((pp?\. [^)]*)\)", linha)
        if m:
            return m.group(1)
    return ""


def tokens(linhas):
    """(kind, text) in reading order: ("rotulo", ...) or ("forma", ...).

    Backtick spans are taken out first, so a backtick inside bold text cannot pair
    the wrong ** marks; then bold spans are read on what is left.
    """
    for linha in linhas:
        spans = list(CRASE.finditer(linha))
        plano = CRASE.sub(lambda m: "\x00" * len(m.group(0)), linha)
        eventos = []
        for m in spans:
            formas = re.findall(r"\[[^\]]*\]", m.group(1))
            if formas:
                for k, f in enumerate(formas):
                    eventos.append((m.start(), k, "forma", unicodedata.normalize("NFC", f)))
            elif SECULO.search(m.group(1)):
                eventos.append((m.start(), 0, "rotulo", m.group(1).strip()))
        for m in NEGRITO.finditer(plano):
            texto = m.group(1).replace("\x00", "").strip()
            if SECULO.search(texto):
                eventos.append((m.start(), 0, "rotulo", texto))
        for _, _, kind, text in sorted(eventos):
            yield kind, text


def rotular(toks):
    """Each form with its label; 'a / b / c' by position when counts match."""
    grupos, atual = [], [None, []]
    for kind, text in toks:
        if kind == "rotulo":
            if atual[1] or atual[0] is not None:
                grupos.append(atual)
            atual = [text, []]
        else:
            atual[1].append(text)
    grupos.append(atual)
    out, ultimo = [], None
    for rot, formas in grupos:
        if rot is None:
            rot = ultimo
        ultimo = rot
        partes = [p.strip() for p in rot.split(" / ")] if rot else []
        posicional = len(partes) > 1 and len(partes) == len(formas)
        for k, f in enumerate(formas):
            out.append((f, partes[k] if posicional else rot, posicional))
    return out


def regioes(a: str, b: str) -> int:
    """In how many separate places two forms differ (units: letter + marks)."""
    ua = ["".join([u[0]] + sorted(u[1])) for u in _units(a.strip("[]").replace("(", "").replace(")", ""))]
    ub = ["".join([u[0]] + sorted(u[1])) for u in _units(b.strip("[]").replace("(", "").replace(")", ""))]
    return sum(1 for op in difflib.SequenceMatcher(None, ua, ub, autojunk=False).get_opcodes() if op[0] != "equal")


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def acentos(forma: str) -> int:
    return unicodedata.normalize("NFD", forma).count(ACUTE)


def quantidades(forma: str, fonte: str) -> list:
    out = []
    for k, (b, marks) in enumerate(_units(forma.strip("[]"))):
        if b in "aeiouy" and NONSYL not in marks:
            q = "longa" if MACRON in marks else "breve" if BREVE in marks else None
            out.append({"posicao": k, "vogal": b, "quantidade": q or "não marcada",
                        "origem": f"skill, {fonte}" if q else "desconhecida"})
    return out


def construir() -> dict:
    cur = json.loads(CURADORIA.read_text(encoding="utf-8"))
    gerais = cur.get("suspeitas_gerais", {})
    palavras = []
    for p in cur["palavras"]:
        texto = texto_capitulo(p["capitulo"])
        antes, linhas = bloco(texto, p["inicio"], p["fim"])
        pag = paginas(antes, linhas)
        excluir = {nfc(e["literal"]): e["motivo"] for e in p.get("excluir", [])}
        fora = {nfc(e["literal"]): e["motivo"] for e in p.get("fora_da_medida", [])}
        alvos = {nfc(a["literal"]): a for a in p.get("alvo", [])}
        suspeitas = {nfc(s["literal"]): s["motivo"] for s in p.get("suspeitas", []) + gerais.get(p["id"], [])}
        formas, excluidas = [], []
        for literal, rot, posicional in rotular(tokens(linhas)):
            if literal in excluir:
                excluidas.append({"literal": literal, "motivo": excluir[literal]})
                continue
            if literal in fora:
                excluidas.append({"literal": literal, "motivo": fora[literal], "tipo": "fora_da_medida"})
                continue
            formas.append({"literal": literal, "rotulo": rot, "rotulo_posicional": posicional})
        vistos = {f["literal"] for f in formas} | {e["literal"] for e in excluidas}
        faltam = (set(excluir) | set(fora) | set(alvos) | set(suspeitas)) - vistos
        if faltam:
            raise SystemExit(f"{p['id']}: curadoria cita formas que não estão no bloco: {sorted(faltam)}")
        latim = bool(formas) and formas[0]["rotulo"] == "Latin"
        anterior = None
        for k, f in enumerate(formas):
            eh_latim = latim and k == 0
            conv = skill_para_projeto(f["literal"], latim=eh_latim)
            sem_glide = skill_para_projeto(f["literal"], latim=True)
            marcas = []
            if conv != sem_glide:
                marcas.append("glide_acrescentado")
            if acentos(f["literal"]) > 1:
                marcas.append("dois_acentos")
            if f["literal"] in alvos or f["literal"] in suspeitas or acentos(f["literal"]) > 1:
                marcas.append("grafia_suspeita")
            alvo = conv
            nota = None
            if f["literal"] in alvos:
                alvo = skill_para_projeto(alvos[f["literal"]]["alvo"], latim=eh_latim)
                nota = alvos[f["literal"]]["motivo"]
            elif f["literal"] in suspeitas:
                nota = suspeitas[f["literal"]] + " — alvo pendente de decisão do usuário"
            if anterior is not None:
                n = regioes(anterior, alvo)
                f["regioes_alteradas"] = n
                if n > 1:
                    marcas.append("resumo")
            f.update({"ordem": k + 1, "latim": eh_latim, "convertida": conv, "alvo": alvo,
                      "variantes": variantes(alvo), "marcas": marcas})
            if nota:
                f["nota"] = nota
            anterior = alvo
        final = None if p.get("sem_forma_final") else formas[-1]["alvo"]
        palavras.append({
            "id": p["id"], "etimo_skill": p.get("etimo_skill", p["id"]), "frances": p["frances"],
            "capitulo": p["capitulo"], "paginas": pag,
            "latim_skill": formas[0]["literal"] if latim else None,
            "quantidades": quantidades(formas[0]["literal"], pag) if latim else [],
            "forma_final": final, "variantes_final": ligacao_opcional(variantes(final)) if final else [],
            "sem_forma_final": p.get("sem_forma_final"),
            "formas": formas, "excluidas": excluidas,
        })
    return {"_sobre": "Gerado por fichas/gerar_construcao.py a partir da skill e de fichas/curadoria.json. Não editar à mão.",
            "palavras": palavras}


if __name__ == "__main__":
    dados = construir()
    SAIDA.write_text(json.dumps(dados, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    n = sum(len(p["formas"]) for p in dados["palavras"])
    print(f"{len(dados['palavras'])} palavras, {n} formas, gravado em {SAIDA.name}")
