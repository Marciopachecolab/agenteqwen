"""Consolida, em modo somente leitura, os dados de todas as arquiteturas avaliadas no conjunto dev.

Fontes:
  - qwen14/projeto_093a6d8/runs/comparison_dev.md   (baselines, Loop1-Loop4, workflow; media e min-max)
  - qwen14/projeto_093a6d8/runs/judge_dev.md        (LLM-as-a-judge sobre as etapas, Loop1-Loop4)
  - work/analise-v22/remote-summaries.json          (Loop5/Loop6 do repositorio de Sara, commit d283c75)
  - runs/agent/qwen8b_boost_v3_writer/*             (V3 local: pipeline fixo por seculo)
  - fireworks/, V2fireworks/, V21Fireworks/, V22Fireworks/  (linhagem Fireworks)

Uso: python consolidar_dados.py <raiz do repositorio> <saida.json> <runs.json da coleta Fireworks>
"""
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
SARA = ROOT / "qwen14/projeto_093a6d8/runs"


def faixa(texto):
    """'2.0/8 (0–3)' ou '0.25 (0.18–0.34)' -> (media, min, max)."""
    m = re.match(r"\s*([\d.]+)(?:/8)?\s*(?:\(([\d.]+)[–-]([\d.]+)\))?", texto)
    if not m:
        return None
    med = float(m.group(1))
    lo = float(m.group(2)) if m.group(2) else med
    hi = float(m.group(3)) if m.group(3) else med
    return med, lo, hi


def tabela_md(path):
    linhas = [l for l in path.read_text(encoding="utf-8").splitlines() if l.startswith("|")]
    cab = [c.strip() for c in linhas[0].strip("|").split("|")]
    return [dict(zip(cab, [c.strip() for c in l.strip("|").split("|")])) for l in linhas[2:]]


sara = []
for row in tabela_md(SARA / "comparison_dev.md"):
    sara.append({"config": row["config"], "runs": int(row["runs"]),
                 "latin": faixa(row["Latin form"]), "final": faixa(row["final form"]),
                 "recall": faixa(row["recall"]), "precision": faixa(row["precision"])})

juiz = []
for row in tabela_md(SARA / "judge_dev.md"):
    m = re.search(r"\*\*(\d+) \((\d+)%\)\*\*", row["3. and applied right (= fully right)"])
    juiz.append({"variacao": row["variation"], "config": row["config"], "runs": int(row["runs"]),
                 "etapas": int(row["steps with a change"]), "certas": int(m.group(1)), "pct": int(m.group(2))})

remoto = json.loads((ROOT / "work/analise-v22/remote-summaries.json").read_text(encoding="utf-8"))
loop56 = []
for item in remoto:
    s = item.get("summary", item)
    p = item["path"]
    loop56.append({"loop": "Loop5" if "/loop5/" in p else "Loop6", "modelo": "GPT-5" if "gpt5" in p else "Qwen3 8B",
                   "final": s["final_form_correct"], "recall": s["exact_recall"], "precision": s["exact_precision"],
                   "arquivo": p})

v3 = []
for f in sorted(glob.glob(str(ROOT / "runs/agent/qwen8b_boost_v3_writer/*/dev_evaluation*.json"))):
    s = json.loads(Path(f).read_text(encoding="utf-8"))["summary"]
    v3.append({"arquivo": str(Path(f).relative_to(ROOT)).replace("\\", "/"), "final": s["final_form_correct"],
               "recall": s["exact_recall"], "precision": s["exact_precision"]})


def estados_loop6(run_dir):
    """Lancador original: o motivo de termino esta nas previsoes do Loop6."""
    out = {}
    for f in run_dir.rglob("dev_predictions.json"):
        data = json.loads(f.read_text(encoding="utf-8"))
        itens = data if isinstance(data, list) else data.get("predictions", data.get("entries", []))
        for e in itens:
            if isinstance(e, dict) and "id" in e:
                out[e["id"]] = e.get("finish") or (e.get("prediction") or {}).get("finish") or "desconhecido"
    return out


def trilhas(run_dir):
    """V2+: ultima tentativa por palavra, com contagem de turnos com escolha real."""
    f = next(run_dir.rglob("dev_attempts.jsonl"), None)
    if f is None:
        return None
    ultimas = {}
    for linha in f.read_text(encoding="utf-8").splitlines():
        a = json.loads(linha)
        ultimas[a["id"]] = a
    palavras = []
    for a in ultimas.values():
        trace = a.get("trace") or []
        regras = [t for t in trace if t.get("category") == "rule_calls"]
        palavras.append({
            "id": a["id"], "finish": a.get("finish"), "turns": a.get("turns"),
            "turnos_regra": len(regras),
            "forcados": sum(1 for t in regras if len(t.get("pending_rule_ids") or []) == 1),
            "com_escolha": sum(1 for t in regras if len(t.get("pending_rule_ids") or []) > 1),
            "adiamentos": len(a.get("historical_decisions") or []),
            "invalidas": (a.get("counters") or {}).get("invalid_actions", 0),
        })
    return palavras


runs = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
pastas = {"Loop6-FW": "fireworks", "V2": "V2fireworks", "V2.1": "V21Fireworks", "V2.2": "V22Fireworks"}
for r in runs:
    rd = next((ROOT / pastas[r["versao"]] / "execucoes").glob(r["stamp"] + "_*"))
    r["pasta"] = str(rd.relative_to(ROOT)).replace("\\", "/")
    if r["versao"] == "Loop6-FW":
        r["termino"] = estados_loop6(rd)
    else:
        r["trilhas"] = trilhas(rd)

OUT.write_text(json.dumps({"sara": sara, "juiz": juiz, "loop56": loop56, "v3": v3, "fireworks": runs},
                          ensure_ascii=False, indent=1), encoding="utf-8")
print("sara", len(sara), "juiz", len(juiz), "loop56", len(loop56), "v3", len(v3), "fireworks", len(runs))
