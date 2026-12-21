"""Run configs on a dataset split, then evaluate them; resumable.

    python -m src.run configs/qwen27b_baseline.json --split dev
    python -m src.run configs/qwen27b_ipa-conversion.json configs/qwen8b_ipa-conversion.json --repeats 3
    python -m src.run configs/qwen8b_workflow-centuries.json --workers 3   # 3 words at once (Kaggle)

--repeats N runs each config N times (the model gives a different answer each time).
Runs already done are skipped, so --repeats 3 on a config run once adds 2 more runs.
Run 1 uses the file names below; runs 2, 3... add _run2, _run3 (dev_predictions_run2.json).
After the runs, <split>_summary.md gives the scores of every run with their average.

The config (see configs/) says which provider, model and prompt to use, and where
to save: runs/<output>/<name>/, where output is "baselines", "simple_model"
(plain model, prompt and conversion experiments), "react/loop1" to "react/loop6" (the ReAct loops,
numbered as in the report) or "workflow" (the workflow by century).
That folder gets:
    config.json                 copy of the config used, with the model and date
    <split>_responses.jsonl     everything the API returned, one line per word
    <split>_predictions.json    the parsed answers (input of evaluation.py)
    <split>_evaluation.json     scores and error tags      (written by evaluation.py)
    <split>_report.md           tables to read             (written by evaluation.py)
    <split>_summary.md          one line per run + average (written by evaluation.py)

Put the provider's API key in .env (e.g. GROQ_API_KEY=...; name in providers.py),
or set it in the terminal: $env:GROQ_API_KEY = "...".
Words already answered are skipped, so an interrupted run can simply be restarted.

Options a config can add (missing options are off):
    "reuse_responses": "baselines/qwen27b"   take the answers of that run (runs/baselines/qwen27b) instead of calling the API
                                          (run 2 reuses that config's run 2, and so on)
    "convert_ipa": true                   convert IPA symbols in the answers to Bourciez (convert.py)
    "agent": true                         answer with the agent (agent.py) instead of one call
    "agent": "rules"                      no model: the rules of rules.csv applied by code (rule_engine.py);
                                          use it with "provider": "none"
    "agent": "stepwise"                   answer with the step-by-step agent (agent_steps.py):
                                          the code goes century by century through the rules
    "tools": ["latin_form"]               (agent only) the tools it gets; default all
    "context": "rebuilt"                  (agent with apply_rule) the model sees the state of the derivation instead of
                                          its past calls; the table of each word is saved in <split>_tables/
"""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from .client import HTTPError, call
from .convert import convert_prediction, leftover_symbols
from .evaluation import evaluate_files, write_runs_summary
from .prompts import build_messages
from .providers import PROVIDERS
from .schema import OUTPUT_SCHEMA

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "runs"
AGENTS = tuple(f"react/loop{n}" for n in range(1, 7)) + ("workflow",)   # loops numbered as in the report
OUTPUTS = ("baselines", "simple_model") + AGENTS


def output_dir(config: dict) -> Path:
    """runs/<output>/<name>/; output must be one of OUTPUTS."""
    output = config.get("output")
    if output not in OUTPUTS:
        sys.exit(f"config {config['name']}: \"output\" must be one of {', '.join(OUTPUTS)} (got {output!r})")
    return RUNS / output / config["name"]

try:  # read API keys from the .env file at the project root, if python-dotenv is installed
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
except ImportError:
    pass


def load_responses(path: Path) -> dict:
    done = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                done[rec["id"]] = rec
    return done


def export_predictions(responses: dict, path: Path, convert_ipa: bool = False) -> list:
    preds = [{"id": i, **r["prediction"]} for i, r in responses.items() if r.get("prediction")]
    if convert_ipa:
        preds = [convert_prediction(p) for p in preds]
    path.write_text(json.dumps(preds, ensure_ascii=False, indent=2), encoding="utf-8")
    return preds


def suffix(run: int) -> str:
    return "" if run == 1 else f"_run{run}"


