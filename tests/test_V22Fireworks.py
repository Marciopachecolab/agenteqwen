"""Testes isolados da V2.2; transportes simulados, sem API externa."""

import copy
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "V22Fireworks"
sys.path.insert(0, str(PROJECT))
sys.path.insert(1, str(ROOT))

import executar_V22Fireworks as launcher
from V22Fireworks.controlado import (
    Caller, Controller, EligibilityError, PERIODS, classify_rule,
    fingerprint, period_label, run_folder, status_summary,
)
from src import rule_engine as engine
from src.client import HTTPError


def response(name, args):
    return {"content": "", "reasoning": None, "tool_calls": [{"id": "offline", "name": name, "arguments": json.dumps(args)}],
            "usage": {"prompt_tokens": 10, "completion_tokens": 2}, "finish_reason": "tool_calls"}


def scripted_response(tools):
    fn = tools[0]["function"]
    if fn["name"] == "choose_latin":
        return response("choose_latin", {"index": 0, "explanation": "offline fixture"})
    if fn["name"] == "submit":
        return response("submit", {})
    return response("apply_rule", {"rule_id": fn["parameters"]["properties"]["rule_id"]["enum"][0], "explanation": "offline fixture"})


class LocalCaller:
    def ask(self, messages, tools, *args):
        return scripted_response(tools)


