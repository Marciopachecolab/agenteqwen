"""Variante controlada v1. Não modifica o Loop6 original nem consulta gabarito."""

import copy
import json
import time
from datetime import datetime, timezone


VARIANT = "loop6_controlado_v1"
# Anos, inclusivos e sem sobreposição. Nunca fornecidos pelo modelo.
PERIODS = ((-1000, -1),) + tuple((year, year + 199) for year in range(0, 2000, 200)) + ((2000, 2099),)


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


def append_json(path, value):
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(value, ensure_ascii=False) + "\n")


def fingerprint(derivation):
    """Inclui quantidade e origem, não apenas a grafia visível."""
    segments = tuple((s.base, tuple(sorted(s.marks)), s.q, s.src) for s in derivation.word or [])
    return segments, tuple(sorted(set(derivation.applied)))


class Caller:
    def __init__(self, config, api_key, path, transport=None, sleep=time.sleep):
        from src.client import call
        self.config, self.api_key, self.path = config, api_key, path
        self.transport, self.sleep = transport or call, sleep
        self.calls = 0
        self.usage = {"prompt_tokens": 0, "completion_tokens": 0}
        self.unreported_usage = 0
        self.reasoning_responses = 0

    def ask(self, messages, tools, word_id, attempt, turn):
        from src.client import HTTPError
        for retry in range(self.config.get("http_retries", 6) + 1):
            self.calls += 1
            event = {"event": "started", "call": self.calls, "word_id": word_id,
                     "attempt": attempt, "turn": turn, "http_attempt": retry + 1,
                     "timestamp": datetime.now(timezone.utc).isoformat()}
            append_json(self.path, event)
            start = time.monotonic()
            try:
                response = self.transport(model=self.config["model"],
                                          base_url=self.config["base_url"], messages=messages,
                                          schema=None, api_key=self.api_key, stream=True,
                                          extra=self.config["extra"], tools=tools, tool_choice="required")
            except BaseException as exc:
                self.unreported_usage += 1
                append_json(self.path, {**event, "event": "interrupted" if isinstance(exc, KeyboardInterrupt) else "error",
                                       "duration_seconds": time.monotonic() - start,
                                       "error": str(exc).replace(self.api_key, "[REDACTED]"),
                                       "usage_available": False})
                retryable = isinstance(exc, Exception) and (not isinstance(exc, HTTPError) or exc.code == 429 or exc.code >= 500)
                if not retryable or retry == self.config.get("http_retries", 6):
                    raise
                self.sleep(min(5 * 2 ** retry, 30))
                continue
            usage = response.get("usage") or {}
            self.reasoning_responses += bool(response.get("reasoning"))
            if not usage:
                self.unreported_usage += 1
            for key in self.usage:
                self.usage[key] += usage.get(key) or 0
            append_json(self.path, {**event, "event": "response", "duration_seconds": time.monotonic() - start,
                                   "usage_available": bool(usage), "response": response})
            return response


def tool(name, description, properties, required):
    return {"type": "function", "function": {"name": name, "description": description,
            "parameters": {"type": "object", "properties": properties, "required": required}}}