def run_once(config: dict, split: str, run: int, args) -> None:
    prov = PROVIDERS[config["provider"]]
    # Settings missing from the config fall back to the provider's defaults
    model = config.get("model", prov["model"])
    sleep = config.get("sleep", prov["sleep"])
    extra = config.get("extra", prov["extra"])
    prompt = config.get("prompt", "v1")
    label = f"{config['name']} on {split}, run {run}"

    out_dir = output_dir(config)
    out_dir.mkdir(parents=True, exist_ok=True)
    used = {**config, "model": model, "sleep": sleep, "extra": extra, "prompt": prompt,
            "last_run": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    (out_dir / "config.json").write_text(json.dumps(used, ensure_ascii=False, indent=2), encoding="utf-8")

    gold_path = ROOT / f"data/dataset/phonetics/{split}.json"
    entries = json.loads(gold_path.read_text(encoding="utf-8"))
    responses_path = out_dir / f"{split}_responses{suffix(run)}.jsonl"
    responses = load_responses(responses_path)

    if config.get("reuse_responses"):
        # no API call: copy the answers of the same run of an earlier config
        source = RUNS / config["reuse_responses"] / f"{split}_responses{suffix(run)}.jsonl"
        if not source.exists():
            sys.exit(f"{source} not found: run {config['reuse_responses']} on {split} (run {run}) first")
        responses = load_responses(source)
        responses_path.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"{label}: reusing {len(responses)} answers from {config['reuse_responses']}")
        entries = []  # nothing to send to the API

    api_key = os.environ.get(prov["api_key_env"])
    if prov.get("base_url_env"):  # URL set in .env (e.g. a tunnel that changes at each restart)
        prov = {**prov, "base_url": os.environ.get(prov["base_url_env"], "")}
        if entries and not prov["base_url"]:
            sys.exit(f"Set the {prov['base_url_env']} environment variable first")
    if entries and not api_key and not prov.get("api_key_optional"):
        sys.exit(f"Set the {prov['api_key_env']} environment variable first")

    todo = [e for e in entries
            if e["id"] not in responses or (args.retry_errors and not responses[e["id"]].get("prediction"))]
    if entries:
        print(f"{label}: {len(todo)} to do, {len(entries) - len(todo)} already done")

    def answer_word(e) -> dict:
        """One word: the model call(s), with retries. Returns the record to save."""
        messages = build_messages(prompt, e["etymon"], e["text_form"], e.get("modern_form", ""))
        rec = {"id": e["id"], "model": model,
               "input": {"etymon": e["etymon"], "french": e["text_form"], "modern": e.get("modern_form", "")}}
        for attempt in range(args.retries):
            try:
                if config.get("agent") in ("stepwise", "rules"):
                    if config["agent"] == "rules":  # no model: the rules of rules.csv as code
                        from .rule_engine import solve as solve_steps
                    else:  # loads pycollatinus: only when needed
                        from .agent_steps import solve as solve_steps
                    res = solve_steps(messages, model, prov["base_url"], api_key, prov["stream"], extra,
                                      word=f"{e['etymon']} > {e['text_form']}",
                                      turn_sleep=config.get("turn_sleep", sleep))
                    rec.update(res, error=None if res["prediction"] else "no answer")
                    if res["prediction"]:
                        break
                    continue
                if config.get("agent"):
                    from .agent import solve  # loads pycollatinus: only when needed
                    res = solve(messages, model, prov["base_url"], api_key, prov["stream"], extra,
                                config.get("max_turns", 15), config.get("turn_sleep", sleep),
                                tool_names=config.get("tools"), context=config.get("context", "full"),
                                table_path=out_dir / f"{split}_tables{suffix(run)}" / f"{e['id']}.json")
                    rec.update(res, error=None if res["prediction"] else f"no answer ({res['finish']})")
                    if res["prediction"]:
                        break
                    continue  # no answer within max_turns: try the word again
                res = call(model, prov["base_url"], messages, OUTPUT_SCHEMA, api_key,
                           stream=prov["stream"], extra=extra)
                rec.update(res, prediction=None)  # keep raw output even if parsing fails
                rec.update(prediction=json.loads(res["content"]), error=None)
                break
            except Exception as ex:  # network, HTTP, or invalid JSON
                rec.update(prediction=None, error=f"{type(ex).__name__}: {ex}")
                print(f"  {e['id']} attempt {attempt + 1} failed: {rec['error']}")
                # json_validate_failed (HTTP 400): the model's answer did not fit the JSON format.
                # That is the model's fault, not the request's, so it is worth asking again.
                bad_answer = isinstance(ex, HTTPError) and "json_validate_failed" in str(ex)
                if isinstance(ex, HTTPError) and ex.code in (400, 401, 402, 403, 404) and not bad_answer:
                    sys.exit("  not retryable (bad request, key, balance or model): stopping")
                if attempt + 1 < args.retries:
                    time.sleep(sleep * 2 ** (attempt + 1))
        rec["timestamp"] = datetime.now(timezone.utc).isoformat()
        return rec

    def save(rec, done) -> None:
        responses[rec["id"]] = rec
        with responses_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(f"[{done}/{len(todo)}] {rec['id']}: {'ok' if rec['prediction'] else 'ERROR'}", flush=True)

    if args.workers <= 1:
        for n, e in enumerate(todo):
            if n:
                time.sleep(sleep)
            save(answer_word(e), n + 1)
            if n + 1 == len(todo):
                time.sleep(sleep)  # leave the quota time to refill before the next run
    elif todo:
        # several words at once (only useful on your own server, e.g. Ollama on Kaggle with
        # OLLAMA_NUM_PARALLEL set): each word is still answered independently, as before
        if sleep:
            print(f"  note: --workers {args.workers} ignores the {sleep} s pause between words; "
                  "a rate-limited API (Groq) may refuse the extra requests")
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = [pool.submit(answer_word, e) for e in todo]
            for done, fut in enumerate(as_completed(futures), 1):
                save(fut.result(), done)  # one thread writes: no two lines mixed up in the file

    pred_path = out_dir / f"{split}_predictions{suffix(run)}.json"
    preds = export_predictions(responses, pred_path, config.get("convert_ipa", False))
    print(f"{len(preds)} predictions -> {pred_path}")
    if config.get("convert_ipa"):
        gold = json.loads(gold_path.read_text(encoding="utf-8"))
        left = leftover_symbols(preds, gold)
        print("symbols left that the jury never uses:",
              ", ".join(f"{c} ({n})" for c, n in sorted(left.items(), key=lambda x: -x[1])) or "none")
    print()
    if preds:
        evaluate_files(gold_path, pred_path)
    print()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("configs", nargs="+", help="one or more config files, e.g. configs/qwen27b_baseline.json")
    ap.add_argument("--split", default="dev")
    ap.add_argument("--repeats", type=int, default=1, help="number of runs of each config (default 1)")
    ap.add_argument("--retries", type=int, default=3)
    ap.add_argument("--retry-errors", action="store_true", help="redo words logged with an error")
    ap.add_argument("--workers", type=int, default=1,
                    help="words answered at the same time (default 1); for your own server, e.g. Kaggle")
    args = ap.parse_args()

    for path in args.configs:
        config = json.loads(Path(path).read_text(encoding="utf-8"))
        for run in range(1, args.repeats + 1):
            run_once(config, args.split, run, args)
        write_runs_summary(output_dir(config), args.split)


if __name__ == "__main__":
    main()
