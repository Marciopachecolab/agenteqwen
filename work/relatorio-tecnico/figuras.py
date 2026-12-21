"""Figuras do relatorio tecnico (matplotlib, API orientada a objetos).

Le dados_relatorio.json (gerado por consolidar_dados.py) e grava PNG (200 dpi) e SVG em figuras/,
com um manifesto de proveniencia. Nenhum dado e alterado, suavizado ou inventado:
pontos individuais sao mostrados sempre que existem; quando a fonte so traz media e min-max
(comparison_dev.md de Sara), a figura mostra media e faixa e diz isso na legenda.

Uso: python figuras.py dados_relatorio.json figuras/
"""
import json
import statistics as st
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

DADOS = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

# Okabe-Ito (seguro para daltonismo); cor sempre acompanhada de marcador, hachura ou rotulo.
OI = {"azul": "#0072B2", "laranja": "#E69F00", "verde": "#009E73", "rosa": "#CC79A7",
      "vermelhao": "#D55E00", "celeste": "#56B4E9", "amarelo": "#F0E442", "cinza": "#7a7a7a"}
MODELO = {"Qwen3 8B": (OI["azul"], "o"), "Qwen3 14B": (OI["laranja"], "s"),
          "Qwen3 27B": (OI["rosa"], "D"), "GPT-5": (OI["verde"], "^")}

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9,
    "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#444444",
    "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6, "axes.axisbelow": True,
    "legend.frameon": False, "svg.fonttype": "none", "figure.facecolor": "white",
})
manifesto = []
EXCLUIR = {"20261221_003439", "20261221_012711"}


def salvar(fig, nome, descricao, fontes, transformacoes):
    for ext in ("png", "svg"):
        fig.savefig(OUT / f"{nome}.{ext}", dpi=200, facecolor="white")
    plt.close(fig)
    manifesto.append({"figura": nome, "descricao": descricao, "fontes": fontes, "transformacoes": transformacoes})


def fw(versao, modelo=None, thinking=None, pedidas=8):
    rows = [r for r in DADOS["fireworks"] if r["versao"] == versao and r["pedidas"] == pedidas
            and r.get("entries_scored") and r["stamp"] not in EXCLUIR]
    if modelo:
        rows = [r for r in rows if r["modelo"] == modelo]
    if thinking:
        rows = [r for r in rows if r["thinking"] == thinking]
    return rows


# ---------------------------------------------------------------- Figura 1: matriz de responsabilidade
COLUNAS = ["Forma\nlatina", "Avanço no\ntempo", "Seleção de\nregras", "Escrita da\nforma",
           "Ordem entre\nregras", "Parada", "Explicação\nregistrada"]
# M = modelo decide livremente; R = modelo decide dentro de opcoes restritas/verificadas pelo codigo;
# C = codigo decide.
LINHAS = [
    ("Baseline (LLM direto)", "M M M M M M M"),
    ("Loop1  latin_form", "R M M M M M M"),
    ("Loop2/3  + rules_in_period", "R M M M M M M"),
    ("Loop4  + write_form", "R M M M M M M"),
    ("Workflow por século (Sara)", "R C R M M C M"),
    ("Loop5  apply_rule (contexto cresce)", "R M R C M M M"),
    ("Loop6  apply_rule (contexto reconstruído)", "R M R C M M M"),
    ("V3 local  classificador + WRITER", "R C R R C C M"),
    ("V2 Fireworks  motor corrigido + períodos", "R R R C M C M"),
    ("V2.1 Fireworks  pré-verificação", "R C R C M C M"),
    ("V2.2 Fireworks  política histórica", "R C R C R C C"),
]
COR = {"M": OI["laranja"], "R": OI["celeste"], "C": OI["azul"]}
fig, ax = plt.subplots(figsize=(7.4, 4.6), layout="constrained")
for i, (nome, cel) in enumerate(LINHAS):
    for j, c in enumerate(cel.split()):
        ax.add_patch(plt.Rectangle((j, i), 0.94, 0.88, color=COR[c], linewidth=0))
        ax.text(j + 0.47, i + 0.44, c, ha="center", va="center", fontsize=9, fontweight="bold",
                color="white" if c == "C" else "#111111")