class Controller:
    def __init__(self, entry, config, caller, attempt=1):
        from src.tools.derivation import Derivation
        self.entry, self.config, self.caller, self.attempt = entry, config, caller, attempt
        self.derivation = Derivation(rebuilt=True)
        self.readings = self.derivation.latin_form({"word": entry["etymon"]})
        self.period = 0
        self.turns = 0
        self.tried = set()
        self.invalid = 0
        self.trace = []
        self.last_feedback = ""
        self.finish = "running"

    def candidates(self):
        from src.tools.rules import rules_in_period
        from src import rule_engine
        state = fingerprint(self.derivation)
        return [r for r in rules_in_period(*PERIODS[self.period])
                if r["id"] not in rule_engine.SKIPPED and (state, r["id"]) not in self.tried]

    def tools(self, candidates):
        if self.derivation.word is None:
            return [tool("choose_latin", "Choisis une analyse de latin_form, selon lemme et morphologie. Indice à partir de 0.",
                         {"index": {"type": "integer", "enum": list(range(len(self.readings)))},
                          "explanation": {"type": "string"}}, ["index", "explanation"])]
        if self.period == len(PERIODS):
            return [tool("submit", "Toutes les périodes ont été parcourues. Termine le parcours, sans garantie de justesse.", {}, [])]
        tools = [tool("advance_period", "Passe à la période suivante si aucune règle restante ne convient.",
                      {"explanation": {"type": "string"}}, ["explanation"])]
        if candidates:
            tools.insert(0, tool("apply_rule", "Applique une seule règle de la période à la forme actuelle.",
                                 {"rule_id": {"type": "string", "enum": [r["id"] for r in candidates]},
                                  "explanation": {"type": "string"}}, ["rule_id", "explanation"]))
        return tools

    def execute(self, name, args, candidates):
        if self.derivation.word is None:
            if name != "choose_latin" or type(args.get("index")) is not int or not 0 <= args["index"] < len(self.readings):
                raise ValueError("Choisis une analyse latine disponible avant de continuer.")
            return self.derivation.start({"form": self.readings[args["index"]]["latin_form"]})
        if name == "submit":
            if self.period != len(PERIODS):
                raise ValueError("submit refusé : parcours temporel incomplet.")
            self.finish = "submitted"
            return self.derivation.submit({})
        if self.period == len(PERIODS):
            raise ValueError("Le parcours est fini : appelle submit.")
        if name == "advance_period":
            pending = []
            for rule in candidates:
                # Testa numa cópia: a consulta não pode alterar o estado real.
                preview = copy.deepcopy(self.derivation)
                result = preview.apply({"rule_id": rule["id"], "explanation": "offline eligibility check"})
                if result.get("status") == "applied" or fingerprint(preview) != fingerprint(self.derivation) and result.get("status") == "refused":
                    pending.append(rule["id"])
            if pending:
                raise ValueError("Période incomplète : règles encore applicables selon le moteur : " + ", ".join(pending))
            self.period += 1
            return {"status": "advanced", "periods_completed": self.period}
        if name != "apply_rule" or args.get("rule_id") not in {r["id"] for r in candidates}:
            raise ValueError("Règle indisponible, hors période ou déjà essayée dans cet état.")
        self.tried.add((fingerprint(self.derivation), args["rule_id"]))
        return self.derivation.apply(args)

    def run(self):
        if not self.readings:
            self.finish = "failed_no_latin_readings"
            return
        while self.turns < self.config.get("max_turns", 40):
            candidates = self.candidates() if self.derivation.word is not None and self.period < len(PERIODS) else []
            if self.derivation.word is not None and self.period < len(PERIODS) and not candidates:
                self.period += 1
                continue
            state = {"word": self.entry["etymon"], "french": self.entry["text_form"],
                     "readings": self.readings if self.derivation.word is None else None,
                     "derivation": self.derivation.answer(), "period_years": PERIODS[self.period] if self.period < len(PERIODS) else None,
                     "periods_completed": self.period, "periods_total": len(PERIODS),
                     "candidate_rules": candidates, "feedback": self.last_feedback}
            messages = [{"role": "system", "content":
                         "Tu es spécialiste de phonétique historique du français. Utilise la notation de Bourciez. "
                         "Le programme contrôle les périodes en ANNÉES. Choisis les règles pertinentes, vérifie leurs "
                         "conditions sur la forme actuelle. Les explications ne remplacent pas les conditions. "
                         "Choisis la lecture latine selon sa morphologie, en préférant le nom commun au nom propre "
                         "si le contexte le justifie. N'invente pas de quantité ni d'accent. "
                         "Appelle exactement un outil. Parcourir toutes les périodes n'est pas une preuve de justesse."},
                        {"role": "user", "content": json.dumps(state, ensure_ascii=False)}]
            self.turns += 1
            print(f"  {self.entry['etymon']} tour {self.turns}, periode {self.period}/{len(PERIODS)}", flush=True)
            response = self.caller.ask(messages, self.tools(candidates), self.entry["id"], self.attempt, self.turns)
            trace = {"turn": self.turns, "period_index": self.period, **response}
            self.trace.append(trace)
            calls = response.get("tool_calls") or []
            try:
                if response.get("finish_reason") == "length":
                    raise ValueError("Sortie tronquée : limite de tokens atteinte, action non exécutée.")
                if len(calls) != 1:
                    raise ValueError("Appelle exactement un outil, pas plusieurs.")
                args = json.loads(calls[0].get("arguments") or "{}")
                if not isinstance(args, dict):
                    raise ValueError("Les arguments doivent former un objet JSON.")
                result = self.execute(calls[0]["name"], args, candidates)
                if "error" in result:
                    raise ValueError(result["error"])
                self.last_feedback = json.dumps(result, ensure_ascii=False)
                trace["result"] = result
                self.invalid = 0
            except (ValueError, KeyError, TypeError) as exc:
                self.last_feedback = str(exc)
                trace["validation_error"] = str(exc)
                self.invalid += 1
                if self.invalid >= 3:
                    self.finish = "partial_invalid_actions" if self.derivation.word else "failed_invalid_actions"
                    return
            if self.finish == "submitted":
                return
        self.finish = "partial_max_turns" if self.derivation.word is not None else "failed_max_turns"

    def result(self):
        return {"id": self.entry["id"], "finish": self.finish, "turns": self.turns,
                "periods_completed": self.period, "periods_total": len(PERIODS),
                "prediction": self.derivation.answer(), "trace": self.trace,
                "timestamp": datetime.now(timezone.utc).isoformat()}


