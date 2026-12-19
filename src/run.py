"""Run configs on a dataset split, then evaluate them; resumable.

    python -m src.run configs/qwen27b_baseline.json --split dev
    python -m src.run configs/qwen27b_ipa-conversion.json configs/qwen27b_modern-form.json --repeats 3
    python -m src.run configs/qwen8b_workflow-centuries.json --workers 3   # 3 words at once (Kaggle)

--repeats N runs each config N times (the model gives a different answer each time).
Runs already done are skipped, so --repeats 3 on a config run once adds 2 more runs.
Run 1 uses the file names below; runs 2, 3... add _run2, _run3 (dev_predictions_run2.json).
After the runs, <split>_summary.md gives the scores of every run with their average.

The config (see configs/) says which provider, model and prompt to use, and where
to save: runs/<output>/<name>/, where output is "baselines", "simple_model"
(plain model, prompt and conversion experiments) or "agent".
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
    "agent": "century"                    century by century, with a check_step loop in each (agent_century.py)
    "agent": "team"                       century by century, with a selector, a reviewer and a writer (agent_team.py)
    "filter_rules": true                  (agent "team" only) hide the rules whose sounds are not in the word
    "thinking": ["writer"]                (agent "team" only) the agents that think; the others don't
    "force_conditions": true              (agent "team" only) the reviewer must check at least one condition
    "plan_century": true                  (agent "team" only) the selector gives the century's whole list at once
    "agent": "stepwise"                   answer with the step-by-step agent (agent_steps.py):
                                          the code goes century by century through the rules
    "tools": ["latin_form"]               (agent only) the tools it gets; default all
"""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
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
OUTPUTS = ("baselines", "simple_model", "agent")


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


V3_CODE = ("run.py", "agent_boost_v3_writer.py", "writer_experimental.py", "evaluation_v3.py",
           "tools/check_v3.py", "tools/rules_v3.py", "tools/check.py", "tools/facts.py",
           "tools/latin_v3.py")


def _code_hashes() -> dict:
    """Hashes of the V3 code files, to detect a resume with different code."""
    src = Path(__file__).resolve().parent
    return {f"src/{name}": hashlib.sha256((src / name).read_bytes()).hexdigest()
            for name in V3_CODE}


def verify_resume(folder: Path, config: dict, split: str) -> Path:
    """Accept a run folder only if config, split, rules and code are unchanged."""
    from .tools.rules_v3 import SHA256 as rules_sha256

    manifest_path = folder / "manifest.json"
    if not manifest_path.exists():
        sys.exit(f"{folder} has no manifest.json: cannot resume")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    canonical = json.dumps(config, ensure_ascii=False, sort_keys=True)
    if manifest.get("config_sha256") != hashlib.sha256(canonical.encode("utf-8")).hexdigest():
        sys.exit(f"{folder}: config changed since this folder was created: refusing to resume")
    if manifest.get("split") != split:
        sys.exit(f"{folder}: split changed ({manifest.get('split')} -> {split}): refusing to resume")
    if manifest.get("rules_sha256") != rules_sha256:
        sys.exit(f"{folder}: rules_v3.csv changed since this folder was created: refusing to resume")
    if manifest.get("code_sha256") != _code_hashes():
        sys.exit(f"{folder}: V3 code changed since this folder was created: refusing to resume")
    return folder


def new_v3_run_dir(config: dict, split: str) -> Path:
    """A fresh folder for one V3 execution, with a manifest of what produced it."""
    from .tools.rules_v3 import SHA256 as rules_sha256

    parent = output_dir(config)
    parent.mkdir(parents=True, exist_ok=True)
    while True:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        run_dir = parent / f"{stamp}_{rules_sha256[:8]}"
        try:
            run_dir.mkdir()
            break
        except FileExistsError:
            continue
    canonical = json.dumps(config, ensure_ascii=False, sort_keys=True)
    manifest = {
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "split": split,
        "config": config,
        "config_sha256": hashlib.sha256(canonical.encode("utf-8")).hexdigest(),
        "rules_source": "src/tools/rules_v3.csv",
        "rules_sha256": rules_sha256,
        "code_sha256": _code_hashes(),
    }
    (run_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2),
                                           encoding="utf-8")
    print(f"V3 execution folder: {run_dir}")
    return run_dir


