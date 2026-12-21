import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(1, str(ROOT / "V2fireworks"))

import executar_V2fireworks as launcher
from V2fireworks.controlado import Caller, Controller, PERIODS, fingerprint, run_folder, status_summary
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
             patch("V2fireworks.controlado.Controller", TwoAttempts):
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


class MotorV2Tests(unittest.TestCase):
    def test_eight_calibration_finals_with_tool_readings_and_reference_starts(self):
        from src.rule_engine import derive
        from src.evaluation import step_similarity
        dataset = ROOT / "V2fireworks/data/dataset/phonetics/dev.json"
        entries = json.loads(dataset.read_text(encoding="utf-8"))
        self.assertEqual(len(entries), 8)
        for entry in entries:
            for initial in (None, entry["latin_form"]):
                with self.subTest(word=entry["etymon"], initial=initial):
                    result = derive(entry["etymon"], initial)
                    self.assertEqual(step_similarity(result["final_form"], entry["final_form"]), 1.0)
                    self.assertTrue(result["steps"])

    def test_motor_and_tools_are_loaded_from_v2_only(self):
        from src import rule_engine
        from src.tools import derivation, rules, latin, check, rule_filter
        for module in (rule_engine, derivation, rules, latin, check, rule_filter):
            self.assertTrue(Path(module.__file__).resolve().is_relative_to(ROOT / "V2fireworks"))

    def test_late_au_requires_origin_from_l(self):
        from src import rule_engine as engine
        self.assertIsNone(engine.r_au_l_assim(engine.parse("[káu̯]")))
        word = engine.r_vocal_l(engine.parse("[šáłt]"))
        self.assertEqual(word[2].src, "vocal_l")
        word = engine.r_au_l_assim(word)
        self.assertEqual(engine.show(word), "[šáọt]")
        word = engine.r_au_l_velar(word)
        word = engine.r_au_l_monoph(word)
        self.assertEqual(engine.show(word), "[šọ́t]")

    def test_latin_au_remains_separate(self):
        from src import rule_engine as engine
        self.assertEqual(engine.show(engine.r_au_monoph(engine.parse("[káu̯]"))), "[kǫ́]")
        self.assertIsNone(engine.r_au_l_monoph(engine.parse("[káọ]")))

    def test_nasal_we_does_not_become_wa(self):
        from src import rule_engine as engine
        self.assertIsNone(engine.r_we_wa(engine.parse("[pwę̃́]")))
        self.assertEqual(engine.show(engine.r_we_wa(engine.parse("[pwę́]"))), "[pwá]")

    def test_dental_assimilation_does_not_delete_isolated_theta(self):
        from src import rule_engine as engine
        self.assertEqual(engine.show(engine.r_theta_s_t(engine.parse("[áθs]"))), "[áts]")
        self.assertIsNone(engine.r_theta_s_t(engine.parse("[áθ]")))
        self.assertIsNone(engine.r_theta_s_t(engine.parse("[áθsa]")))

    def test_syllables_distinguish_affricate_lateral_and_cluster(self):
        from src import rule_engine as engine
        self.assertTrue(engine.is_open(engine.parse("[pẹtšá]"), 0))
        self.assertFalse(engine.is_open(engine.parse("[mẹl̮ọ́]"), 0))
        self.assertFalse(engine.is_open(engine.parse("[kásta]"), 0))
        self.assertTrue(engine.is_open(engine.parse("[kátra]"), 0))

    def test_geminate_dental_affricate_precedes_depalatalization(self):
        from src import rule_engine as engine
        word = engine.parse("[att͜šá]")
        self.assertIsNone(engine.r_depal(word))
        simplified = engine.r_gemin(word)
        self.assertEqual(engine.show(simplified), "[at͜šá]")
        self.assertEqual(engine.show(engine.r_depal(simplified)), "[atšá]")
        self.assertIsNone(engine.r_gemin(engine.parse("[akt͜šá]")))

    def test_epenthesis_precedes_nasal_depalatalization(self):
        from src import rule_engine as engine
        self.assertIsNone(engine.r_depal(engine.parse("[póyn̮s]")))
        with_t = engine.r_epenth_t(engine.parse("[póyn̮s]"))
        self.assertIn("t", engine.show(with_t))
        self.assertIsNotNone(engine.r_depal(with_t))

    def test_opening_after_restoration_needs_internal_origin(self):
        from src import rule_engine as engine
        self.assertIsNone(engine.r_loi_position_retab(engine.parse("[męyœ̣́R]")))
        word = engine.parse("[męyœ̣́R]")
        word[-1].src = "restored_final"
        self.assertEqual(engine.show(engine.r_loi_position_retab(word)), "[męyœ̨́R]")

    def test_same_date_dependencies_are_respected(self):
        from src import rule_engine as engine
        ids = [row[0] for row in engine.ORDER]
        self.assertLess(ids.index("amuis_fin"), ids.index("gemin"))
        self.assertLess(ids.index("gemin"), ids.index("epenth_t"))
        self.assertLess(ids.index("epenth_t"), ids.index("depal"))
        fake = [("a", {"after": "b"}, 600, 0), ("b", {"after": "a"}, 600, 1)]
        with self.assertRaises(ValueError):
            engine._relative_order(fake)

    def test_catalog_has_code_for_every_non_skipped_rule(self):
        from src import rule_engine as engine
        for rid in engine.TABLE:
            if rid == "syncope_pen":
                self.assertTrue(callable(engine.r_syncope_pen_early))
                self.assertTrue(callable(engine.r_syncope_pen_late))
                continue
            self.assertTrue(rid in engine.SKIPPED or callable(getattr(engine, "r_" + rid, None)), rid)

    def test_affricate_parser_preserves_caron_in_both_unicode_forms(self):
        import unicodedata
        from src import rule_engine as engine
        value = "[at͜šá]"
        for form in ("NFC", "NFD"):
            self.assertEqual(engine.show(engine.parse(unicodedata.normalize(form, value))), value)


if __name__ == "__main__":
    unittest.main()