def status_summary(entries, records):
    latest = {r["id"]: r for r in records}
    statuses = {"completed": [], "partial": [], "failed": [], "pending": []}
    for entry in entries:
        record = latest.get(entry["id"])
        if record is None:
            status = "pending"
        elif record["finish"] == "submitted":
            status = "completed"
        elif record.get("prediction"):
            status = "partial"
        else:
            status = "failed"
        statuses[status].append(entry["id"])
    return {"requested": len(entries), **statuses,
            "missing_predictions": [e["id"] for e in entries if not latest.get(e["id"], {}).get("prediction")],
            "completion_means": "Percurso concluido; nao significa acerto fonetico."}


def run_folder(folder, transport=None, sleep=time.sleep):
    """Todas as tentativas são persistidas; avaliação separa parciais e concluídas."""
    import os
    from src.client import HTTPError
    from src.run import export_predictions
    from src.evaluation import evaluate_files
    config = json.loads((folder / "config.json").read_text(encoding="utf-8"))
    api_key = os.environ.get("FIREWORKS_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("Defina FIREWORKS_API_KEY.")
    out = folder / "runs" / config["name"]
    out.mkdir(parents=True, exist_ok=False)
    write_json(out / "config.json", config)
    entries = json.loads((folder / "data/dataset/phonetics/dev.json").read_text(encoding="utf-8"))
    caller = Caller(config, api_key, out / "api_calls.jsonl", transport, sleep)
    records, interrupted, fatal = {}, False, False
    started = time.monotonic()

    def reports():
        summary = status_summary(entries, list(records.values()))
        summary.update(api_calls=caller.calls, usage_all_attempts=caller.usage,
                       calls_without_reported_usage=caller.unreported_usage,
                       responses_with_reasoning=caller.reasoning_responses,
                       duration_seconds=time.monotonic() - started)
        write_json(out / "status.json", summary)
        write_json(out / "dev_predictions.json", [r["prediction"] | {"id": r["id"]} for r in records.values() if r.get("prediction")])
        return summary

    try:
        for entry in entries:
            for attempt in range(1, config.get("word_attempts", 1) + 1):
                controller = Controller(entry, config, caller, attempt)
                error = None
                try:
                    controller.run()
                except KeyboardInterrupt:
                    interrupted = True
                    controller.finish = "partial_interrupted" if controller.derivation.word else "failed_interrupted"
                except Exception as exc:
                    error = str(exc).replace(api_key, "[REDACTED]")
                    controller.finish = "partial_error" if controller.derivation.word else "failed_error"
                    fatal = isinstance(exc, HTTPError) and exc.code in (400, 401, 402, 403, 404)
                rec = controller.result() | {"attempt": attempt, "error": error}
                append_json(out / "dev_attempts.jsonl", rec)
                previous = records.get(entry["id"])
                if previous is None or rec.get("prediction") or not previous.get("prediction"):
                    records[entry["id"]] = rec
                reports()
                print(f"{entry['id']}: {rec['finish']}", flush=True)
                if rec["finish"] == "submitted" or interrupted or fatal:
                    break
            if interrupted or fatal:
                break
    finally:
        summary = reports()
        write_json(out / "dev_responses.json", list(records.values()))
    evaluations = {}
    for label, selected in [("all", records), ("completed", {key: rec for key, rec in records.items() if rec["finish"] == "submitted"})]:
        if not any(rec.get("prediction") for rec in selected.values()):
            continue
        pred_path = out / f"dev_{label}_predictions.json"
        export_predictions(selected, pred_path, config.get("convert_ipa", True))
        evaluations[label] = evaluate_files(folder / "data/dataset/phonetics/dev.json", pred_path)["summary"]
    summary["evaluations"] = evaluations
    summary["duration_seconds"] = time.monotonic() - started
    summary["final_correct_over_requested"] = {"correct": evaluations.get("all", {}).get("final_form_correct", 0), "requested": len(entries)}
    write_json(out / "status.json", summary)
    lines = [f"# {config['name']}", "", "Concluido significa percurso completo; consulte os acertos separadamente.", "",
             f"Solicitadas: {len(entries)}. Concluidas: {len(summary['completed'])}. Parciais: {len(summary['partial'])}. Falhas: {len(summary['failed'])}. Pendentes: {len(summary['pending'])}.",
             f"Chamadas HTTP (inclui retries): {caller.calls}. Tokens reportados em todas as tentativas: {caller.usage}.",
             f"Chamadas sem contagem de tokens: {caller.unreported_usage}. Tempo: {summary['duration_seconds']:.1f} s.",
             f"Formas finais corretas / solicitadas: {summary['final_correct_over_requested']}."]
    (out / "RESUMO.md").write_text("\n\n".join(lines) + "\n", encoding="utf-8")
    return 130 if interrupted else 1 if fatal or summary["partial"] or summary["failed"] or summary["pending"] else 0
