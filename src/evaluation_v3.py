"""V3 evaluation: score the submitted final form, not the last intermediate step."""

import json
from pathlib import Path

from . import evaluation as original


def score_entry(pred: dict, gold: dict) -> dict:
    """Score an entry using the existing metrics and the actual V3 final form."""
    result = original.score_entry(pred, gold)
    chain = result["transformations"]
    predicted_final = pred.get("final_form") or ""
    reference_final = gold.get("final_form") or ""
    final_score = (
        original.step_similarity(predicted_final, reference_final)
        if predicted_final and reference_final else 0.0
    )
    base = max(0.0, round(chain["base_score"] + 0.15 * (final_score - chain["final_form"]), 4))
    penalty = 0.0
    if gold.get("steps"):
        forms = [step.get("form", "") for step in pred.get("steps", [])]
        if any(not original._has_brackets(form) for form in forms):
            penalty += 0.10
        if any(original._detect_ipa(original._strip_brackets(form)) for form in forms):
            penalty += 0.30
    chain["final_form"] = final_score
    chain["base_score"] = base
    chain["score"] = max(0.0, round(base - penalty, 4))
    return result


def evaluate_files(gold_path: str | Path, pred_path: str | Path) -> dict:
    """Evaluate V3 predictions and write the usual report beside them."""
    gold_path, pred_path = Path(gold_path), Path(pred_path)
    gold = original.load_entries(gold_path)
    predictions = original.load_entries(pred_path)
    results = [score_entry(predictions[key], gold[key]) for key in gold if key in predictions]
    if not results:
        raise ValueError("no prediction matches a gold id")
    split = pred_path.name.split("_")[0] if "_" in pred_path.name else gold_path.stem
    number = original.run_number(pred_path)
    config_path = pred_path.parent / "config.json"
    run = json.loads(config_path.read_text(encoding="utf-8")) if config_path.exists() else None
    summary = original.summarise(results, gold)
    if "predictions" in pred_path.stem:
        eval_path = pred_path.with_name(pred_path.stem.replace("predictions", "evaluation") + ".json")
        report_path = pred_path.with_name(pred_path.stem.replace("predictions", "report") + ".md")
    else:
        eval_path = pred_path.with_name(f"{split}_evaluation.json")
        report_path = pred_path.with_name(f"{split}_report.md")
    output = {
        "run": run,
        "split": split,
        "run_number": number,
        "evaluation_method": "v3_actual_final_form",
        "summary": summary,
        "entries": results,
    }
    eval_path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    original.write_report(
        results, summary, run, split if number == 1 else f"{split}, run {number}", report_path
    )
    print(f"-> {eval_path}\n-> {report_path}")
    return output
