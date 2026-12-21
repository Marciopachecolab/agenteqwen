import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(1, str(ROOT / "qwen14/projeto_093a6d8"))

import executar_qwen_fireworks_controlado as launcher
from fireworks.controlado import Caller, Controller, PERIODS, fingerprint, run_folder, status_summary
from src.client import HTTPError


def response(name, args):
    return {"content": "", "reasoning": None, "tool_calls": [{"id": "test-call", "name": name,
            "arguments": json.dumps(args)}], "usage": {"prompt_tokens": 10, "completion_tokens": 2},
            "finish_reason": "tool_calls"}


class ControlledTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.config = {"name": "controlled_test", "model": "test-deployment", "base_url": "https://invalid.example/v1",
                       "extra": {}, "max_turns": 40, "http_retries": 1, "word_attempts": 1}
        self.entry = {"id": "test", "etymon": "cantare", "text_form": "chanter"}

    def controller(self):
        return Controller(self.entry, self.config, None)

    def test_periods_cover_years_without_overlap(self):
        self.assertEqual(PERIODS[0], (-1000, -1))
        self.assertEqual(PERIODS[-1], (2000, 2099))
        self.assertTrue(all(left[1] + 1 == right[0] for left, right in zip(PERIODS, PERIODS[1:])))

    def test_submit_rejected_before_coverage_and_after_coverage_allowed(self):
        ctrl = self.controller()
        ctrl.execute("choose_latin", {"index": 0}, [])
        with self.assertRaisesRegex(ValueError, "incomplet"):
            ctrl.execute("submit", {}, [])
        ctrl.period = len(PERIODS)
        ctrl.execute("submit", {}, [])
        self.assertEqual(ctrl.finish, "submitted")

    def test_out_of_period_and_repeat_are_blocked(self):
        ctrl = self.controller()
        ctrl.execute("choose_latin", {"index": 0}, [])
        with self.assertRaises(ValueError):
            ctrl.execute("apply_rule", {"rule_id": "palat_ka"}, ctrl.candidates())
        ctrl.period = 1
        rule = next(r for r in ctrl.candidates() if r["id"] == "syncope_pen")
        before = fingerprint(ctrl.derivation)
        out = ctrl.execute("apply_rule", {"rule_id": rule["id"], "explanation": "test"}, ctrl.candidates())
        self.assertEqual(out["status"], "refused")
        self.assertEqual(before, fingerprint(ctrl.derivation))
        self.assertNotIn(rule["id"], [r["id"] for r in ctrl.candidates()])
        with self.assertRaises(ValueError):
            ctrl.execute("apply_rule", {"rule_id": rule["id"]}, ctrl.candidates())

    def test_fingerprint_sees_hidden_quantity(self):
        ctrl = self.controller()
        ctrl.execute("choose_latin", {"index": 0}, [])
        before = fingerprint(ctrl.derivation)
        ctrl.derivation.word[0].q = "synthetic-hidden-change"
        self.assertNotEqual(before, fingerprint(ctrl.derivation))

    def test_pending_rule_prevents_advance_without_mutating_original(self):
        ctrl = self.controller()
        ctrl.execute("choose_latin", {"index": 0}, [])
        ctrl.period = 3  # 400--599, onde palat_ka e elegivel no motor.
        candidates = [r for r in ctrl.candidates() if r["id"] == "palat_ka"]
        self.assertTrue(candidates)
        before = fingerprint(ctrl.derivation)
        with self.assertRaisesRegex(ValueError, "applicables"):
            ctrl.execute("advance_period", {}, candidates)
        self.assertEqual(before, fingerprint(ctrl.derivation))
        self.assertEqual(ctrl.period, 3)

    def test_multiple_tool_calls_do_not_mutate_state(self):
        ctrl = self.controller()
        class FakeCaller:
            def ask(self, *args):
                out = response("choose_latin", {"index": 0})
                out["tool_calls"] *= 2
                return out
        ctrl.caller = FakeCaller()
        ctrl.run()
        self.assertEqual(ctrl.finish, "failed_invalid_actions")
        self.assertIsNone(ctrl.derivation.word)

    def test_all_http_attempts_logged_and_key_redacted(self):
        events = self.base / "calls.jsonl"
        replies = [HTTPError(503, "temporary fake-secret"), response("choose_latin", {"index": 0})]
        def transport(**kwargs):
            item = replies.pop(0)
            if isinstance(item, Exception):
                raise item
            return item
        caller = Caller(self.config, "fake-secret", events, transport, lambda seconds: None)
        caller.ask([], [], "test", 1, 1)
        self.assertEqual(caller.calls, 2)
        self.assertEqual(caller.usage["prompt_tokens"], 10)
        self.assertEqual(caller.unreported_usage, 1)
        saved = events.read_text(encoding="utf-8")
        self.assertNotIn("fake-secret", saved)
        self.assertEqual([json.loads(line)["event"] for line in saved.splitlines()], ["started", "error", "started", "response"])

    def test_status_preserves_requested_denominator(self):
        entries = [{"id": str(i)} for i in range(4)]
        records = [{"id": "0", "finish": "submitted", "prediction": {"x": 1}},
                   {"id": "1", "finish": "partial_max_turns", "prediction": {"x": 1}},
                   {"id": "2", "finish": "failed_max_turns", "prediction": None}]
        result = status_summary(entries, records)
        self.assertEqual(result["requested"], 4)
        self.assertEqual(result["completed"], ["0"])
        self.assertEqual(result["partial"], ["1"])
        self.assertEqual(result["failed"], ["2"])
        self.assertEqual(result["pending"], ["3"])
        self.assertEqual(result["missing_predictions"], ["2", "3"])

    def test_launcher_selects_pilot_and_explicit_settings_without_key_in_files(self):
        with patch.object(launcher, "OUT", self.base):
            folder = launcher.new_run("qwen3:8b", 8, "ligado", ["cantare", "calidum"])
        cfg = json.loads((folder / "config.json").read_text(encoding="utf-8"))
        entries = json.loads((folder / "data/dataset/phonetics/dev.json").read_text(encoding="utf-8"))
        self.assertEqual([e["etymon"] for e in entries], ["cantare", "calidum"])
        self.assertEqual(cfg["extra"]["temperature"], 0.6)
        self.assertFalse(cfg["extra"]["parallel_tool_calls"])
        self.assertEqual(cfg["periods_years"], [list(p) for p in PERIODS])

    def test_fatal_auth_creates_diagnostic_and_leaves_other_words_pending(self):
        with patch.object(launcher, "OUT", self.base):
            folder = launcher.new_run("qwen3:8b", 2, "desligado")
        def rejected(**kwargs):
            raise HTTPError(401, "invalid key")
        with patch.dict(os.environ, {"FIREWORKS_API_KEY": "fake-secret"}):
            code = run_folder(folder, rejected, lambda seconds: None)
        self.assertEqual(code, 1)
        status = json.loads(next(folder.rglob("status.json")).read_text(encoding="utf-8"))
        self.assertEqual(status["requested"], 2)
        self.assertEqual(len(status["failed"]), 1)
        self.assertEqual(len(status["pending"]), 1)
        self.assertEqual(status["api_calls"], 1)
        self.assertEqual(len(next(folder.rglob("dev_attempts.jsonl")).read_text().splitlines()), 1)

    def test_complete_flow_with_fake_model_and_real_local_tools(self):
        config = dict(self.config, max_turns=120)
        holder = {}
        class LocalCaller:
            def ask(self, messages, tools, *args):
                ctrl = holder["controller"]
                names = [t["function"]["name"] for t in tools]
                state = json.loads(messages[1]["content"])
                self_test.assertNotIn("jury_final", state)
                self_test.assertNotIn("final_form", ctrl.entry)
                if "choose_latin" in names:
                    return response("choose_latin", {"index": 0, "explanation": "local test"})
                if "submit" in names:
                    return response("submit", {})
                import copy
                for rule in ctrl.candidates():
                    clone = copy.deepcopy(ctrl.derivation)
                    result = clone.apply({"rule_id": rule["id"], "explanation": "local test"})
                    if result.get("status") == "applied" or result.get("status") == "refused" and fingerprint(clone) != fingerprint(ctrl.derivation):
                        return response("apply_rule", {"rule_id": rule["id"], "explanation": "local test"})
                return response("advance_period", {"explanation": "none eligible"})
        self_test = self
        ctrl = Controller(self.entry, config, LocalCaller())
        holder["controller"] = ctrl
        ctrl.run()
        self.assertEqual(ctrl.finish, "submitted")
        self.assertEqual(ctrl.period, len(PERIODS))
        self.assertGreater(len(ctrl.derivation.steps), 0)

    def test_word_attempts_are_all_persisted_and_evaluated_separately(self):
        with patch.object(launcher, "OUT", self.base):
            folder = launcher.new_run("qwen3:8b", 1, "desligado", word_attempts=2)
        class TwoAttempts(Controller):
            def run(self):
                self.turns = 1
                self.caller.ask([], [], self.entry["id"], self.attempt, 1)
                self.execute("choose_latin", {"index": 0}, [])
                self.period = len(PERIODS)
                self.finish = "partial_max_turns" if self.attempt == 1 else "submitted"
        def transport(**kwargs):
            return response("choose_latin", {"index": 0})
        with patch.dict(os.environ, {"FIREWORKS_API_KEY": "fake-secret"}), \
             patch("fireworks.controlado.Controller", TwoAttempts):
            code = run_folder(folder, transport, lambda seconds: None)
        self.assertEqual(code, 0)
        status = json.loads(next(folder.rglob("status.json")).read_text(encoding="utf-8"))
        self.assertEqual(status["api_calls"], 2)
        self.assertEqual(status["usage_all_attempts"]["prompt_tokens"], 20)
        self.assertEqual(status["final_correct_over_requested"]["requested"], 1)
        self.assertEqual(set(status["evaluations"]), {"all", "completed"})
        attempts = [json.loads(line) for line in next(folder.rglob("dev_attempts.jsonl")).read_text(encoding="utf-8").splitlines()]
        self.assertEqual([r["finish"] for r in attempts], ["partial_max_turns", "submitted"])

    def test_interruption_is_persisted_as_failure_without_prediction(self):
        with patch.object(launcher, "OUT", self.base):
            folder = launcher.new_run("qwen3:8b", 1, "desligado")
        def interrupted(**kwargs):
            raise KeyboardInterrupt()
        with patch.dict(os.environ, {"FIREWORKS_API_KEY": "fake-secret"}):
            code = run_folder(folder, interrupted, lambda seconds: None)
        self.assertEqual(code, 130)
        status = json.loads(next(folder.rglob("status.json")).read_text(encoding="utf-8"))
        self.assertEqual(len(status["failed"]), 1)
        events = [json.loads(line) for line in next(folder.rglob("api_calls.jsonl")).read_text(encoding="utf-8").splitlines()]
        self.assertEqual(events[-1]["event"], "interrupted")


if __name__ == "__main__":
    unittest.main()
