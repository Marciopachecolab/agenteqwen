"""Auditoria offline da V2.1: motor preservado e integridade das fontes V2."""

import argparse
import datetime
import hashlib
import json
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT))


def signatures():
    paths = [PROJECT / "src/rule_engine.py", PROJECT / "src/tools/rules.csv", PROJECT / "controlado.py"]
    return {str(path.relative_to(PROJECT)): hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}


def main():
    from src.rule_engine import derive
    from src.evaluation import step_similarity
    from src.tools.latin import latin_form
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--saida", type=Path)
    args = parser.parse_args()
    entries = json.loads((PROJECT / "data/dataset/phonetics/dev.json").read_text(encoding="utf-8"))
    results = []
    for entry in entries:
        readings = latin_form(entry["etymon"])
        scenarios = [("tool_first", None), ("reference_start_diagnostic_only", entry["latin_form"])]
        items = []
        for name, initial in scenarios:
            answer = derive(entry["etymon"], initial)
            items.append({"scenario": name, "prediction": answer,
                          "final_correct": step_similarity(answer["final_form"], entry["final_form"]) == 1.0})
        results.append({"id": entry["id"], "etymon": entry["etymon"], "expected": entry["final_form"],
                        "readings": readings, "scenarios": items})
    output = {"variant": "V2.1Fireworks", "scope": "8 palavras usadas no ajuste; nao e validacao independente",
              "signatures": signatures(), "entries": results,
              "first_reading_correct": sum(row["scenarios"][0]["final_correct"] for row in results),
              "reference_start_correct": sum(row["scenarios"][1]["final_correct"] for row in results),
              "requested": len(entries), "api_calls": 0}
    baseline = json.loads((PROJECT / "referencia_v2.json").read_text(encoding="utf-8"))
    changed_v2 = [name for name, digest in baseline["files"].items()
                  if not (PROJECT.parent / name).is_file() or hashlib.sha256((PROJECT.parent / name).read_bytes()).hexdigest() != digest]
    output["v2_preservation"] = {"checked": len(baseline["files"]), "changed": changed_v2}
    if changed_v2:
        raise RuntimeError("Fonte V2 alterada: " + ", ".join(changed_v2))
    original_manifest = PROJECT.parent / "fireworks/controlado_v1/referencias.json"
    if original_manifest.is_file():
        original = json.loads(original_manifest.read_text(encoding="utf-8"))
        changed = [name for name, digest in original["files"].items()
                   if not (PROJECT.parent / name).is_file() or hashlib.sha256((PROJECT.parent / name).read_bytes()).hexdigest() != digest]
        output["original_references"] = {"checked": len(original["files"]), "changed": changed}
        if changed:
            raise RuntimeError("Referencia original alterada: " + ", ".join(changed))
    folder = args.saida or PROJECT / "auditorias" / datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "resultado.json").write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# V2.1Fireworks: auditoria offline", "", output["scope"], "",
             "| Etimo | Motor V2, primeira leitura | Referencia | Corresponde |", "| --- | --- | --- | --- |"]
    for row in results:
        scenario = row["scenarios"][0]
        lines.append(f"| {row['etymon']} | `{scenario['prediction']['final_form']}` | `{row['expected']}` | {scenario['final_correct']} |")
    lines += ["", f"Primeira leitura: {output['first_reading_correct']}/{len(entries)}.",
              f"Inicio da referencia (somente diagnostico): {output['reference_start_correct']}/{len(entries)}.",
              "Nenhuma chamada a API. Acerto final nao comprova todas as etapas ou datas."]
    (folder / "resultado.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Auditoria V2.1: {output['first_reading_correct']}/{len(entries)} com primeira leitura; {output['reference_start_correct']}/{len(entries)} com inicio da referencia.")
    print(f"Sem API. Resultados: {folder}")


if __name__ == "__main__":
    main()
