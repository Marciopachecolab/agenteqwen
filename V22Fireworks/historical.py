"""Politica temporal V2.2, sem acesso a gabaritos nem alteracao do motor.

Datas sao intervalos: a prioridade pelo inicio e uma hipotese padrao explicita.
Sobreposicoes conflitantes podem ser adiadas pelo modelo e ficam para revisao.
"""

import copy
import json
import re


POLICY_VERSION = "intervals-explicit-deferral-v1"
# Quando ambas estao aplicaveis, preservar a africada antes de perder o -s.
# Nao exige uma regra que nao se aplica ao estado atual.
RELATIVE_BEFORE = (("reduc_affr", "s_final"),)


def bounds(rule, derivation):
    from src.tools.rules import BY_ID, _year
    from src import rule_engine as engine
    row = BY_ID[rule["id"]]
    start, end = _year(row["date_start"]), _year(row["date_end"])
    if start is None or end is None or start > end:
        raise ValueError(f"Intervalo ausente ou invalido: {rule['id']}")
    # A ferramenta tem duas fases sob o mesmo ID; a fase tardia nao pode
    # ser antecipada para o periodo latino apenas porque o intervalo e amplo.
    if rule["id"] == "syncope_pen":
        if engine.r_syncope_pen_early(copy.deepcopy(derivation.word)) is None:
            start = max(start, 400)
    return start, end


def dependencies(rule):
    return set(re.split(r"[,;\s]+", rule.get("after", ""))) - {""}


class HistoricalMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.earliest_year = -1000
        self.deferred_until = {}
        self.historical_decisions = []
        self.policy_seen = set()
        self.policy_ready = []
        self.policy_later = []
        self.defer_options = []
        self.counters.update(temporal_exclusions=0, origin_exclusions=0,
                             explicit_deferrals=0, factual_steps=0)

    def _event(self, rule, reason, **details):
        from V22Fireworks.controlado import fingerprint
        key = self.period, fingerprint(self.derivation), self.earliest_year, rule["id"], reason
        if key not in self.policy_seen:
            self.policy_seen.add(key)
            self.control_events.append({"event": "historical_filter", "rule_id": rule["id"],
                                        "period_index": self.period, "reason": reason,
                                        "earliest_feasible_year": self.earliest_year, **details})
            if reason == "expired_interval":
                self.counters["temporal_exclusions"] += 1
            elif reason == "incompatible_origin":
                self.counters["origin_exclusions"] += 1

    def _origin_conflict(self, rule):
        # Abertura XI de vogais simples nao se transfere ao novo nucleo
        # produzido por um ditongo nasal no XII/XIII. Guardar a origem e
        # indispensavel se uma transcricao externa perdeu a cronologia.
        if rule["id"] != "nasal_e_ouv":
            return False
        from src import rule_engine as engine
        affected = [s for s in self.derivation.word
                    if s.vowel and s.is_("ẹ") and engine.TILDE in s.marks]
        return bool(affected) and all(s.src == "nasal_oi" for s in affected)

    def _different_orders(self, first, second):
        from V22Fireworks.controlado import fingerprint
        final_states = []
        for order in ((first, second), (second, first)):
            work = copy.deepcopy(self.derivation)
            for rid in order:
                out = work.apply({"rule_id": rid, "explanation": "order preview"})
                if "error" in out:
                    raise ValueError(out["error"])
            final_states.append(fingerprint(work))
        return final_states[0] != final_states[1]

    def candidates(self):
        from V22Fireworks.controlado import EligibilityError, PERIODS
        try:
            mechanical = super().candidates()
            self.policy_ready, self.policy_later, self.defer_options = [], [], []
            if not mechanical:
                return []
            active = []
            period_start, period_end = PERIODS[self.period]
            for rule in mechanical:
                start, end = bounds(rule, self.derivation)
                info = {**rule, "historical_window": [start, end],
                        "earliest_feasible_year": max(self.earliest_year, period_start, start)}
                if end < max(self.earliest_year, period_start):
                    self._event(rule, "expired_interval", interval=[start, end])
                    continue
                if start > period_end:
                    self._event(rule, "future_phase", interval=[start, end])
                    continue
                if self._origin_conflict(rule):
                    self._event(rule, "incompatible_origin", origin="nasal_oi")
                    continue
                active.append(info)
            by_id = {r["id"]: r for r in active}
            # Deferrals concern this state trajectory, not an unconditional
            # prohibition. They end once the named rule has been applied.
            outstanding = {rid: dep for rid, dep in self.deferred_until.items()
                           if dep not in self.derivation.applied}
            blocked = {}
            for rule in active:
                deps = dependencies(rule) & by_id.keys()
                deps |= {a for a, b in RELATIVE_BEFORE if b == rule["id"] and a in by_id}
                if rule["id"] in outstanding:
                    deps.add(outstanding[rule["id"]])
                blocked[rule["id"]] = deps
            available = [r for r in active if not blocked[r["id"]]]
            if active and not available:
                raise EligibilityError("Ciclo ou adiamento sem regra resolutiva disponivel.")
            if available:
                earliest = min(r["earliest_feasible_year"] for r in available)
                self.policy_ready = [r for r in available if r["earliest_feasible_year"] == earliest]
                ready_ids = {r["id"] for r in self.policy_ready}
                self.policy_later = [{**r, "blocked_by": sorted(blocked[r["id"]])}
                                     for r in active if r["id"] not in ready_ids]
                for first in self.policy_ready:
                    for second in available:
                        if second["id"] in ready_ids:
                            continue
                        a, b = first["historical_window"], second["historical_window"]
                        if max(a[0], b[0]) <= min(a[1], b[1]) and self._different_orders(first["id"], second["id"]):
                            self.defer_options.append({"rule_id": first["id"], "after_rule": second["id"],
                                                       "overlap": [max(a[0], b[0]), min(a[1], b[1])]})
            return self.policy_ready
        except EligibilityError:
            raise
        except Exception as exc:
            raise EligibilityError(f"Pre-verificacao historica: {exc}") from exc

    def context_extra(self):
        return {"historical_policy": POLICY_VERSION, "earliest_feasible_year": self.earliest_year,
                "later_or_blocked_rules": self.policy_later, "deferral_options": self.defer_options,
                "historical_hypotheses": self.historical_decisions,
                "ordering_note": "Priorite par debut d'intervalle, ajustee par dependances; "
                                 "les hypotheses alternatives restent a verifier."}

    def tools(self, candidates):
        from V22Fireworks.controlado import tool
        tools = super().tools(candidates)
        if self.defer_options:
            tools.append(tool("defer_rule", "Propose une chronologie alternative dans un chevauchement. "
                              "Ce choix est une hypothese non verifiee, conservee pour revision. "
                              "Utilise exactement une paire de deferral_options et cite la forme actuelle.",
                              {"rule_id": {"type": "string", "enum": sorted({x["rule_id"] for x in self.defer_options})},
                               "after_rule": {"type": "string", "enum": sorted({x["after_rule"] for x in self.defer_options})},
                               "reason": {"type": "string", "enum": ["late_syncope", "overlapping_relative_chronology"]},
                               "evidence_form": {"type": "string"}, "explanation": {"type": "string"}},
                              ["rule_id", "after_rule", "reason", "evidence_form", "explanation"]))
        return tools

    def execute(self, name, args, candidates):
        from V22Fireworks.controlado import EligibilityError
        from src.tools.derivation import show, _diff
        from src import rule_engine as engine
        if name == "defer_rule":
            self.candidates()  # never trust the provided list or stale tool schema
            pair = args.get("rule_id"), args.get("after_rule")
            option = next((x for x in self.defer_options if (x["rule_id"], x["after_rule"]) == pair), None)
            if (option is None or args.get("reason") not in ("late_syncope", "overlapping_relative_chronology")
                    or args.get("evidence_form") != show(self.derivation.word)
                    or not isinstance(args.get("explanation"), str) or len(args["explanation"].strip()) < 20
                    or args.get("reason") == "late_syncope" and pair[0] not in ("syncope_pen", "syncope_pret")):
                raise ValueError("Adiamento invalido: use uma sobreposicao conflitante disponivel, forma atual e justificativa explicita.")
            self.deferred_until[pair[0]] = pair[1]
            decision = {**option, **args, "turn": self.turns, "verification": "structurally_valid_hypothesis_not_historical_proof"}
            self.historical_decisions.append(decision)
            self.control_events.append({"event": "explicit_deferral", **decision})
            self.counters["explicit_deferrals"] += 1
            return {"status": "deferred", **decision}
        if name != "apply_rule":
            return super().execute(name, args, candidates)
        current = self.candidates()
        rule = next((r for r in current if r["id"] == args.get("rule_id")), None)
        if rule is None:
            raise ValueError("Regra fora da prioridade temporal atual; use apenas pending_rule_ids ou um adiamento permitido.")
        previous = show(self.derivation.word)
        step_count = len(self.derivation.steps)
        explanation = args.get("explanation", "")
        result = super().execute(name, {**args, "explanation": ""}, current)
        self.earliest_year = max(self.earliest_year, rule["earliest_feasible_year"])
        # Model prose never becomes verified evidence. Each saved step describes
        # the actual adjacent forms, including intermediate forms of one rule.
        for step in self.derivation.steps[step_count:]:
            observed = _diff(engine.parse(previous), engine.parse(step["form"]))
            step["explanation"] = (f"{rule['name']} ({rule['id']}) : observation du moteur : "
                                   f"{previous} > {step['form']} ; {observed}")
            previous = step["form"]
            self.counters["factual_steps"] += 1
        result.update(model_explanation=explanation, model_explanation_verified=False,
                      explanation_source="observed_engine_transition",
                      historical_window=rule["historical_window"],
                      earliest_feasible_year=self.earliest_year)
        self.control_events.append({"event": "historical_application", "rule_id": rule["id"],
                                    "turn": self.turns, "earliest_feasible_year": self.earliest_year,
                                    "interval": rule["historical_window"],
                                    "model_explanation_verified": False})
        return result

    def result(self):
        return {**super().result(), "historical_policy": POLICY_VERSION,
                "earliest_feasible_year": self.earliest_year,
                "historical_decisions": self.historical_decisions,
                "historical_review_required": bool(self.historical_decisions)}
