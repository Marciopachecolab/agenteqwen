"""Piloto controlado: quatro palavras de desenvolvimento."""
from __future__ import annotations

import argparse
import hashlib
import json
import time
import urllib.request
from dataclasses import asdict
from pathlib import Path

from pact_panphon_agent import OllamaConfig, PactPanPhonAgent, _HAS_PANPHON
from run_suite_v2 import DEFAULT_SUITE_V2, _save_atomic_json
from evaluate_suite_v2 import evaluate_results

ROOT = Path(__file__).resolve().parent
PILOT_SUITE = DEFAULT_SUITE_V2[:4]


def server_info(base_url: str, model: str) -> dict:
    info = {}
    for endpoint in ("version", "tags"):
        try:
            with urllib.request.urlopen(base_url.rstrip("/") + "/api/" + endpoint, timeout=10) as response:
                data = json.load(response)
            if endpoint == "version":
                info["version"] = data.get("version")
            else:
                info["models"] = [{"name": m.get("name"), "digest": m.get("digest"), "details": m.get("details")} for m in data.get("models", []) if m.get("name") == model]
        except Exception as exc:
            info[endpoint + "_error"] = str(exc)
    return info


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--max-turns", type=int, default=28)
    parser.add_argument("--model", default="qwen3:8b")
    parser.add_argument("--auditor-model", default=None)
    parser.add_argument("--proposer-ctx", type=int, default=8192)
    parser.add_argument("--auditor-ctx", type=int, default=8192)
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--num-predict", type=int, default=768)
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--thinking", action="store_true")
    parser.add_argument("--no-auditor", action="store_true")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    if args.runs < 1 or args.max_turns < 1:
        parser.error("runs e max-turns devem ser positivos")
    cfg = OllamaConfig(model=args.model, auditor_model=args.auditor_model, num_ctx=args.proposer_ctx,
                       auditor_num_ctx=args.auditor_ctx, temperature=args.temperature,
                       num_predict=args.num_predict, timeout_sec=args.timeout, seed=args.seed,
                       enable_thinking=args.thinking)
    suite = PILOT_SUITE
    identity = {"config": asdict(cfg), "max_turns": args.max_turns, "use_auditor": not args.no_auditor,
                "runs": args.runs, "suite": suite,
                "feature_backend": "panphon_with_segment_fallback" if _HAS_PANPHON else "fallback_simplificado",
                "code_sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in
                                ("piloto_v7.py", "pact_panphon_agent.py", "run_suite_v2.py", "evaluate_suite_v2.py")},
                "ollama": server_info(cfg.base_url, cfg.model)}
    results_path = ROOT / "piloto_resultados.json"
    metadata_path = ROOT / "piloto_configuracao.json"
    report_path = ROOT / "piloto_avaliacao.json"
    if results_path.exists() or metadata_path.exists() or report_path.exists():
        if not args.resume:
            raise SystemExit("Resultados existentes: preserve-os e use --resume somente com a mesma configuração.")
        if not results_path.exists() or not metadata_path.exists():
            raise SystemExit("Retomada impossível: resultados ou metadados ausentes.")
        old = json.loads(metadata_path.read_text(encoding="utf-8"))
        if old != identity or not identity["ollama"].get("models"):
            raise SystemExit("Retomada recusada: configuração, código, modelo ou servidor diferente/não identificado.")
        records = json.loads(results_path.read_text(encoding="utf-8"))
    else:
        records = []
        _save_atomic_json(metadata_path, identity)
    agent = PactPanPhonAgent(cfg=cfg, max_turns=args.max_turns, use_auditor=not args.no_auditor)
    for item in suite:
        for run_id in range(1, args.runs + 1):
            if any(r["latin"] == item["latin"] and r["run_id"] == run_id for r in records):
                continue
            print(f"Iniciando {item['latin']} -> {item['target']} (rodada {run_id})", flush=True)
            start = time.monotonic()
            try:
                result = agent.run(item["latin"], target_hint=item["target"])
                record = {**item, "model": args.model, "run_id": run_id, **asdict(result),
                          "elapsed_seconds": round(time.monotonic() - start, 2)}
                record["prompt_tokens"] = record.pop("total_prompt_tokens")
                record["completion_tokens"] = record.pop("total_completion_tokens")
            except Exception as exc:
                record = {**item, "model": args.model, "run_id": run_id, "submitted": False,
                          "turns_used": 0, "final_century": "ERROR", "final_form": "", "trace": [],
                          "error": str(exc), "finish_reason": "unexpected_error",
                          "elapsed_seconds": round(time.monotonic() - start, 2)}
            records.append(record)
            _save_atomic_json(results_path, records)
            print(f"Concluído: submitted={record['submitted']} motivo={record.get('finish_reason')} tempo={record['elapsed_seconds']}s", flush=True)
    report = evaluate_results(results_path, report_path)
    rate = report['completed_word_pass_rate']
    print(f"Avaliação salva: {report_path}; aprovações completas={f'{rate:.1%}' if rate is not None else 'inconclusiva'}", flush=True)


if __name__ == "__main__":
    main()