ax.set_xlim(0, len(COLUNAS))
ax.set_ylim(len(LINHAS), 0)
ax.set_xticks([j + 0.47 for j in range(len(COLUNAS))], COLUNAS, fontsize=8)
ax.xaxis.tick_top()
ax.set_yticks([i + 0.44 for i in range(len(LINHAS))], [n for n, _ in LINHAS], fontsize=8.5)
ax.grid(False)
for s in ax.spines.values():
    s.set_visible(False)
ax.tick_params(length=0)
for y in (4, 7, 8):
    ax.axhline(y - 0.06, color="#333333", linewidth=0.8)
ax.legend(handles=[Patch(color=COR["M"], label="M  modelo decide livremente"),
                   Patch(color=COR["R"], label="R  modelo escolhe entre opções restritas ou verificadas pelo código"),
                   Patch(color=COR["C"], label="C  código decide")],
          loc="upper center", bbox_to_anchor=(0.42, -0.01), ncol=1, fontsize=8)
salvar(fig, "fig1_matriz_responsabilidade",
       "Quem toma cada decisão da derivação em cada arquitetura estudada.",
       ["qwen14/projeto_093a6d8/configs/*.json (campo change)", "qwen14/projeto_093a6d8/src/agent.py",
        "qwen14/projeto_093a6d8/src/agent_steps.py", "src/agent_boost_v3_writer.py", "docs/adr/0001-v3-pipeline-fixo.md",
        "V2fireworks/controlado.py", "V21Fireworks/controlado.py", "V22Fireworks/controlado.py", "V22Fireworks/historical.py"],
       ["classificação manual a partir da leitura do código; não é métrica"])


# ---------------------------------------------------------------- Figura 2: desempenho por arquitetura
def sara(cfg):
    s = next(x for x in DADOS["sara"] if x["config"] == cfg)
    return {"rec": [v * 100 for v in s["recall"]], "fin": list(s["final"]), "n": s["runs"], "pontos": None}


def pontos(rec, fin):
    return {"rec": [st.mean(rec), min(rec), max(rec)], "fin": [st.mean(fin), min(fin), max(fin)],
            "n": len(rec), "pontos": (rec, fin)}


def de_runs(rows):
    return pontos([r["exact_recall"] * 100 for r in rows], [r["final_form_correct"] for r in rows]) if rows else None


def loop(loop_, modelo):
    rows = [x for x in DADOS["loop56"] if x["loop"] == loop_ and x["modelo"] == modelo]
    return pontos([x["recall"] * 100 for x in rows], [x["final"] for x in rows])


