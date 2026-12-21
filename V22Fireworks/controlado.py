"""V2.2Fireworks: base mecanica isolada e politica historica auditavel."""

import copy
import json
import time
from datetime import datetime, timezone


VARIANT = "V2.2Fireworks"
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
    return segments, tuple(sorted(set(derivation.applied))), derivation.etymon, derivation.latin


class EligibilityError(RuntimeError):
    """Uma pre-verificacao inconclusiva nunca autoriza avancar de periodo."""


def classify_rule(derivation, rule):
    """Executa numa copia integral; jamais altera o estado real."""
    try:
        preview = copy.deepcopy(derivation)
        before = fingerprint(preview)
        result = preview.apply({"rule_id": rule["id"], "explanation": "eligibility preview"})
        if "error" in result:
            raise ValueError(result["error"])
        status = result.get("status")
        changed = fingerprint(preview) != before
        if status == "applied":
            if not changed:
                raise ValueError("applied sem mudanca do estado relevante")
            kind = "visible_change"
        elif status in ("refused", "no_visible_change"):
            kind = "internal_update" if changed else "no_effect"
        else:
            raise ValueError(f"status desconhecido: {status!r}")
        return {"kind": kind, "expected_status": status, "eligible": kind != "no_effect",
                "_state_after": fingerprint(preview),
                "reason": result.get("reason") or result.get("message")}
    except Exception as exc:
        raise EligibilityError(f"Pre-verificacao de {rule['id']}: {exc}") from exc


def roman(value):
    result = ""
    for amount, symbol in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while value >= amount:
            value -= amount
            result += symbol
    return result


