"""The first divergence of each of the 24 words: which engine rule led the derivation away from the skill.

Method (fixed, the same for every word): the engine's forms and the skill's targets are matched in order
(avaliacao._lcs, the metric's own matching). Take the first target counted as an error (not 'resumida',
not 'suspeita'). The last matched pair before it is the last agreement. The divergence is the engine's
next step after that agreement: its rule, its form and its period, next to the target that was missed. If
the engine has no step there, the rule is "(nenhuma: falta uma regra)". The next step can be a harmless
extra step, so the table also lists every engine rule from the last agreement to the next one (at most 5).

Run: python -X utf8 -B revisao/primeira_divergencia.py [rótulo]   -> revisao/primeira_divergencia_<rótulo>.md
Only the 24 construction words: never the validation set, dev or test.
"""

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

import avaliacao as av  # noqa: E402
from motor.derivacao import derivar  # noqa: E402


def primeira(ficha):
    d = derivar(ficha["id"])
    motor = d["formas"]
    alvos, _ = av._alvos(ficha)
    pares = av._lcs(motor, alvos)
    achados = dict((j, i) for i, j in pares)
    erro = next((j for j in range(len(alvos)) if j not in achados and av._classe(alvos[j]) == "erro"), None)
    if erro is None:
        return {"id": ficha["id"], "sem_divergencia": True}
    antes = [(i, j) for i, j in pares if j < erro]
    i_ult, j_ult = antes[-1] if antes else (-1, -1)
    passo = d["passos"][i_ult + 1] if i_ult + 1 < len(d["passos"]) else None
    depois = [i for i, j in pares if j > erro]
    i_prox = depois[0] if depois else len(d["passos"])
    trecho = [p["regra"] for p in d["passos"][i_ult + 1:i_prox]]
    return {"id": ficha["id"], "sem_divergencia": False,
            "ultimo_acordo": alvos[j_ult]["alvo"] if j_ult >= 0 else d["latim"],
            "alvo_perdido": alvos[erro]["alvo"], "rotulo_alvo": alvos[erro]["rotulo"],
            "regra": passo["regra"] if passo else "(nenhuma: falta uma regra)",
            "forma_motor": passo["forma"] if passo else None,
            "periodo": passo["periodo"]["start"] if passo else None,
            "trecho": trecho[:5] + (["…"] if len(trecho) > 5 else [])}


def main():
    rot = sys.argv[1] if len(sys.argv) > 1 else "atual"
    cons = json.loads((RAIZ / "fichas" / "construcao.json").read_text(encoding="utf-8"))["palavras"]
    linhas = ["# Primeira divergência das 24 palavras", "",
              f"Rótulo: `{rot}`. Gerado por `revisao/primeira_divergencia.py` (método no cabeçalho do script).", "",
              "| palavra | último acordo | regra do motor | forma do motor (ano) | alvo perdido (rótulo) | regras até o próximo acordo |",
              "|---|---|---|---|---|---|"]
    por_regra = {}
    for f in cons:
        r = primeira(f)
        if r["sem_divergencia"]:
            linhas.append(f"| {r['id']} | — | sem divergência | — | — | — |")
            continue
        por_regra.setdefault(r["regra"], []).append(r["id"])
        linhas.append(f"| {r['id']} | `{r['ultimo_acordo']}` | `{r['regra']}` | `{r['forma_motor']}` ({r['periodo']}) | "
                      f"`{r['alvo_perdido']}` ({r['rotulo_alvo']}) | {', '.join(r['trecho'])} |")
    linhas += ["", "## Por regra", ""]
    for k, v in sorted(por_regra.items(), key=lambda x: (-len(x[1]), x[0])):
        linhas.append(f"- `{k}` ({len(v)}): {', '.join(v)}")
    saida = RAIZ / "revisao" / f"primeira_divergencia_{rot}.md"
    saida.write_text("\n".join(linhas) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