v3 = DADOS["v3"]
LIN = [  # (familia, rotulo, modelo, thinking_desligado, dados)
    ("Sem agente", "LLM direto", "Qwen3 8B", False, sara("qwen8b (baseline)")),
    ("Sem agente", "LLM direto", "Qwen3 27B", False, sara("qwen27b (baseline)")),
    ("Sem agente", "LLM direto", "GPT-5", False, sara("gpt5-v4 (baseline)")),
    ("ReAct · Sara", "Loop1", "Qwen3 8B", False, sara("qwen8b_agent-latin")),
    ("ReAct · Sara", "Loop1", "Qwen3 14B", False, sara("qwen14b_agent-latin")),
    ("ReAct · Sara", "Loop1", "GPT-5", False, sara("gpt5_agent-latin")),
    ("ReAct · Sara", "Loop2", "Qwen3 8B", False, sara("qwen8b_agent-period")),
    ("ReAct · Sara", "Loop2", "Qwen3 14B", False, sara("qwen14b_agent-period")),
    ("ReAct · Sara", "Loop2", "GPT-5", False, sara("gpt5_agent-period")),
    ("ReAct · Sara", "Loop3", "Qwen3 8B", False, sara("qwen8b_agent-period-ex")),
    ("ReAct · Sara", "Loop3*", "Qwen3 14B", False, sara("qwen14b_agent-latin-rules-ex")),
    ("ReAct · Sara", "Loop3", "GPT-5", False, sara("gpt5_agent-period-ex")),
    ("ReAct · Sara", "Loop4", "Qwen3 8B", False, sara("qwen8b_agent-period-write")),
    ("ReAct · Sara", "Loop4", "Qwen3 14B", False, sara("qwen14b_agent-period-write")),
    ("ReAct · Sara", "Loop5", "Qwen3 8B", False, loop("Loop5", "Qwen3 8B")),
    ("ReAct · Sara", "Loop5", "GPT-5", False, loop("Loop5", "GPT-5")),
    ("ReAct · Sara", "Loop6", "Qwen3 8B", False, loop("Loop6", "Qwen3 8B")),
    ("ReAct · Sara", "Loop6", "GPT-5", False, loop("Loop6", "GPT-5")),
    ("Fluxo fixo", "Workflow século (Sara)", "Qwen3 8B", False, sara("qwen8b_workflow-centuries")),
    ("Fluxo fixo", "V3 local (Ollama)", "Qwen3 8B", False,
     pontos([x["recall"] * 100 for x in v3], [x["final"] for x in v3])),
]
for versao, rot in (("Loop6-FW", "Loop6 Fireworks"), ("V2", "V2"), ("V2.1", "V2.1"), ("V2.2", "V2.2")):
    fam = "ReAct · Fireworks" if versao == "Loop6-FW" else "Controlador · Fireworks"
    for modelo in ("8B", "14B"):
        for th in ("ligado", "desligado"):
            d = de_runs(fw(versao, modelo, th))
            if d:
                LIN.append((fam, rot, f"Qwen3 {modelo}", th == "desligado", d))

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 8.8), sharey=True, layout="constrained",
                             gridspec_kw={"width_ratios": [1.35, 1]})
ys = list(range(len(LIN)))
for y, (fam, rot, modelo, deslig, d) in zip(ys, LIN):
    cor, mk = MODELO[modelo]
    face = "white" if deslig else cor
    for ax, chave, idx in ((a1, "rec", 0), (a2, "fin", 1)):
        med, lo, hi = d[chave]
        ax.plot([lo, hi], [y, y], color=cor, linewidth=1.6, alpha=0.55, solid_capstyle="round")
        if d["pontos"]:
            ax.scatter(d["pontos"][idx], [y] * d["n"], s=10, color=cor, alpha=0.45, linewidths=0, zorder=3)
        ax.scatter([med], [y], s=46, marker=mk, facecolor=face, edgecolor=cor, linewidth=1.4, zorder=4)
    a1.text(99, y, f"n={d['n']}", va="center", ha="right", fontsize=7, color="#555555")
rotulos = [f"{rot} · {m.replace('Qwen3 ', '')}{' (thinking off)' if dl else ''}" for _, rot, m, dl, _ in LIN]
a1.set_yticks(ys, rotulos, fontsize=7.6)
a1.set_ylim(len(LIN) - 0.4, -0.6)
fams = [f for f, *_ in LIN]
for i in range(1, len(fams)):
    if fams[i] != fams[i - 1]:
        for ax in (a1, a2):
            ax.axhline(i - 0.5, color="#333333", linewidth=0.7)
inicio = {}
for i, f in enumerate(fams):
    inicio.setdefault(f, []).append(i)
for f, idx in inicio.items():
    curto = {"Fluxo fixo": "Fixo", "ReAct · Fireworks": "ReAct · FW", "Controlador · Fireworks": "Controlador · FW"}
    a2.text(8.6, st.mean(idx), curto.get(f, f), rotation=270, va="center", ha="left", fontsize=7.6, color="#333333", clip_on=False)
