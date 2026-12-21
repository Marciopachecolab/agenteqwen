"""Testes isolados da V2.1; transportes simulados, sem API externa."""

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
PROJECT = ROOT / "V21Fireworks"
sys.path.insert(0, str(PROJECT))
sys.path.insert(1, str(ROOT))

import executar_V21Fireworks as launcher
from V21Fireworks.controlado import (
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
        with patch("V21Fireworks.controlado.classify_rule", side_effect=EligibilityError("synthetic precheck failure")):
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
        self.assertEqual(config["variant"], "V2.1Fireworks")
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
                self.assertEqual(path.read_bytes(), (ROOT / "V2fireworks" / path.relative_to(PROJECT)).read_bytes(), str(path))
        self.assertTrue(Path(engine.__file__).resolve().is_relative_to(PROJECT))

    def test_v2_reference_sources_are_preserved(self):
        manifest = json.loads((PROJECT / "referencia_v2.json").read_text(encoding="utf-8"))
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


if __name__ == "__main__":
    unittest.main()
