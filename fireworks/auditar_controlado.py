"""Auditoria local de leituras latinas, motor e integridade das quatro referências. Sem API."""

import argparse
import datetime
import hashlib
import json
from pathlib import Path
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "qwen14/projeto_093a6d8"
BASE = ROOT / "fireworks/controlado_v1"
REFERENCES = (
    "20261220_225243_962682_qwen3_8b_fireworks_thinking_ligado_8palavras",
    "20261220_230001_655739_qwen3_14b_fireworks_thinking_ligado_8palavras",
    "20261220_230901_736794_qwen3_8b_fireworks_thinking_desligado_8palavras",
    "20261220_230216_412922_qwen3_14b_fireworks_thinking_desligado_8palavras",
)


def signature(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def references():
    manifest = BASE / "referencias.json"
    if manifest.exists():
        saved = json.loads(manifest.read_text(encoding="utf-8"))
        changed = [name for name, digest in saved["files"].items()
                   if not (ROOT / name).is_file() or signature(ROOT / name) != digest]
        if changed:
            raise RuntimeError("Referencias modificadas/ausentes: " + ", ".join(changed))
        return saved
    paths = [ROOT / "executar_qwen_fireworks.py", ROOT / "fireworks/executar_loop.py"]
    for name in REFERENCES:
        folder = ROOT / "fireworks/execucoes" / name
        if not folder.is_dir():
            raise RuntimeError(f"Referencia ausente: {folder}")
        paths.extend(p for p in folder.rglob("*") if p.is_file())
    paths.extend(PROJECT / name for name in ["src/agent.py", "src/run.py", "src/tools/derivation.py", "src/tools/latin.py", "src/rule_engine.py", "src/tools/rules.csv"])
    saved = {"created_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
             "files": {str(path.relative_to(ROOT)): signature(path) for path in paths},
             "note": "Manifesto de integridade; fontes e execucoes originais nao foram alteradas."}
    BASE.mkdir(parents=True, exist_ok=True)
    with manifest.open("x", encoding="utf-8") as stream:
        json.dump(saved, stream, ensure_ascii=False, indent=2)
    return saved


def audit():
    sys.path.insert(0, str(PROJECT))
    from src.tools.latin import latin_form
    from src.rule_engine import derive
    from src.evaluation import step_similarity
    entries = json.loads((PROJECT / "data/dataset/phonetics/dev.json").read_text(encoding="utf-8"))
    results = []
    for entry in entries:
        readings = latin_form(entry["etymon"])
        scenarios = [("jury_start_diagnostic_only", entry["latin_form"])]
        scenarios.extend((f"tool_reading_{i}", r["latin_form"]) for i, r in enumerate(readings))
        comparisons = []
        for label, latin in scenarios:
            try:
                answer = derive(entry["etymon"], latin)
                comparisons.append({"scenario": label, "latin_form": latin, "final_form": answer["final_form"],
                                    "steps": len(answer["steps"]),
                                    "final_matches_reference": step_similarity(answer["final_form"], entry["final_form"]) == 1.0})
            except Exception as exc:
                comparisons.append({"scenario": label, "error": str(exc)})
        results.append({"id": entry["id"], "etymon": entry["etymon"], "jury_latin": entry["latin_form"],
                        "jury_final": entry["final_form"], "readings": readings,
                        "exact_jury_latin_available": any(unicodedata.normalize("NFC", r["latin_form"]) == unicodedata.normalize("NFC", entry["latin_form"]) for r in readings),
                        "engine_scenarios": comparisons})
    folder = BASE / "auditorias" / datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    folder.mkdir(parents=True)
    (folder / "latin_motor.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# Auditoria offline: latim e motor", "", "Gabarito usado somente neste diagnostico, nunca enviado ao agente controlado.", "",
             "A disponibilidade exata inclui quantidades e diacriticos; divergencia nao prova erro linguistico.", "",
             "| Etimo | Leituras | Inicio do juri disponivel exatamente | Motor acerta final partindo do juri |",
             "| --- | ---: | --- | --- |"]
    for row in results:
        diagnostic = row["engine_scenarios"][0]
        lines.append(f"| {row['etymon']} | {len(row['readings'])} | {row['exact_jury_latin_available']} | {diagnostic.get('final_matches_reference', 'erro')} |")
    (folder / "latin_motor.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Auditoria sem API: {folder}")
    print("Inicios de referencia exatamente disponiveis:", sum(r["exact_jury_latin_available"] for r in results), "/", len(results))
    print("Motor com inicio do juri, finais corretos:", sum(r["engine_scenarios"][0].get("final_matches_reference", False) for r in results), "/", len(results))
    return folder


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verificar-referencias", action="store_true")
    args = parser.parse_args()
    try:
        saved = references()
        print(f"Referencias preservadas: {len(saved['files'])} arquivos.")
        if not args.verificar_referencias:
            audit()
    except (RuntimeError, OSError, ValueError) as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        sys.exit(1)