for ax in (a1, a2):
    ax.grid(axis="y", visible=False)
a1.axvline(47, color=OI["cinza"], linestyle="--", linewidth=1)
a1.text(48, 1, "motor determinístico\nsem agente (47%)", fontsize=7, color="#444444", va="center")
a2.axvline(4, color=OI["cinza"], linestyle="--", linewidth=1)
a1.set_xlim(0, 100)
a2.set_xlim(-0.3, 8.3)
a1.set_xlabel("Recall exato das etapas (%)")
a2.set_xlabel("Formas finais corretas (de 8)")
a1.set_title("A  Etapas que coincidem com a referência", loc="left")
a2.set_title("B  Forma final correta", loc="left")
h = [Line2D([], [], marker=MODELO[m][1], color=MODELO[m][0], linestyle="", markersize=6, label=m) for m in MODELO]
h += [Line2D([], [], marker="o", markerfacecolor="white", markeredgecolor="#333333", linestyle="", markersize=6,
             label="vazado = thinking desligado"),
      Line2D([], [], color="#888888", linewidth=1.6, alpha=0.6, label="linha = mínimo–máximo")]
fig.legend(handles=h, loc="outside lower center", ncol=3, fontsize=7.6)
salvar(fig, "fig2_desempenho_por_arquitetura",
       "Recall exato e formas finais corretas de todas as arquiteturas e modelos no conjunto dev de 8 palavras.",
       ["qwen14/projeto_093a6d8/runs/comparison_dev.md", "work/analise-v22/remote-summaries.json",
        "runs/agent/qwen8b_boost_v3_writer/*/dev_evaluation*.json", "*/execucoes/*/runs/**/dev_*evaluation.json"],
       ["média (marcador), mínimo–máximo (linha) e corridas individuais (pontos pequenos) quando disponíveis",
        "comparison_dev.md só traz média e faixa: sem pontos individuais nessas linhas",
        "excluídas: 20261221_003439 (HTTP 404) e corridas sem avaliação"])


# ---------------------------------------------------------------- Figura 3: espaco de decisao do modelo
def decisao(run_stamp):
    r = next(x for x in DADOS["fireworks"] if x["stamp"] == run_stamp)
    t = r["trilhas"]
    n = len(t)
    return {"livre": 0, "escolha": sum(x["com_escolha"] for x in t) / n,
            "forcado": sum(x["forcados"] for x in t) / n,
            "controle": sum(x["turns"] - x["turnos_regra"] for x in t) / n}


BARRAS = [  # chamadas por palavra; Loop6 e V2: todas as chamadas sao decisoes livres do modelo
    ("Loop6 FW\n8B", {"livre": 213 / 8, "escolha": 0, "forcado": 0, "controle": 0}),
    ("Loop6 FW\n14B", {"livre": 93 / 8, "escolha": 0, "forcado": 0, "controle": 0}),
    ("V2\n8B", {"livre": 320 / 8, "escolha": 0, "forcado": 0, "controle": 0}),
    ("V2\n14B", {"livre": 266 / 8, "escolha": 0, "forcado": 0, "controle": 0}),
    ("V2.1\n8B", decisao("20261221_010256")),
    ("V2.1\n14B", decisao("20261221_010321")),
    ("V2.2\n8B", decisao("20261221_012748")),
    ("V2.2\n14B", decisao("20261221_012817")),
]
CATS = [("livre", "Livre: qualquer ferramenta ou regra", OI["laranja"], None),
        ("escolha", "Escolha entre ≥2 regras pré-filtradas", OI["celeste"], "//"),
        ("forcado", "Forçado: 1 única regra oferecida", OI["azul"], None),
        ("controle", "Latina, encerramento e recuperação", OI["cinza"], "..")]