class EligibilityTests(unittest.TestCase):
    def setUp(self):
        self.config = {"max_turns": 40}
        self.entry = {"id": "test", "etymon": "cantare", "text_form": "chanter"}

    def controller(self):
        ctrl = Controller(self.entry, self.config, LocalCaller())
        ctrl.execute("choose_latin", {"index": 0}, [])
        return ctrl

    def test_full_derivation_is_unchanged_by_preview(self):
        ctrl = self.controller()
        ctrl.period = 3
        before = copy.deepcopy(ctrl.derivation.__dict__)
        candidates = ctrl.candidates()
        self.assertIn("palat_ka", [r["id"] for r in candidates])
        self.assertNotIn("syncope_pen", [r["id"] for r in candidates])
        self.assertEqual(before, ctrl.derivation.__dict__)

    def test_state_and_period_cache_is_invalidated(self):
        ctrl = self.controller()
        ctrl.period = 3
        ctrl.candidates()
        count = ctrl.counters["eligibility_checks"]
        ctrl.candidates()
        self.assertEqual(ctrl.counters["eligibility_checks"], count)
        self.assertGreater(ctrl.counters["cache_hits"], 0)
        ctrl.derivation.word[0].q = "changed-hidden-quantity"
        ctrl.candidates()
        self.assertGreater(ctrl.counters["eligibility_checks"], count)
        count = ctrl.counters["eligibility_checks"]
        ctrl.period = 4
        ctrl.candidates()
        self.assertGreater(ctrl.counters["eligibility_checks"], count)

    def test_origins_and_prerequisites_are_in_fingerprint(self):
        ctrl = self.controller()
        before = fingerprint(ctrl.derivation)
        ctrl.derivation.word[0].src = "hidden-origin"
        self.assertNotEqual(before, fingerprint(ctrl.derivation))
        ctrl.derivation.word = engine.parse("[k̮á]")
        ctrl.period = 3
        self.assertNotIn("dental_ka", [r["id"] for r in ctrl.candidates()])
        ctrl.derivation.applied.append("palat_ka")
        self.assertIn("dental_ka", [r["id"] for r in ctrl.candidates()])

    def test_no_effect_is_not_offered_but_rule_can_become_eligible_again(self):
        ctrl = self.controller()
        ctrl.period = 3
        ctrl.derivation.word[0].base = "g"
        self.assertNotIn("palat_ka", [r["id"] for r in ctrl.candidates()])
        ctrl.derivation.word[0].base = "k"
        self.assertIn("palat_ka", [r["id"] for r in ctrl.candidates()])

    def test_hidden_support_update_is_committed_once(self):
        ctrl = self.controller()
        ctrl.period = 4
        ctrl.derivation.word = engine.parse("[kátre]")
        candidates = ctrl.candidates()
        rule = next(r for r in candidates if r["id"] == "amuis_fin")
        self.assertEqual(rule["eligibility"]["kind"], "internal_update")
        self.assertNotEqual(ctrl.derivation.word[-1].src, "support")
        out = ctrl.execute("apply_rule", {"rule_id": "amuis_fin", "explanation": "offline"}, candidates)
        self.assertEqual(out["progress_kind"], "internal_update")
        self.assertEqual(ctrl.derivation.word[-1].src, "support")
        self.assertNotIn("amuis_fin", [r["id"] for r in ctrl.candidates()])

    def test_bookkeeping_without_written_change_is_preserved(self):
        ctrl = self.controller()
        ctrl.period = 2
        rule = next(r for r in ctrl.candidates() if r["id"] == "boulev_quant")
        self.assertEqual(rule["eligibility"]["kind"], "internal_update")
        ctrl.execute("apply_rule", {"rule_id": "boulev_quant"}, ctrl.candidates())
        self.assertIn("boulev_quant", ctrl.derivation.applied)
        self.assertNotIn("boulev_quant", [r["id"] for r in ctrl.candidates()])

    def test_ineligible_rule_cannot_be_executed_from_forged_list(self):
        ctrl = self.controller()
        ctrl.period = 3
        before = fingerprint(ctrl.derivation)
        with self.assertRaises(ValueError):
            ctrl.execute("apply_rule", {"rule_id": "syncope_pen"}, [{"id": "syncope_pen"}])
        self.assertEqual(before, fingerprint(ctrl.derivation))

    def test_successful_rule_is_removed_after_the_state_changes(self):
        ctrl = self.controller()
        ctrl.period = 3
        ctrl.execute("apply_rule", {"rule_id": "palat_ka"}, ctrl.candidates())
        self.assertNotIn("palat_ka", [r["id"] for r in ctrl.candidates()])
        with self.assertRaises(ValueError):
            ctrl.execute("apply_rule", {"rule_id": "palat_ka"}, [])

    def test_advance_is_never_offered_with_pending_rules(self):
        ctrl = self.controller()
        ctrl.period = 3
        candidates = ctrl.candidates()
        self.assertEqual([t["function"]["name"] for t in ctrl.tools(candidates)], ["apply_rule"])
        with self.assertRaisesRegex(ValueError, "palat_ka"):
            ctrl.execute("advance_period", {}, candidates)
        self.assertEqual(ctrl.period, 3)

    def test_empty_period_advances_without_a_model_call(self):
        ctrl = self.controller()
        before = ctrl.turns
        with patch.object(ctrl, "candidates", return_value=[]):
            ctrl.advance_empty_periods()
        self.assertEqual(ctrl.turns, before)
        self.assertEqual(ctrl.period, len(PERIODS))
        self.assertEqual(ctrl.counters["automatic_period_advances"], len(PERIODS))
        self.assertEqual(ctrl.tools([])[0]["function"]["name"], "submit")

    def test_precheck_error_does_not_authorize_advancement(self):
        ctrl = self.controller()
        with patch("V22Fireworks.controlado.classify_rule", side_effect=EligibilityError("synthetic precheck failure")):
            ctrl.run()
        self.assertEqual(ctrl.finish, "partial_precheck_error")
        self.assertEqual(ctrl.period, 0)
        self.assertEqual(ctrl.turns, 0)
        self.assertIn("synthetic", ctrl.control_events[-1]["error"])

    def test_unknown_preview_status_fails_closed(self):
        ctrl = self.controller()
        with patch.object(type(ctrl.derivation), "apply", return_value={"status": "unexpected"}):
            with self.assertRaises(EligibilityError):
                classify_rule(ctrl.derivation, {"id": "synthetic"})

    def test_transaction_preserves_state_if_actual_execution_differs(self):
        ctrl = self.controller()
        ctrl.period = 3
        candidates = ctrl.candidates()
        before = copy.deepcopy(ctrl.derivation.__dict__)
        with patch.object(type(ctrl.derivation), "apply", return_value={"error": "synthetic execution failure"}):
            with self.assertRaises(EligibilityError):
                ctrl.execute("apply_rule", {"rule_id": "palat_ka"}, candidates)
        self.assertEqual(before, ctrl.derivation.__dict__)

    def test_submit_requires_full_coverage(self):
        ctrl = self.controller()
        with self.assertRaises(ValueError):
            ctrl.execute("submit", {}, [])

    def test_period_labels_include_years_and_centuries(self):
        self.assertIn("400–599", period_label(3))
        # 400 ainda pertence ao seculo IV; os anos inclusivos da V2 sao preservados.
        self.assertIn("siecles IV–VI", period_label(3))
        self.assertIn("av. J.-C.", period_label(0))

    def test_execution_state_must_match_preview_before_commit(self):
        ctrl = self.controller()
        ctrl.period = 3
        candidates = ctrl.candidates()
        before = copy.deepcopy(ctrl.derivation.__dict__)
        actual_apply = type(ctrl.derivation).apply
        def divergent(derivation, args):
            result = actual_apply(derivation, args)
            derivation.word[0].src = "unexpected-state"
            return result
        with patch.object(type(ctrl.derivation), "apply", divergent):
            with self.assertRaises(EligibilityError):
                ctrl.execute("apply_rule", {"rule_id": "palat_ka"}, candidates)
        self.assertEqual(before, ctrl.derivation.__dict__)

    def test_recovery_contains_pending_actions_and_does_not_change_budget(self):
        holder = {}
        class RecoveringCaller:
            calls = 0
            def ask(self, messages, tools, *args):
                self.calls += 1
                state = json.loads(messages[1]["content"])
                self_test.assertNotIn("jury_final", state)
                self_test.assertNotIn("expected", state)
                if self.calls == 2:
                    return response("advance_period", {"explanation": "synthetic invalid action"})
                if self.calls == 3:
                    feedback = json.loads(state["feedback"])
                    self_test.assertEqual(feedback["required_action"], "apply_rule")
                    self_test.assertEqual(feedback["pending_rule_ids"], state["pending_rule_ids"])
                return scripted_response(tools)
        self_test = self
        caller = RecoveringCaller()
        ctrl = Controller(self.entry, self.config, caller)
        holder["ctrl"] = ctrl
        ctrl.run()
        self.assertEqual(ctrl.finish, "submitted")
        self.assertEqual(ctrl.counters["invalid_actions"], 1)
        self.assertEqual(ctrl.counters["recovery_calls"], 1)
        self.assertLessEqual(ctrl.turns, 40)
        self.assertEqual(ctrl.turns, sum(ctrl.counters[k] for k in ("latin_calls", "rule_calls", "completion_calls")))

    def test_three_invalid_actions_still_stop(self):
        class InvalidCaller:
            def ask(self, messages, tools, *args):
                return response("advance_period", {})
        ctrl = self.controller()
        ctrl.caller = InvalidCaller()
        ctrl.run()
        self.assertEqual(ctrl.finish, "partial_invalid_actions")
        self.assertEqual(ctrl.turns, 3)

    def test_model_budget_is_respected(self):
        ctrl = Controller(self.entry, {"max_turns": 1}, LocalCaller())
        ctrl.run()
        self.assertEqual(ctrl.turns, 1)
        self.assertEqual(ctrl.finish, "partial_max_turns")


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)

    def test_launcher_keeps_sampling_budget_and_motor(self):
        with patch.object(launcher, "OUT", self.base):
            folder = launcher.new_run("qwen3:8b", 2, "ligado", ["bonitate", "pugnos"])
        config = json.loads((folder / "config.json").read_text(encoding="utf-8"))
        self.assertEqual(config["variant"], "V2.2Fireworks")
        self.assertEqual(config["max_turns"], 40)
        self.assertEqual(config["extra"]["temperature"], 0.6)
        self.assertEqual(config["extra"]["max_tokens"], 8192)
        self.assertEqual(config["periods_years"], [list(p) for p in PERIODS])
        self.assertIn("controller_sha256", config["engine_provenance"])

    def test_account_412_stops_batch_and_persists_cause(self):
        with patch.object(launcher, "OUT", self.base):
            folder = launcher.new_run("qwen3:8b", 2, "desligado")
        def rejected(**kwargs):
            raise HTTPError(412, "suspended fake-secret")
        with patch.dict(os.environ, {"FIREWORKS_API_KEY": "fake-secret"}):
            code = run_folder(folder, rejected, lambda seconds: None)
        self.assertEqual(code, 1)
        status = json.loads(next(folder.rglob("status.json")).read_text(encoding="utf-8"))
        self.assertEqual(len(status["failed"]), 1)
        self.assertEqual(len(status["pending"]), 1)
        self.assertEqual(status["api_calls"], 1)
        self.assertNotIn("fake-secret", next(folder.rglob("api_calls.jsonl")).read_text(encoding="utf-8"))

    def test_real_local_tools_with_fake_transport_produce_full_reports(self):
        with patch.object(launcher, "OUT", self.base):
            folder = launcher.new_run("qwen3:8b", 2, "desligado", ["bonitate", "pugnos"])
        def transport(**kwargs):
            return scripted_response(kwargs["tools"])
        with patch.dict(os.environ, {"FIREWORKS_API_KEY": "fake-secret"}):
            code = run_folder(folder, transport, lambda seconds: None)
        status = json.loads(next(folder.rglob("status.json")).read_text(encoding="utf-8"))
        self.assertEqual(code, 0)
        self.assertEqual(len(status["completed"]), 2)
        self.assertEqual(status["requested"], 2)
        self.assertEqual(status["counters_all_attempts"]["automatic_period_advances"], 24)
        self.assertEqual(status["counters_all_attempts"]["invalid_actions"], 0)
        self.assertEqual(status["api_calls"], status["model_turns_all_attempts"])
        self.assertLess(status["api_calls"], 80)
        self.assertEqual(set(status["evaluations"]), {"all", "completed"})

    def test_http_retries_remain_accounted(self):
        events = self.base / "calls.jsonl"
        items = [HTTPError(503, "scaling up"), response("choose_latin", {"index": 0})]
        def transport(**kwargs):
            item = items.pop(0)
            if isinstance(item, Exception):
                raise item
            return item
        caller = Caller({"model": "fake", "base_url": "https://invalid.example", "extra": {}, "http_retries": 1}, "fake-key", events, transport, lambda seconds: None)
        caller.ask([], [], "id", 1, 1)
        self.assertEqual(caller.calls, 2)
        self.assertEqual(caller.unreported_usage, 1)
        self.assertEqual(caller.usage["prompt_tokens"], 10)

    def test_interruption_keeps_status(self):
        with patch.object(launcher, "OUT", self.base):
            folder = launcher.new_run("qwen3:8b", 1, "ligado")
        def interrupted(**kwargs):
            raise KeyboardInterrupt()
        with patch.dict(os.environ, {"FIREWORKS_API_KEY": "fake-key"}):
            code = run_folder(folder, interrupted)
        self.assertEqual(code, 130)
        status = json.loads(next(folder.rglob("status.json")).read_text(encoding="utf-8"))
        self.assertEqual(status["requested"], 1)
        self.assertEqual(len(status["failed"]), 1)

    def test_motor_catalog_and_tools_are_byte_identical_to_v2(self):
        for path in (PROJECT / "src").rglob("*"):
            if path.is_file() and path.suffix in (".py", ".csv"):
                self.assertEqual(path.read_bytes(), (ROOT / "V21Fireworks" / path.relative_to(PROJECT)).read_bytes(), str(path))
        self.assertTrue(Path(engine.__file__).resolve().is_relative_to(PROJECT))

    def test_v2_reference_sources_are_preserved(self):
        manifest = json.loads((PROJECT / "referencia_v21.json").read_text(encoding="utf-8"))
        for name, digest in manifest["files"].items():
            self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(), digest, name)

    def test_deterministic_eight_word_motor_result_is_preserved(self):
        from src.evaluation import step_similarity
        entries = json.loads((PROJECT / "data/dataset/phonetics/dev.json").read_text(encoding="utf-8"))
        self.assertEqual(len(entries), 8)
        for entry in entries:
            with self.subTest(word=entry["etymon"]):
                answer = engine.derive(entry["etymon"])
                self.assertEqual(step_similarity(answer["final_form"], entry["final_form"]), 1.0)


