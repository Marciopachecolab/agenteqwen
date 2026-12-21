"""Auditoria offline: controlador real, escolhas simuladas e fontes preservadas."""

import argparse
import contextlib
import hashlib
import io
import json
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT))
sys.path.insert(1, str(PROJECT.parent))

from V22Fireworks.controlado import Controller
from src.evaluation import step_similarity


class ScriptedCaller:
    def __init__(self, last=False):
        self.last = last

    def ask(self, messages, tools, *unused):
        fn = tools[0]["function"]
        name = fn["name"]
        args = {}
        if name == "choose_latin":
            args = {"index": 0, "explanation": "Primeira leitura, fixture offline."}
        elif name == "apply_rule":
            choices = fn["parameters"]["properties"]["rule_id"]["enum"]
            args = {"rule_id": choices[-1 if self.last else 0], "explanation": "Escolha simulada, nao e resposta de um modelo."}
        return {"tool_calls": [{"name": name, "arguments": json.dumps(args)}], "finish_reason": "tool_calls"}


def check_sources():
    manifest = json.loads((PROJECT / "referencia_v21.json").read_text(encoding="utf-8"))
    changed = [name for name, digest in manifest["files"].items()
               if hashlib.sha256((PROJECT.parent / name).read_bytes()).hexdigest() != digest]
    if changed:
        raise RuntimeError("Fontes V2.1 alteradas: " + ", ".join(changed))
    motor_changes = []
    for path in (PROJECT / "src").rglob("*"):
        if path.is_file() and path.suffix in (".py", ".csv"):
            if path.read_bytes() != (PROJECT.parent / "V21Fireworks" / path.relative_to(PROJECT)).read_bytes():
                motor_changes.append(str(path.relative_to(PROJECT)))
    if motor_changes:
        raise RuntimeError("Motor/ferramentas/catalogo alterados: " + ", ".join(motor_changes))
    return {"checked_v21_files": len(manifest["files"]), "changed": changed,
            "motor_tools_catalog_byte_identical": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--saida", type=Path, default=PROJECT / "auditorias/validacao_v22")
    args = parser.parse_args()
    preservation = check_sources()
    entries = json.loads((PROJECT / "data/dataset/phonetics/dev.json").read_text(encoding="utf-8"))
    output = {"variant": "V2.2Fireworks", "api_calls": 0, "preservation": preservation,
              "scope": "Escolhas simuladas; oito palavras de calibracao; nao mede Qwen nem validacao independente.",
              "scenarios": []}
    for last in (False, True):
        scenario = {"selection": "last_ready" if last else "first_ready", "words": []}
        for entry in entries:
            # The inference path receives no Latin/final/step reference.
            inference = {key: entry[key] for key in ("id", "etymon", "text_form")}
            controller = Controller(inference, {"max_turns": 40}, ScriptedCaller(last))
            with contextlib.redirect_stdout(io.StringIO()):
                controller.run()
            record = controller.result()
            record.update(etymon=entry["etymon"], expected=entry["final_form"],
                          final_correct=bool(record["prediction"]) and
                          step_similarity(record["prediction"]["final_form"], entry["final_form"]) == 1)
            scenario["words"].append(record)
        scenario["completed"] = sum(r["finish"] == "submitted" for r in scenario["words"])
        scenario["final_correct"] = sum(r["final_correct"] for r in scenario["words"])
        output["scenarios"].append(scenario)
    output["additional_structural_tests"] = []
    for word in ("caballum", "manu", "plenum", "punctum", "feminam", "adjutare", "manducare", "spina", "murum"):
        controller = Controller({"id": word, "etymon": word, "text_form": ""}, {"max_turns": 40}, ScriptedCaller())
        with contextlib.redirect_stdout(io.StringIO()):
            controller.run()
        output["additional_structural_tests"].append({"etymon": word, "finish": controller.finish,
                                                     "turns": controller.turns, "phonetic_accuracy_evaluated": False})
    args.saida.mkdir(parents=True, exist_ok=True)
    (args.saida / "resultado.json").write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# V2.2: auditoria do controlador", "", output["scope"], "",
             "| Etimo | Primeira candidata | Acerto | Ultima candidata | Acerto |", "| --- | --- | --- | --- | --- |"]
    for first, last in zip(output["scenarios"][0]["words"], output["scenarios"][1]["words"]):
        a, b = first["prediction"] or {}, last["prediction"] or {}
        lines.append(f"| {first['etymon']} | `{a.get('final_form')}` | {first['final_correct']} | `{b.get('final_form')}` | {last['final_correct']} |")
    for scenario in output["scenarios"]:
        lines += ["", f"{scenario['selection']}: {scenario['completed']}/8 concluidas; {scenario['final_correct']}/8 formas finais corretas."]
    lines += ["", "Nove etimos adicionais verificam somente fluxo e limite de turnos, sem atestar acerto fonetico.",
              "O motor e o catalogo nao foram corrigidos nesta variante. Acerto final nao comprova etapas, datas ou explicacoes historicas.",
              "Nenhuma chamada a API; escolhas alternativas e leituras latinas dos modelos reais podem produzir outros resultados."]
    (args.saida / "resultado.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"api_calls": 0, "preservation": preservation,
                      "scenarios": [{k: v for k, v in s.items() if k != "words"} for s in output["scenarios"]],
                      "additional_structural_completed": sum(r["finish"] == "submitted" for r in output["additional_structural_tests"]),
                      "output": str(args.saida)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