fig, ax = plt.subplots(figsize=(7.4, 3.8), layout="constrained")
for i, (rot, d) in enumerate(BARRAS):
    base = 0
    for k, lab, cor, hatch in CATS:
        v = d[k]
        if v:
            ax.bar(i, v, bottom=base, color=cor, hatch=hatch, edgecolor="white", linewidth=1.5, width=0.7)
            if v >= 2.5:
                ax.text(i, base + v / 2, f"{v:.1f}", ha="center", va="center", fontsize=7.5,
                        color="white" if k in ("forcado", "controle") else "#111111")
        base += v
    ax.text(i, base + 0.6, f"{base:.1f}", ha="center", fontsize=8, fontweight="bold")
ax.set_xticks(range(len(BARRAS)), [b[0] for b in BARRAS], fontsize=8)
ax.set_ylabel("Chamadas ao modelo por palavra")
ax.set_ylim(0, 46)
ax.grid(axis="x", visible=False)
ax.legend(handles=[Patch(facecolor=c, hatch=h, edgecolor="white", label=l) for _, l, c, h in CATS],
          loc="upper right", fontsize=7.6)
ax.set_title("Chamadas por palavra e quantas são decisão real do modelo (thinking ligado, lote de 8)", loc="left")
salvar(fig, "fig3_espaco_de_decisao",
       "Chamadas ao modelo por palavra e quantas delas oferecem escolha real, na linhagem Fireworks.",
       ["fireworks/execucoes (213 e 93 chamadas, registradas na sessão Codex)", "V2fireworks/execucoes/*/status.json (api_calls)",
        "V21Fireworks e V22Fireworks: dev_attempts.jsonl (trace[].pending_rule_ids)"],
       ["Loop6 e V2: chamadas HTTP por palavra, incluindo retries; todas tratadas como decisões livres",
        "V2.1/V2.2: média por palavra da última tentativa; forçado = turno com exatamente 1 regra pendente"])

# ---------------------------------------------------------------- Figura 4: como as palavras terminam
TERM = [  # (rotulo, submit sem checagem, submit com checagem, parcial turnos, parcial invalidas, sem previsao)
    ("Loop6 FW · 8B on", 8, 0, 0, 0, 0), ("Loop6 FW · 14B on", 8, 0, 0, 0, 0),
    ("Loop6 FW · 8B off", 0, 0, 7, 0, 1), ("Loop6 FW · 14B off", 2, 0, 5, 0, 1),
]
for stamp, rot in (("20261221_001520", "V2 · 8B on"), ("20261221_001809", "V2 · 14B on"),
                   ("20261221_001619", "V2 · 8B off"), ("20261221_001831", "V2 · 14B off"),
                   ("20261221_010256", "V2.1 · 8B on"), ("20261221_010321", "V2.1 · 14B on"),
                   ("20261221_010347", "V2.1 · 8B off"), ("20261221_011904", "V2.1 · 14B off"),
                   ("20261221_012748", "V2.2 · 8B on"), ("20261221_012817", "V2.2 · 14B on"),
                   ("20261221_013350", "V2.2 · 8B off"), ("20261221_012845", "V2.2 · 14B off")):
    t = next(x for x in DADOS["fireworks"] if x["stamp"] == stamp)["trilhas"]
    f = [x["finish"] for x in t]
    outros = 8 - f.count("submitted") - f.count("partial_max_turns") - f.count("partial_invalid_actions")
    TERM.append((rot, 0, f.count("submitted"), f.count("partial_max_turns"), f.count("partial_invalid_actions"), outros))
CT = [("submit aceito sem checar cobertura", OI["amarelo"], "xx"), ("submit após os 12 períodos", OI["verde"], None),
      ("parcial: limite de turnos", OI["laranja"], None), ("parcial: 3 ações inválidas", OI["vermelhao"], "//"),
      ("sem previsão", OI["cinza"], "..")]