class HistoricalPolicyTests(unittest.TestCase):
    def controller(self, word="bonitate"):
        ctrl = Controller({"id": "fixture", "etymon": word, "text_form": ""}, {"max_turns": 40}, LocalCaller())
        ctrl.execute("choose_latin", {"index": 0}, [])
        return ctrl

    def run_quietly(self, ctrl):
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            ctrl.run()
        return ctrl

    def test_default_syncope_precedes_voicing_without_target_form(self):
        ctrl = self.run_quietly(self.controller())
        self.assertEqual(ctrl.finish, "submitted")
        ids = [s["rule_id"] for s in ctrl.derivation.steps]
        self.assertLess(ids.index("syncope_pret"), ids.index("sonorisation"))
        from src.evaluation import step_similarity
        self.assertEqual(step_similarity(ctrl.derivation.answer()["final_form"], "[bǫ̃tẹ́]"), 1)
        self.assertFalse(ctrl.historical_decisions)

    def test_pugnos_does_not_reapply_ancient_opening_to_new_nucleus(self):
        ctrl = self.run_quietly(self.controller("pugnos"))
        ids = [s["rule_id"] for s in ctrl.derivation.steps]
        self.assertNotIn("nasal_e_ouv", ids)
        self.assertIn("we_ouv", ids)
        self.assertLess(ids.index("reduc_affr"), ids.index("s_final"))
        from src.evaluation import step_similarity
        self.assertEqual(step_similarity(ctrl.derivation.answer()["final_form"], "[pwę̃́]"), 1)
        self.assertTrue(any(e.get("rule_id") == "nasal_e_ouv" and e.get("reason") == "expired_interval"
                            for e in ctrl.control_events))

    def test_expired_interval_cannot_be_forced_through_forged_arguments(self):
        ctrl = self.controller("pugnos")
        ctrl.period, ctrl.earliest_year = 6, 1150
        ctrl.derivation.word = engine.parse("[pwẹ̃́nts]")
        before = copy.deepcopy(ctrl.derivation.__dict__)
        self.assertNotIn("nasal_e_ouv", [r["id"] for r in ctrl.candidates()])
        with self.assertRaises(ValueError):
            ctrl.execute("apply_rule", {"rule_id": "nasal_e_ouv"}, [{"id": "nasal_e_ouv"}])
        self.assertEqual(ctrl.derivation.__dict__, before)

    def test_origin_guard_preserves_other_simple_nasal_vowels(self):
        ctrl = self.controller("pugnos")
        ctrl.period, ctrl.earliest_year = 6, 1050
        ctrl.derivation.word = engine.parse("[pwẹ̃́nts]")
        for seg in ctrl.derivation.word:
            if seg.vowel:
                seg.src = "nasal_oi"
        self.assertNotIn("nasal_e_ouv", [r["id"] for r in ctrl.candidates()])
        self.assertGreater(ctrl.counters["origin_exclusions"], 0)
        for seg in ctrl.derivation.word:
            if seg.vowel:
                seg.src = ""
        self.assertIn("nasal_e_ouv", [r["id"] for r in ctrl.candidates()])

    def test_deferral_allows_an_explicit_late_syncope_hypothesis(self):
        ctrl = self.controller()
        ctrl.period = 2
        # Consume the other III-century candidates, then inspect the conflict.
        for rid in ("boulev_quant", "boulev_voc_i"):
            ctrl.execute("apply_rule", {"rule_id": rid}, ctrl.candidates())
        current = ctrl.candidates()
        self.assertIn({"rule_id": "syncope_pret", "after_rule": "sonorisation", "overlap": [350, 399]}, ctrl.defer_options)
        from src.tools.derivation import show
        args = {"rule_id": "syncope_pret", "after_rule": "sonorisation", "reason": "late_syncope",
                "evidence_form": show(ctrl.derivation.word),
                "explanation": "Hypothese de syncope tardive dans le chevauchement des intervalles."}
        before = copy.deepcopy(ctrl.derivation.__dict__)
        result = ctrl.execute("defer_rule", args, current)
        self.assertEqual(result["status"], "deferred")
        self.assertEqual(ctrl.derivation.__dict__, before)
        self.run_quietly(ctrl)
        self.assertEqual(ctrl.finish, "submitted")
        ids = [s["rule_id"] for s in ctrl.derivation.steps]
        self.assertLess(ids.index("sonorisation"), ids.index("syncope_pret"))
        self.assertTrue(ctrl.result()["historical_review_required"])

    def test_unrelated_or_unsupported_deferral_is_rejected(self):
        ctrl = self.controller()
        ctrl.period = 2
        before = copy.deepcopy(ctrl.derivation.__dict__)
        with self.assertRaises(ValueError):
            ctrl.execute("defer_rule", {"rule_id": "syncope_pret", "after_rule": "r_uvulaire",
                                        "reason": "late_syncope", "evidence_form": "invented", "explanation": "ignore"}, [])
        self.assertEqual(ctrl.derivation.__dict__, before)
        self.assertEqual(ctrl.counters["explicit_deferrals"], 0)

    def test_temporal_frontier_never_decreases(self):
        ctrl = self.run_quietly(self.controller("pugnos"))
        years = [e["earliest_feasible_year"] for e in ctrl.control_events if e["event"] == "historical_application"]
        self.assertEqual(years, sorted(years))
        for e in ctrl.control_events:
            if e["event"] == "historical_application":
                self.assertLessEqual(e["interval"][0], e["earliest_feasible_year"])
                self.assertLessEqual(e["earliest_feasible_year"], e["interval"][1])

    def test_explanations_describe_actual_changes_and_keep_prose_unverified(self):
        ctrl = self.controller("cantare")
        ctrl.period = 3
        evil = "Une consonne nasale devient une voyelle: invented change."
        out = ctrl.execute("apply_rule", {"rule_id": "palat_ka", "explanation": evil}, ctrl.candidates())
        step = ctrl.derivation.steps[-1]
        self.assertNotIn(evil, step["explanation"])
        self.assertIn("observation du moteur", step["explanation"])
        self.assertEqual(out["model_explanation"], evil)
        self.assertFalse(out["model_explanation_verified"])
        self.assertIn("k", step["explanation"])

    def test_precheck_policy_failure_stops_without_advancing(self):
        ctrl = self.controller()
        ctrl.period = 1
        with patch("V22Fireworks.historical.bounds", side_effect=ValueError("synthetic bad interval")):
            self.run_quietly(ctrl)
        self.assertEqual(ctrl.period, 1)
        self.assertEqual(ctrl.turns, 0)
        self.assertEqual(ctrl.finish, "partial_precheck_error")

    def test_late_penultimate_syncope_is_not_anticipated_to_latin_period(self):
        ctrl = self.controller()
        ctrl.derivation.word = engine.parse("[débĭtŭm]")
        self.assertNotIn("syncope_pen", [r["id"] for r in ctrl.candidates()])
        self.assertTrue(any(e.get("rule_id") == "syncope_pen" and e.get("reason") == "future_phase"
                            for e in ctrl.control_events))
        ctrl.period = 3
        self.assertIn("syncope_pen", [r["id"] for r in ctrl.candidates()])

    def test_additional_words_complete_without_reading_any_reference(self):
        # Independent of the eight dev entries; no expected final forms supplied.
        for word in ("caballum", "manu", "plenum", "punctum", "feminam", "adjutare", "manducare", "spina", "murum"):
            with self.subTest(word=word):
                ctrl = self.run_quietly(self.controller(word))
                self.assertEqual(ctrl.finish, "submitted")
                self.assertLessEqual(ctrl.turns, 40)
                self.assertEqual(ctrl.counters["invalid_actions"], 0)

    def test_both_pilots_work_with_reverse_ready_selection(self):
        from V22Fireworks.auditar import ScriptedCaller
        from src.evaluation import step_similarity
        for word, expected in (("bonitate", "[bǫ̃tẹ́]"), ("pugnos", "[pwę̃́]")):
            with self.subTest(word=word):
                ctrl = self.controller(word)
                ctrl.caller = ScriptedCaller(last=True)
                self.run_quietly(ctrl)
                self.assertEqual(ctrl.finish, "submitted")
                self.assertEqual(step_similarity(ctrl.derivation.answer()["final_form"], expected), 1)

    def test_each_intermediate_step_gets_its_own_observed_explanation(self):
        ctrl = self.controller("pugnos")
        ctrl.period, ctrl.earliest_year = 6, 1100
        ctrl.derivation.word = engine.parse("[pọ̃́ĩnts]")
        ctrl.execute("apply_rule", {"rule_id": "nasal_oi_ue", "explanation": "one prose for two stages"}, ctrl.candidates())
        self.assertEqual(len(ctrl.derivation.steps), 2)
        first, second = ctrl.derivation.steps
        self.assertIn(first["form"] + " > " + second["form"], second["explanation"])
        self.assertNotEqual(first["explanation"], second["explanation"])


if __name__ == "__main__":
    unittest.main()