def run_once(config: dict, split: str, run: int, args, out_dir: Path | None = None) -> Path:
    prov = PROVIDERS[config["provider"]]
    # Settings missing from the config fall back to the provider's defaults
    model = config.get("model", prov["model"])
    sleep = config.get("sleep", prov["sleep"])
    extra = config.get("extra", prov["extra"])
    prompt = config.get("prompt", "v1")
    label = f"{config['name']} on {split}, run {run}"

    if out_dir is None:
        out_dir = new_v3_run_dir(config, split) if config.get("agent") == "boost_v3_writer" else output_dir(config)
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
                agent_kind = config.get("agent")
                if agent_kind in ("stepwise", "century", "team", "boost", "boost_v2",
                                  "boost_react", "boost_v3_writer"):
                    if agent_kind == "team":  # loads pycollatinus: only when needed
                        from .agent_team import solve as solve_steps
                    elif agent_kind == "century":
                        from .agent_century import solve as solve_steps
                    elif agent_kind == "boost":
                        from .agent_boost import solve as solve_steps
                    elif agent_kind == "boost_v2":
                        from .agent_boost_v2 import solve as solve_steps
                    elif agent_kind == "boost_react":
                        from .agent_boost_react import solve as solve_steps
                    elif agent_kind == "boost_v3_writer":
                        from .agent_boost_v3_writer import solve as solve_steps
                    else:
                        from .agent_steps import solve as solve_steps
                    word_arg = f"{e['etymon']} > {e['text_form']}"
                    if agent_kind in ("boost", "boost_v2", "boost_react", "boost_v3_writer"):
                        res = solve_steps(messages, model, prov["base_url"], api_key, prov["stream"], extra,
                                          word=word_arg, turn_sleep=config.get("turn_sleep", sleep),
                                          **{k: config[k] for k in ("filter_rules", "jury_corpus", "jury_k",
                                                                    "exclude_split", "best_of_n") if k in config})
                    else:
                        res = solve_steps(messages, model, prov["base_url"], api_key, prov["stream"], extra,
                                          word=word_arg, turn_sleep=config.get("turn_sleep", sleep),
                                          **{k: config[k] for k in ("filter_rules", "thinking", "force_conditions", "plan_century") if k in config})
                    if agent_kind == "boost_v3_writer" and res.get("finish") == "incomplete":
                        rec.update(res, partial_prediction=res["prediction"], prediction=None,
                                   error="incomplete classifier output")
                        break
                    rec.update(res, error=None if res["prediction"] else "no answer")
                    if res["prediction"]:
                        break
                    continue
                if config.get("agent"):
                    from .agent import solve  # loads pycollatinus: only when needed
                    res = solve(messages, model, prov["base_url"], api_key, prov["stream"], extra,
                                config.get("max_turns", 15), config.get("turn_sleep", sleep),
                                config.get("max_input_tokens"), tool_names=config.get("tools"))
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
        diag = rec.get("diagnostics")
        if diag:
            diag_path = out_dir / f"{split}_diagnostics{suffix(run)}.jsonl"
            with diag_path.open("a", encoding="utf-8") as df:
                df.write(json.dumps({"id": rec["id"], **diag}, ensure_ascii=False) + "\n")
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
        if config.get("agent") == "boost_v3_writer":
            from .evaluation_v3 import evaluate_files as evaluate_v3
            evaluate_v3(gold_path, pred_path)
        else:
            evaluate_files(gold_path, pred_path)
    elif config.get("agent") == "boost_v3_writer":
        print("no complete prediction: evaluation skipped")
    print()
    return out_dir


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("configs", nargs="+", help="one or more config files, e.g. configs/qwen27b_baseline.json")
    ap.add_argument("--split", default="dev")
    ap.add_argument("--repeats", type=int, default=1, help="number of runs of each config (default 1)")
    ap.add_argument("--retries", type=int, default=3)
    ap.add_argument("--retry-errors", action="store_true", help="redo words logged with an error")
    ap.add_argument("--workers", type=int, default=1,
                    help="words answered at the same time (default 1); for your own server, e.g. Kaggle")
    ap.add_argument("--resume", help="V3 only: continue an existing run folder (same config, rules and code)")
    args = ap.parse_args()
    if args.resume and len(args.configs) != 1:
        sys.exit("--resume takes exactly one config")

    for path in args.configs:
        config = json.loads(Path(path).read_text(encoding="utf-8"))
        run_dir = None
        if config.get("agent") == "boost_v3_writer":
            run_dir = (verify_resume(Path(args.resume), config, args.split) if args.resume
                       else new_v3_run_dir(config, args.split))
        elif args.resume:
            sys.exit("--resume is only supported for the V3 writer agent")
        for run in range(1, args.repeats + 1):
            run_once(config, args.split, run, args, out_dir=run_dir)
        write_runs_summary(run_dir or output_dir(config), args.split)


if __name__ == "__main__":
    main()