fig, ax = plt.subplots(figsize=(7.4, 4.8), layout="constrained")
for i, row in enumerate(TERM):
    base = 0
    for v, (lab, cor, hatch) in zip(row[1:], CT):
        if v:
            ax.barh(i, v, left=base, color=cor, hatch=hatch, edgecolor="white", linewidth=1.2, height=0.72)
            ax.text(base + v / 2, i, str(v), ha="center", va="center", fontsize=7.5,
                    color="white" if cor in (OI["vermelhao"], OI["cinza"]) else "#111111",
                    bbox=dict(boxstyle="round,pad=0.12", facecolor=cor, edgecolor="none") if hatch else None)
        base += v
ax.set_yticks(range(len(TERM)), [r[0] for r in TERM], fontsize=8)
ax.invert_yaxis()
for y in (3.5, 7.5, 11.5):
    ax.axhline(y, color="#333333", linewidth=0.7)
ax.set_xlim(0, 8)
ax.set_xlabel("Palavras (de 8)")
ax.grid(axis="y", visible=False)
fig.legend(handles=[Patch(facecolor=c, hatch=h, edgecolor="white", label=l) for l, c, h in CT],
           loc="outside lower center", ncol=3, fontsize=7.6)
ax.set_title("Como cada palavra terminou (uma corrida por configuração; on/off = thinking)", loc="left")
salvar(fig, "fig4_terminacao",
       "Motivo de término de cada palavra nas corridas de 8 palavras da linhagem Fireworks.",
       ["fireworks/execucoes/*/runs/**/*.json* (campo finish)", "V2*/execucoes/*/runs/*/dev_attempts.jsonl (campo finish)"],
       ["última tentativa de cada palavra",
        "V2.1 8B off: primeira de três corridas; V2.2 off: primeira de duas corridas idênticas"])

# ---------------------------------------------------------------- Figura 5: variabilidade entre repeticoes
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 3.6), layout="constrained", gridspec_kw={"width_ratios": [1, 1.25]})
pil = [r for r in DADOS["fireworks"] if r.get("palavras") and [p["w"] for p in r["palavras"]] == ["bonitate", "pugnos"]
       and r["stamp"] not in EXCLUIR and r.get("entries_scored")]
pos = {"V2": 0, "V2.1": 1, "V2.2": 2}
for modelo, dx in (("8B", -0.13), ("14B", 0.13)):
    cor, mk = MODELO[f"Qwen3 {modelo}"]
    for v in pos:
        vals = sorted(r["exact_recall"] * 100 for r in pil if r["versao"] == v and r["modelo"] == modelo)
        for k, val in enumerate(vals):
            a1.scatter(pos[v] + dx + (k - (len(vals) - 1) / 2) * 0.05, val, marker=mk, s=34, color=cor,
                       edgecolor="white", linewidth=0.6, zorder=3)
        if vals:
            a1.plot([pos[v] + dx - 0.09, pos[v] + dx + 0.09], [st.mean(vals)] * 2, color=cor, linewidth=2)
a1.set_xticks(range(3), list(pos))
a1.set_ylim(0, 100)
a1.set_ylabel("Recall exato (%)")
a1.grid(axis="x", visible=False)
a1.set_title("A  Piloto bonitate + pugnos, thinking on", loc="left")
a1.legend(handles=[Line2D([], [], marker=MODELO[m][1], color=MODELO[m][0], linestyle="", label=m)
                   for m in ("Qwen3 8B", "Qwen3 14B")] +
          [Line2D([], [], color="#555555", linewidth=2, label="traço = média")], fontsize=7.4, loc="upper left")