def period_label(index):
    if index == len(PERIODS):
        return "Parcours temporel termine"
    start, end = PERIODS[index]
    def century(year):
        return roman((abs(year) - 1) // 100 + 1) if year else "I"
    era = "av. J.-C." if end < 0 else "ap. J.-C."
    first, last = century(start), century(end)
    centuries = first if first == last else f"{first}–{last}"
    return f"Annees {start}–{end}; siecles {centuries} {era}"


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


class MechanicalController:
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
        self.eligibility_cache = {}
        self.last_precheck = []
        self.control_events = []
        self.counters = {key: 0 for key in (
            "latin_calls", "rule_calls", "completion_calls", "recovery_calls", "invalid_actions",
            "visible_changes", "internal_updates", "automatic_period_advances", "eligibility_checks", "cache_hits")}

    def candidates(self):
        from src.tools.rules import rules_in_period
        from src import rule_engine
        if self.derivation.word is None or self.period == len(PERIODS):
            self.last_precheck = []
            return []
        state = fingerprint(self.derivation)
        key = self.period, state
        if key not in self.eligibility_cache:
            checked = []
            for rule in rules_in_period(*PERIODS[self.period]):
                if rule["id"] in rule_engine.SKIPPED:
                    continue
                self.counters["eligibility_checks"] += 1
                classification = classify_rule(self.derivation, rule)
                checked.append((rule, classification))
            self.eligibility_cache[key] = checked
        else:
            self.counters["cache_hits"] += 1
        checked = self.eligibility_cache[key]
        self.last_precheck = [{"rule_id": rule["id"], **{k: v for k, v in classification.items() if not k.startswith("_")}}
                              for rule, classification in checked]
        return [{**rule, "eligibility": {k: v for k, v in classification.items() if not k.startswith("_")}} for rule, classification in checked
                if classification["eligible"] and (state, rule["id"]) not in self.tried]

    def advance_empty_periods(self):
        """Avanca localmente somente depois de uma verificacao completa e bem-sucedida."""
        if self.derivation.word is None:
            return []
        while self.period < len(PERIODS):
            candidates = self.candidates()
            if candidates:
                return candidates
            self.control_events.append({"event": "automatic_period_advance", "period_index": self.period,
                                        "period_label": period_label(self.period), "after_model_turn": self.turns,
                                        "precheck": self.last_precheck})
            self.counters["automatic_period_advances"] += 1
            self.period += 1
        return []

    def tools(self, candidates):
        if self.derivation.word is None:
            return [tool("choose_latin", "Choisis une analyse de latin_form, selon lemme et morphologie. Indice à partir de 0.",
                         {"index": {"type": "integer", "enum": list(range(len(self.readings)))},
                          "explanation": {"type": "string"}}, ["index", "explanation"])]
        if self.period == len(PERIODS):
            return [tool("submit", "Toutes les périodes ont été parcourues. Termine le parcours, sans garantie de justesse.", {}, [])]
        if not candidates:
            raise EligibilityError("Periodo sem candidatas deve ser avancado pelo programa antes de chamar o modelo.")
        return [tool("apply_rule", "Choisis une regle mecaniquement eligible. Le programme gere les periodes.",
                     {"rule_id": {"type": "string", "enum": [r["id"] for r in candidates]},
                      "explanation": {"type": "string"}}, ["rule_id", "explanation"])]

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
            pending = [r["id"] for r in self.candidates()]
            raise ValueError(f"Avancement gere par le programme. {period_label(self.period)}. Regles pendientes : {', '.join(pending)}")
        current = self.candidates()
        if name != "apply_rule" or args.get("rule_id") not in {r["id"] for r in current}:
            raise ValueError("Règle indisponible, hors période ou déjà essayée dans cet état.")
        before = fingerprint(self.derivation)
        expected = next(classification for rule, classification in self.eligibility_cache[(self.period, before)]
                        if rule["id"] == args["rule_id"])
        trial = copy.deepcopy(self.derivation)
        result = trial.apply(args)
        if ("error" in result or result.get("status") != expected["expected_status"]
                or fingerprint(trial) != expected["_state_after"] or fingerprint(trial) == before):
            raise EligibilityError(f"Resultado real diverge da elegibilidade de {args['rule_id']}")
        self.tried.add((before, args["rule_id"]))
        self.derivation = trial
        visible = result.get("status") == "applied"
        self.counters["visible_changes" if visible else "internal_updates"] += 1
        result["progress_kind"] = "visible_change" if visible else "internal_update"
        return result

    def context_extra(self):
        return {}

    def run(self):
        if not self.readings:
            self.finish = "failed_no_latin_readings"
            return
        while True:
            try:
                candidates = self.advance_empty_periods()
            except EligibilityError as exc:
                self.control_events.append({"event": "precheck_error", "period_index": self.period, "error": str(exc)})
                self.finish = "partial_precheck_error"
                return
            if self.turns >= self.config.get("max_turns", 40):
                self.finish = "partial_max_turns" if self.derivation.word is not None else "failed_max_turns"
                return
            state = {"word": self.entry["etymon"], "french": self.entry["text_form"],
                     "readings": self.readings if self.derivation.word is None else None,
                     "derivation": self.derivation.answer(), "period_years": PERIODS[self.period] if self.period < len(PERIODS) else None,
                     "periods_completed": self.period, "periods_total": len(PERIODS),
                     "period_label": period_label(self.period),
                     "pending_rule_ids": [r["id"] for r in candidates],
                     "candidate_rules": candidates, "feedback": self.last_feedback}
            state.update(self.context_extra())
            messages = [{"role": "system", "content":
                         "Tu es spécialiste de phonétique historique du français. Utilise la notation de Bourciez. "
                         "Le programme controle les periodes en annees ET siecles. Il avance automatiquement. "
                         "Tu ne peux pas demander advance_period. Choisis uniquement parmi pending_rule_ids. Les dates exactes et dependances controlent la priorite. Si defer_rule est offert, tu peux expliciter une hypothese alternative dans des intervalles qui se recouvrent. Une priorite par date de debut est une convention du controleur, pas une preuve historique. "
                         "Une pre-verification du moteur a filtre les candidates sans modifier l'etat. Les explications du modele seront conservees comme hypotheses; le rapport final decrit les changements effectivement observes. "
                         "Choisis les règles pertinentes, vérifie leurs "
                         "conditions sur la forme actuelle. Les explications ne remplacent pas les conditions. "
                         "Choisis la lecture latine selon sa morphologie, en préférant le nom commun au nom propre "
                         "si le contexte le justifie. N'invente pas de quantité ni d'accent. "
                         "Appelle exactement un outil. Parcourir toutes les périodes n'est pas une preuve de justesse."},
                        {"role": "user", "content": json.dumps(state, ensure_ascii=False)}]
            self.turns += 1
            category = "latin_calls" if self.derivation.word is None else "completion_calls" if self.period == len(PERIODS) else "rule_calls"
            self.counters[category] += 1
            if self.invalid:
                self.counters["recovery_calls"] += 1
            print(f"  {self.entry['etymon']} tour {self.turns}: {period_label(self.period)}; {len(candidates)} candidatas", flush=True)
            response = self.caller.ask(messages, self.tools(candidates), self.entry["id"], self.attempt, self.turns)
            trace = {"turn": self.turns, "period_index": self.period, "category": category,
                     "pending_rule_ids": [r["id"] for r in candidates], **response}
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
            except EligibilityError as exc:
                trace["precheck_error"] = str(exc)
                self.control_events.append({"event": "precheck_error", "period_index": self.period, "error": str(exc)})
                self.finish = "partial_precheck_error" if self.derivation.word is not None else "failed_precheck_error"
                return
            except (ValueError, KeyError, TypeError) as exc:
                self.last_feedback = json.dumps({"error": str(exc), "period": period_label(self.period),
                                                 "required_action": "choose_latin" if self.derivation.word is None else "submit" if self.period == len(PERIODS) else "apply_rule",
                                                 "pending_rule_ids": [r["id"] for r in candidates]}, ensure_ascii=False)
                trace["validation_error"] = str(exc)
                self.counters["invalid_actions"] += 1
                self.invalid += 1
                if self.invalid >= 3:
                    self.finish = "partial_invalid_actions" if self.derivation.word else "failed_invalid_actions"
                    return
            if self.finish == "submitted":
                return

    def result(self):
        return {"id": self.entry["id"], "finish": self.finish, "turns": self.turns,
                "periods_completed": self.period, "periods_total": len(PERIODS),
                "prediction": self.derivation.answer(), "trace": self.trace,
                "control_events": self.control_events, "counters": dict(self.counters),
                "timestamp": datetime.now(timezone.utc).isoformat()}


from V22Fireworks.historical import HistoricalMixin


class Controller(HistoricalMixin, MechanicalController):
    pass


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
    from collections import Counter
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
    counters_all_attempts = Counter()
    started = time.monotonic()

    def reports():
        summary = status_summary(entries, list(records.values()))
        summary.update(api_calls=caller.calls, usage_all_attempts=caller.usage,
                       calls_without_reported_usage=caller.unreported_usage,
                       responses_with_reasoning=caller.reasoning_responses,
                       counters_all_attempts=dict(counters_all_attempts),
                       model_turns_all_attempts=sum(counters_all_attempts.get(k, 0) for k in ("latin_calls", "rule_calls", "completion_calls")),
                       duration_seconds=time.monotonic() - started)
        summary["historical_review_required"] = [r["id"] for r in records.values() if r.get("historical_review_required")]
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
                    fatal = isinstance(exc, HTTPError) and exc.code in (400, 401, 402, 403, 404, 412)
                rec = controller.result() | {"attempt": attempt, "error": error}
                if controller.finish.endswith("precheck_error") and rec["control_events"]:
                    rec["error"] = rec["control_events"][-1].get("error")
                counters_all_attempts.update(rec.get("counters", {}))
                append_json(out / "dev_attempts.jsonl", rec)
                previous = records.get(entry["id"])
                if previous is None or rec.get("prediction") or not previous.get("prediction"):
                    records[entry["id"]] = rec
                reports()
                print(f"{entry['id']}: {rec['finish']}", flush=True)
                if rec.get("error"):
                    print(f"  Causa: {rec['error']}", flush=True)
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
             f"Contadores de todas as tentativas (recuperacao e subconjunto das chamadas): {dict(counters_all_attempts)}.",
             f"Formas finais corretas / solicitadas: {summary['final_correct_over_requested']}."]
    lines.append(f"Hipoteses historicas alternativas para revisao: {summary['historical_review_required']}.")
    (out / "RESUMO.md").write_text("\n\n".join(lines) + "\n", encoding="utf-8")
    return 130 if interrupted else 1 if fatal or summary["partial"] or summary["failed"] or summary["pending"] else 0