GR = [("Loop5 Sara · 8B", [x["recall"] * 100 for x in DADOS["loop56"] if x["loop"] == "Loop5" and x["modelo"] == "Qwen3 8B"], "Qwen3 8B"),
      ("Loop6 Sara · 8B", [x["recall"] * 100 for x in DADOS["loop56"] if x["loop"] == "Loop6" and x["modelo"] == "Qwen3 8B"], "Qwen3 8B"),
      ("V3 local · 8B", [x["recall"] * 100 for x in DADOS["v3"]], "Qwen3 8B"),
      ("V2.1 · 8B off", [r["exact_recall"] * 100 for r in fw("V2.1", "8B", "desligado")], "Qwen3 8B"),
      ("V2.2 · 8B off", [r["exact_recall"] * 100 for r in fw("V2.2", "8B", "desligado")], "Qwen3 8B"),
      ("V2.2 · 14B off", [r["exact_recall"] * 100 for r in fw("V2.2", "14B", "desligado")], "Qwen3 14B")]
for i, (rot, vals, m) in enumerate(GR):
    cor, mk = MODELO[m]
    vals = sorted(vals)
    for k, val in enumerate(vals):
        a2.scatter(val, i + (k - (len(vals) - 1) / 2) * 0.09, marker=mk, s=30, facecolor="white" if "off" in rot else cor,
                   edgecolor=cor, linewidth=1.2, zorder=3)
    a2.text(66, i, f"n={len(vals)}", va="center", fontsize=7, color="#555555")
a2.set_yticks(range(len(GR)), [g[0] for g in GR], fontsize=7.8)
a2.invert_yaxis()
a2.set_xlim(0, 70)
a2.set_xlabel("Recall exato (%)")
a2.grid(axis="y", visible=False)
a2.set_title("B  Repetições do lote de 8 palavras", loc="left")
salvar(fig, "fig5_variabilidade",
       "Recall de cada repetição com a mesma configuração e as mesmas palavras.",
       ["V2*/execucoes/*_2palavras (bonitate, pugnos)", "work/analise-v22/remote-summaries.json",
        "runs/agent/qwen8b_boost_v3_writer/*/dev_evaluation*.json", "V21Fireworks e V22Fireworks *_8palavras"],
       ["cada ponto é uma corrida; pontos iguais deslocados só para ficarem visíveis",
        "excluída: 20261221_012711 (piloto 14B incompleto)"])

# ---------------------------------------------------------------- Figura 6: juiz LLM por etapa
J = DADOS["juiz"]


def mod(c):
    return "GPT-5" if c.startswith("gpt5") else "Qwen3 14B" if c.startswith("qwen14b") else "Qwen3 8B"


ordem = sorted(J, key=lambda j: (["Qwen3 8B", "Qwen3 14B", "GPT-5"].index(mod(j["config"])), j["pct"]))
fig, ax = plt.subplots(figsize=(7.4, 3.9), layout="constrained")
for i, j in enumerate(ordem):
    ax.barh(i, j["pct"], color=MODELO[mod(j["config"])][0], height=0.66, edgecolor="white")
    ax.text(j["pct"] + 1, i, f"{j['pct']}%  ({j['certas']}/{j['etapas']})", va="center", fontsize=7.4)
ax.set_yticks(range(len(ordem)), [j["variacao"] for j in ordem], fontsize=7.8)
ax.set_xlim(0, 112)
ax.set_xlabel("Etapas totalmente corretas segundo o juiz (% das etapas com mudança)")
ax.grid(axis="y", visible=False)
ax.legend(handles=[Patch(color=MODELO[m][0], label=m) for m in ("Qwen3 8B", "Qwen3 14B", "GPT-5")],
          loc="lower right", fontsize=7.6)
ax.set_title("Qualidade das etapas julgada por LLM (Loop1–Loop4, workflow, baseline GPT-5)", loc="left")
salvar(fig, "fig6_juiz_llm",
       "Percentual de etapas julgadas totalmente corretas (mudança, condições e aplicação) por configuração.",
       ["qwen14/projeto_093a6d8/runs/judge_dev.md"],
       ["coluna '3. and applied right' do relatório do juiz; sem recálculo"])

(OUT / "figuras_manifesto.json").write_text(json.dumps(manifesto, ensure_ascii=False, indent=1), encoding="utf-8")
print("figuras:", [m["figura"] for m in manifesto])
