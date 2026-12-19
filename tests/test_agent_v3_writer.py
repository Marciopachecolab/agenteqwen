"""Integration tests for the isolated V3 writer experiment."""

import importlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import src.agent_boost as agent_v1
import src.agent_boost_v2 as agent_v2
import src.run as runner
from src.tools import rules_v3


SPEC = importlib.util.find_spec("src.agent_boost_v3_writer")
agent = importlib.import_module("src.agent_boost_v3_writer") if SPEC else None
ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs" / "qwen8b_boost_v3_writer.json"


class AvailabilityTests(unittest.TestCase):
    def test_experimental_agent_exists(self):
        self.assertIsNotNone(agent, "the isolated agent has not been implemented")

    def test_experimental_config_exists(self):
        self.assertTrue(CONFIG.is_file(), "the isolated config has not been implemented")


@unittest.skipIf(agent is None, "experimental agent not implemented")
class AgentTests(unittest.TestCase):
    def test_invalid_classifier_schema_retries_instead_of_crashing(self):
        responses = iter([
            {"latin_form": "[kópĭta]", "accent_justification": "accent initial"},
            {"rules": None},
            {"rules": []},
        ])

        def fake_call(*args, **kwargs):
            return {
                "content": json.dumps(next(responses), ensure_ascii=False),
                "reasoning": None,
                "finish_reason": "stop",
                "usage": {},
            }

        pool = [{"id": "syncope_pen", "change": "V > Ø", "conditions": "atone", "date": "Ier s."}]
        with (
            patch.object(agent, "latin_form", return_value=[]),
            patch.object(agent, "centuries", return_value=[(0, 99)]),
            patch.object(agent, "rules_for", return_value=pool),
            patch.object(agent, "_call_raw_with_retry", side_effect=fake_call),
        ):
            result = agent.solve(
                [{"role": "system", "content": "test"}],
                "qwen3-vl:8b",
                "http://localhost:11434",
                "",
                False,
                {"num_ctx": 3072},
                "synthetic > synthetic",
            )
        self.assertEqual(result["finish"], "completed")
        self.assertEqual(result["diagnostics"]["classifier_invalid_responses"], 1)
        self.assertEqual(len(result["trace"]), 3)

    def test_exhausted_invalid_classifier_marks_prediction_incomplete(self):
        responses = iter([
            {"latin_form": "[kópĭta]", "accent_justification": "accent initial"},
            {"rules": None},
            {"rules": None},
        ])

        def fake_call(*args, **kwargs):
            return {
                "content": json.dumps(next(responses), ensure_ascii=False),
                "reasoning": None,
                "finish_reason": "stop",
                "usage": {},
            }

        pool = [{"id": "syncope_pen", "change": "V > Ø", "conditions": "atone", "date": "Ier s."}]
        with (
            patch.object(agent, "latin_form", return_value=[]),
            patch.object(agent, "centuries", return_value=[(0, 99), (100, 199)]),
            patch.object(agent, "rules_for", return_value=pool),
            patch.object(agent, "_call_raw_with_retry", side_effect=fake_call),
        ):
            result = agent.solve(
                [{"role": "system", "content": "test"}],
                "qwen3-vl:8b",
                "http://localhost:11434",
                "",
                False,
                {"num_ctx": 3072},
                "synthetic > synthetic",
            )
        self.assertEqual(result["finish"], "incomplete")
        self.assertEqual(result["diagnostics"]["classifier_invalid_responses"], 2)
        self.assertEqual(result["diagnostics"]["classifier_failed_periods"], ["Ier s."])

    def test_classifier_reasons_and_latin_justification_are_bounded(self):
        import src.agent_steps as steps

        reason = agent._classify_schema(["syncope_pen"])["properties"]["rules"]["items"]["properties"]["reason"]
        self.assertGreater(reason["maxLength"], 0)
        justification = agent.LATIN_SCHEMA_V3["properties"]["accent_justification"]
        self.assertGreater(justification["maxLength"], 0)
        self.assertNotIn("maxLength", steps.LATIN_SCHEMA["properties"]["accent_justification"])

    def test_writer_flow_uses_no_unreviewed_examples_or_condition_gates(self):
        prompts = []

        def fake_call(*args, **kwargs):
            prompts.append(kwargs["prompt"])
            required = kwargs["schema"]["required"]
            if "latin_form" in required:
                answer = {"latin_form": "[kópĭta]", "accent_justification": "accent initial"}
            elif "rules" in required:
                answer = {"rules": [{"rule_id": "syncope_pen", "reason": "voyelle atone"}]}
            else:
                answer = {
                    "possible": True,
                    "edits": [{"son": 4, "ancien": "ĭ", "nouveau": ""}],
                    "explanation": "voyelle pénultième supprimée",
                }
            return {
                "content": json.dumps(answer, ensure_ascii=False),
                "reasoning": None,
                "finish_reason": "stop",
                "usage": {"prompt_tokens": 30, "completion_tokens": 10},
            }

        pool = [{
            "id": "syncope_pen",
            "change": "V > Ø",
            "conditions": "voyelle pénultième atone",
            "date": "Ier s.",
            "example": "DO_NOT_SEND_UNREVIEWED_EXAMPLE",
        }]
        with (
            patch.object(agent, "latin_form", return_value=[]),
            patch.object(agent, "centuries", return_value=[(0, 99)]),
            patch.object(agent, "rules_for", return_value=pool),
            patch.object(agent, "_call_raw_with_retry", side_effect=fake_call),
            patch("src.tools.conditions.can_change", side_effect=AssertionError("unsafe gate used")),
            patch("src.tools.conditions.check_conditions", side_effect=AssertionError("unsafe gate used")),
        ):
            result = agent.solve(
                [{"role": "system", "content": "test"}],
                "qwen3-vl:8b",
                "http://localhost:11434",
                "",
                False,
                {"num_ctx": 3072},
                "synthetic > synthetic",
            )
        self.assertEqual(result["prediction"]["final_form"], "[kópta]")
        self.assertEqual(result["diagnostics"]["writer_outcomes"]["accepted"], 1)
        self.assertEqual(result["diagnostics"]["rules_source"], "src/tools/rules_v3.csv")
        self.assertEqual(result["diagnostics"]["rule_filters"], "disabled")
        self.assertEqual(len(prompts), 3)
        self.assertTrue(all("DO_NOT_SEND_UNREVIEWED_EXAMPLE" not in p for p in prompts))
        self.assertTrue(all("animam" not in p for p in prompts))

    def test_sound_filter_is_applied_to_the_classifier_pool(self):
        schemas = []

        def fake_call(*args, **kwargs):
            schemas.append(kwargs["schema"])
            required = kwargs["schema"]["required"]
            if "latin_form" in required:
                answer = {"latin_form": "[kópĭta]", "accent_justification": "accent initial"}
            elif "rules" in required:
                answer = {"rules": []}
            else:
                raise AssertionError("the writer must not run for an empty plan")
            return {"content": json.dumps(answer, ensure_ascii=False), "reasoning": None,
                    "finish_reason": "stop", "usage": {}}

        pool = [
            {"id": "syncope_pen", "change": "V > Ø", "conditions": "atone", "date": "Ier s."},
            {"id": "palat_ky", "change": "k + y > k̮", "conditions": "k devant yod", "date": "IIe s."},
        ]
        with (
            patch.object(agent, "latin_form", return_value=[]),
            patch.object(agent, "centuries", return_value=[(0, 99)]),
            patch.object(agent, "rules_for", return_value=pool),
            patch.object(agent, "_call_raw_with_retry", side_effect=fake_call),
        ):
            result = agent.solve(
                [{"role": "system", "content": "test"}],
                "qwen3-vl:8b",
                "http://localhost:11434",
                "",
                False,
                {"num_ctx": 3072},
                "synthetic > synthetic",
                filter_rules=True,
            )
        enum = schemas[1]["properties"]["rules"]["items"]["properties"]["rule_id"]["enum"]
        self.assertEqual(enum, ["syncope_pen"])
        self.assertEqual(result["diagnostics"]["rule_filters"], "sound_presence+position")

    def test_latin_form_follows_the_transcription_rules_of_chapter_1(self):
        # Léonard ch. 1: n before k, g is [ṅ]; qu, gu (consonantal u) are kw, gw.
        cases = [
            ("[sánktu]", "[sáṅktu]", ["n > ṅ"]),
            ("[língu̯a]", "[líṅgwa]", ["n > ṅ", "gu̯ > gw"]),
            ("[ku̯átro]", "[kwátro]", ["ku̯ > kw"]),
            ("[kantā́rĕ]", "[kantā́rĕ]", []),
            ("[pún̮ẹt]", "[pún̮ẹt]", []),
        ]
        for before, after, changes in cases:
            with self.subTest(form=before):
                self.assertEqual(agent.normalize_latin(before), (after, changes))

    def test_latin_normalisation_is_recorded(self):
        def fake_call(*args, **kwargs):
            required = kwargs["schema"]["required"]
            if "latin_form" in required:
                answer = {"latin_form": "[sánktu]", "accent_justification": "accent"}
            else:
                answer = {"rules": []}
            return {"content": json.dumps(answer, ensure_ascii=False), "reasoning": None,
                    "finish_reason": "stop", "usage": {}}

        with (
            patch.object(agent, "latin_form", return_value=[]),
            patch.object(agent, "centuries", return_value=[(0, 99)]),
            patch.object(agent, "rules_for", return_value=[
                {"id": "kg_preconson", "change": "kt > yt", "conditions": "k implosif", "date": "IIIe s."}]),
            patch.object(agent, "_call_raw_with_retry", side_effect=fake_call),
        ):
            result = agent.solve(
                [{"role": "system", "content": "test"}], "qwen3-vl:8b",
                "http://localhost:11434", "", False, {"num_ctx": 3072}, "synthetic > synthetic",
            )
        self.assertEqual(result["prediction"]["latin_form"], "[sáṅktu]")
        self.assertEqual(result["diagnostics"]["latin_normalized"], ["n > ṅ"])

    def test_position_filter_drops_rules_whose_position_cannot_be_met(self):
        schemas = []

        def fake_call(*args, **kwargs):
            schemas.append(kwargs["schema"])
            required = kwargs["schema"]["required"]
            if "latin_form" in required:
                answer = {"latin_form": "[nígrŭ]", "accent_justification": "paroxyton"}
            elif "rules" in required:
                answer = {"rules": []}
            else:
                raise AssertionError("the writer must not run for an empty plan")
            return {"content": json.dumps(answer, ensure_ascii=False), "reasoning": None,
                    "finish_reason": "stop", "usage": {}}

        # A paroxytone has no atonic penultimate vowel: syncope_pen can never apply.
        pool = [
            {"id": "syncope_pen", "change": "V > Ø", "conditions": "pénultième", "date": "Ier s."},
            {"id": "amuis_fin", "change": "V > Ø", "conditions": "finale", "date": "VIIe s."},
        ]
        with (
            patch.object(agent, "latin_form", return_value=[]),
            patch.object(agent, "centuries", return_value=[(0, 99)]),
            patch.object(agent, "rules_for", return_value=pool),
            patch.object(agent, "_call_raw_with_retry", side_effect=fake_call),
        ):
            result = agent.solve(
                [{"role": "system", "content": "test"}], "qwen3-vl:8b",
                "http://localhost:11434", "", False, {"num_ctx": 3072}, "synthetic > synthetic",
                filter_rules=True,
            )
        enum = schemas[1]["properties"]["rules"]["items"]["properties"]["rule_id"]["enum"]
        self.assertEqual(enum, ["amuis_fin"])
        self.assertEqual(result["diagnostics"]["rule_filters"], "sound_presence+position")

    def test_chosen_rules_are_rechecked_on_the_form_after_each_step(self):
        writer_calls = []

        def fake_call(*args, **kwargs):
            required = kwargs["schema"]["required"]
            if "latin_form" in required:
                answer = {"latin_form": "[mĕ́dĭŭ]", "accent_justification": "proparoxyton"}
            elif "rules" in required:
                answer = {"rules": [{"rule_id": "syncope_pen", "reason": "ĭ"},
                                    {"rule_id": "hiatus_y_w", "reason": "ĭ"}]}
            else:
                writer_calls.append(kwargs["prompt"])
                answer = {"possible": True, "edits": [{"son": 4, "ancien": "ĭ", "nouveau": ""}],
                          "explanation": "ĭ supprimé"}
            return {"content": json.dumps(answer, ensure_ascii=False), "reasoning": None,
                    "finish_reason": "stop", "usage": {}}

        pool = [
            {"id": "syncope_pen", "change": "V > Ø", "conditions": "pénultième", "date": "Ier s."},
            {"id": "hiatus_y_w", "change": "ĭ, ĕ > y ; ŭ > w", "conditions": "hiatus", "date": "Ier s."},
        ]
        with (
            patch.object(agent, "latin_form", return_value=[]),
            patch.object(agent, "centuries", return_value=[(0, 99)]),
            patch.object(agent, "rules_for", return_value=pool),
            patch.object(agent, "_call_raw_with_retry", side_effect=fake_call),
        ):
            result = agent.solve(
                [{"role": "system", "content": "test"}], "qwen3-vl:8b",
                "http://localhost:11434", "", False, {"num_ctx": 3072}, "synthetic > synthetic",
                filter_rules=True,
            )
        # After [mĕ́dĭŭ] > [mĕ́dŭ] no vowel is in hiatus: hiatus_y_w is not sent to the writer.
        self.assertEqual(len(writer_calls), 1)
        self.assertEqual(result["prediction"]["final_form"], "[mĕ́dŭ]")
        self.assertEqual(result["diagnostics"]["writer_outcomes"].get("no_longer_applicable"), 1)

    def test_rule_is_not_written_before_the_rule_it_follows(self):
        def fake_call(*args, **kwargs):
            required = kwargs["schema"]["required"]
            if "latin_form" in required:
                answer = {"latin_form": "[k̮ẹ́ra]", "accent_justification": "accent"}
            elif "rules" in required:
                answer = {"rules": [{"rule_id": "dental_ka", "reason": "k̮"}]}
            else:
                raise AssertionError("dental_ka must not be written without palat_ka")
            return {"content": json.dumps(answer, ensure_ascii=False), "reasoning": None,
                    "finish_reason": "stop", "usage": {}}

        pool = [{"id": "dental_ka", "change": "k̮ > t̮", "conditions": "k̮ issu de k + a", "date": "Ve s."}]
        with (
            patch.object(agent, "latin_form", return_value=[]),
            patch.object(agent, "centuries", return_value=[(400, 499)]),
            patch.object(agent, "rules_for", return_value=pool),
            patch.object(agent, "_call_raw_with_retry", side_effect=fake_call),
        ):
            result = agent.solve(
                [{"role": "system", "content": "test"}], "qwen3-vl:8b",
                "http://localhost:11434", "", False, {"num_ctx": 3072}, "synthetic > synthetic",
            )
        self.assertEqual(result["prediction"]["final_form"], "[k̮ẹ́ra]")
        self.assertEqual(result["diagnostics"]["writer_outcomes"].get("origin_missing"), 1)

    @staticmethod
    def _repeat_run(accept_hiatus: bool) -> tuple[list, dict]:
        """Two centuries offering syncope_pen; the writer always declines it."""
        writer_rules = []

        def fake_call(*args, **kwargs):
            required = kwargs["schema"]["required"]
            if "latin_form" in required:
                answer = {"latin_form": "[mĕ́dĭŭ]", "accent_justification": "proparoxyton"}
            elif "rules" in required:
                ids = kwargs["schema"]["properties"]["rules"]["items"]["properties"]["rule_id"]["enum"]
                answer = {"rules": [{"rule_id": rule_id, "reason": "test"} for rule_id in ids
                                    if accept_hiatus or rule_id == "syncope_pen"]}
            else:
                rule_id = kwargs["prompt"].split("Règle ", 1)[1].split(" ", 1)[0]
                writer_rules.append(rule_id)
                if rule_id == "hiatus_y_w":
                    answer = {"possible": True, "edits": [{"son": 4, "ancien": "ĭ", "nouveau": "y"}],
                              "explanation": "ĭ > y"}
                else:
                    answer = {"possible": False, "edits": [], "explanation": "non"}
            return {"content": json.dumps(answer, ensure_ascii=False), "reasoning": None,
                    "finish_reason": "stop", "usage": {}}

        pool = [
            {"id": "syncope_pen", "change": "V > Ø", "conditions": "pénultième", "date": "Ier s."},
            {"id": "hiatus_y_w", "change": "ĭ, ĕ > y ; ŭ > w", "conditions": "hiatus", "date": "Ier s."},
        ]
        with (
            patch.object(agent, "latin_form", return_value=[]),
            patch.object(agent, "centuries", return_value=[(0, 99), (100, 199)]),
            patch.object(agent, "rules_for", side_effect=lambda start, end, used: [
                rule for rule in pool if rule["id"] not in used]),
            patch.object(agent, "_call_raw_with_retry", side_effect=fake_call),
        ):
            result = agent.solve(
                [{"role": "system", "content": "test"}], "qwen3-vl:8b",
                "http://localhost:11434", "", False, {"num_ctx": 3072}, "synthetic > synthetic",
            )
        return writer_rules, result["diagnostics"]["writer_outcomes"]

    def test_rule_that_failed_on_the_same_form_is_skipped(self):
        writer_rules, outcomes = self._repeat_run(accept_hiatus=False)
        self.assertEqual(writer_rules, ["syncope_pen"])
        self.assertEqual(outcomes.get("skipped_repeat"), 1)

    def test_rule_that_failed_is_tried_again_once_the_form_changes(self):
        writer_rules, outcomes = self._repeat_run(accept_hiatus=True)
        self.assertEqual(writer_rules.count("syncope_pen"), 2)
        self.assertIsNone(outcomes.get("skipped_repeat"))

    def test_fewshot_corpus_cannot_be_enabled(self):
        with self.assertRaisesRegex(ValueError, "few-shot"):
            agent.solve(
                [{"role": "system", "content": "test"}],
                "qwen3-vl:8b",
                "http://localhost:11434",
                "",
                False,
                {"num_ctx": 3072},
                "synthetic > synthetic",
                jury_corpus="data/dataset/phonetics/test.json",
                jury_k=2,
            )

    def test_config_uses_isolated_agent_and_no_dataset_examples(self):
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
        self.assertEqual(config["agent"], "boost_v3_writer")
        self.assertEqual(config["model"], "qwen3-vl:8b")
        self.assertEqual(config["extra"]["num_ctx"], 3072)
        self.assertTrue(config["filter_rules"])
        self.assertEqual(config["jury_k"], 0)
        self.assertNotIn("jury_corpus", config)
        self.assertEqual(config["best_of_n"], 1)

    def test_run_dispatches_to_experimental_agent(self):
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
        prediction = {"latin_form": "[kópĭta]", "steps": [], "final_form": "[kópĭta]"}
        result = {"prediction": prediction, "trace": [], "diagnostics": {}}
        args = SimpleNamespace(retries=1, retry_errors=False, workers=1)
        with tempfile.TemporaryDirectory(prefix="agent-writer-test-") as directory:
            root = Path(directory)
            data = root / "data" / "dataset" / "phonetics"
            data.mkdir(parents=True)
            (data / "dev.json").write_text(
                json.dumps([{"id": "synthetic", "etymon": "test", "text_form": "test"}]),
                encoding="utf-8",
            )
            with (
                patch.object(runner, "ROOT", root),
                patch.object(runner, "RUNS", root / "runs"),
                patch.object(runner, "build_messages", return_value=[{"content": "test"}]),
                patch.object(runner, "evaluate_files") as legacy_evaluate,
                patch("src.evaluation_v3.evaluate_files") as v3_evaluate,
                patch("src.agent.solve", side_effect=AssertionError("generic agent must not run")),
                patch.object(agent, "solve", return_value=result) as solve,
            ):
                runner.run_once(config, "dev", 1, args)
            solve.assert_called_once()
            legacy_evaluate.assert_not_called()
            v3_evaluate.assert_called_once()
            self.assertTrue(solve.call_args.kwargs["filter_rules"])
            self.assertEqual(solve.call_args.kwargs["jury_k"], 0)

    def test_run_does_not_evaluate_an_incomplete_v3_prediction(self):
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
        config["convert_ipa"] = False
        partial = {"latin_form": "[kópĭta]", "steps": [], "final_form": "[kópĭta]"}
        result = {"prediction": partial, "trace": [], "diagnostics": {}, "finish": "incomplete"}
        args = SimpleNamespace(retries=1, retry_errors=False, workers=1)
        with tempfile.TemporaryDirectory(prefix="agent-writer-test-") as directory:
            root = Path(directory)
            data = root / "data" / "dataset" / "phonetics"
            data.mkdir(parents=True)
            (data / "dev.json").write_text(
                json.dumps([{"id": "synthetic", "etymon": "test", "text_form": "test"}]),
                encoding="utf-8",
            )
            with (
                patch.object(runner, "ROOT", root),
                patch.object(runner, "RUNS", root / "runs"),
                patch.object(runner, "build_messages", return_value=[{"content": "test"}]),
                patch.object(runner, "evaluate_files") as evaluate,
                patch("src.evaluation_v3.evaluate_files") as v3_evaluate,
                patch.object(agent, "solve", return_value=result),
            ):
                run_dir = runner.run_once(config, "dev", 1, args)
            response_file = run_dir / "dev_responses.jsonl"
            recorded = json.loads(response_file.read_text(encoding="utf-8"))
            self.assertIsNone(recorded["prediction"])
            self.assertEqual(recorded["partial_prediction"], partial)
            self.assertTrue(recorded["error"])
            evaluate.assert_not_called()
            v3_evaluate.assert_not_called()

    def test_each_v3_execution_gets_its_own_folder_and_manifest(self):
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
        config["convert_ipa"] = False
        prediction = {"latin_form": "[kópĭta]", "steps": [], "final_form": "[kópĭta]"}
        result = {"prediction": prediction, "trace": [], "diagnostics": {}, "finish": "completed"}
        args = SimpleNamespace(retries=1, retry_errors=False, workers=1)
        with tempfile.TemporaryDirectory(prefix="agent-writer-test-") as directory:
            root = Path(directory)
            data = root / "data" / "dataset" / "phonetics"
            data.mkdir(parents=True)
            (data / "dev.json").write_text(
                json.dumps([{"id": "synthetic", "etymon": "test", "text_form": "test"}]),
                encoding="utf-8",
            )
            with (
                patch.object(runner, "ROOT", root),
                patch.object(runner, "RUNS", root / "runs"),
                patch.object(runner, "build_messages", return_value=[{"content": "test"}]),
                patch("src.evaluation_v3.evaluate_files") as v3_evaluate,
                patch.object(agent, "solve", return_value=result),
            ):
                first = runner.run_once(config, "dev", 1, args)
                second = runner.run_once(config, "dev", 1, args)
            parent = root / "runs" / "agent" / config["name"]
            self.assertNotEqual(first, second)
            self.assertEqual(first.parent, parent)
            self.assertEqual(second.parent, parent)
            self.assertFalse((parent / "dev_responses.jsonl").exists())
            for run_dir in (first, second):
                manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
                self.assertEqual(manifest["rules_source"], "src/tools/rules_v3.csv")
                self.assertEqual(manifest["rules_sha256"], rules_v3.SHA256)
                self.assertEqual(manifest["split"], "dev")
                self.assertEqual(manifest["config"]["agent"], "boost_v3_writer")
                self.assertEqual(len(manifest["config_sha256"]), 64)
                self.assertIn("src/agent_boost_v3_writer.py", manifest["code_sha256"])
                self.assertTrue((run_dir / "dev_responses.jsonl").exists())
            self.assertEqual(
                [call.args[1].parent for call in v3_evaluate.call_args_list], [first, second]
            )

    def test_v3_repeats_share_one_folder_and_summary(self):
        config_path = CONFIG
        with tempfile.TemporaryDirectory(prefix="agent-writer-test-") as directory:
            root = Path(directory)
            calls = []

            def fake_run_once(config, split, run, args, out_dir=None):
                calls.append((run, out_dir))
                return out_dir

            with (
                patch.object(runner, "ROOT", root),
                patch.object(runner, "RUNS", root / "runs"),
                patch.object(runner, "run_once", side_effect=fake_run_once),
                patch.object(runner, "write_runs_summary") as summary,
                patch("sys.argv", ["run", str(config_path), "--repeats", "2"]),
            ):
                runner.main()
            self.assertEqual([run for run, _ in calls], [1, 2])
            self.assertIsNotNone(calls[0][1])
            self.assertEqual(calls[0][1], calls[1][1])
            summary.assert_called_once_with(calls[0][1], "dev")
            self.assertTrue((calls[0][1] / "manifest.json").exists())

    def test_resume_reuses_only_a_matching_run_folder(self):
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory(prefix="agent-writer-test-") as directory:
            root = Path(directory)
            with patch.object(runner, "ROOT", root), patch.object(runner, "RUNS", root / "runs"):
                folder = runner.new_v3_run_dir(config, "dev")
                self.assertEqual(runner.verify_resume(folder, config, "dev"), folder)
                changed = {**config, "extra": {**config["extra"], "temperature": 0.7}}
                with self.assertRaises(SystemExit) as raised:
                    runner.verify_resume(folder, changed, "dev")
                self.assertIn("config", str(raised.exception))
                with self.assertRaises(SystemExit) as raised:
                    runner.verify_resume(folder, config, "test")
                self.assertIn("split", str(raised.exception))
                manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
                manifest["rules_sha256"] = "0" * 64
                (folder / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
                with self.assertRaises(SystemExit) as raised:
                    runner.verify_resume(folder, config, "dev")
                self.assertIn("rules", str(raised.exception))

    def test_resume_option_passes_the_existing_folder_to_run_once(self):
        folder = Path("C:/fake/existing_run")
        with (
            patch.object(runner, "verify_resume", return_value=folder) as verify,
            patch.object(runner, "run_once") as run,
            patch.object(runner, "write_runs_summary"),
            patch("sys.argv", ["run", str(CONFIG), "--resume", str(folder)]),
        ):
            runner.main()
        verify.assert_called_once()
        run.assert_called_once()
        self.assertEqual(run.call_args.kwargs["out_dir"], folder)

    def test_resumed_folder_does_not_ask_answered_words_again(self):
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
        config["convert_ipa"] = False
        prediction = {"latin_form": "[kópĭta]", "steps": [], "final_form": "[kópĭta]"}
        result = {"prediction": prediction, "trace": [], "diagnostics": {}, "finish": "completed"}
        args = SimpleNamespace(retries=1, retry_errors=False, workers=1)
        with tempfile.TemporaryDirectory(prefix="agent-writer-test-") as directory:
            root = Path(directory)
            data = root / "data" / "dataset" / "phonetics"
            data.mkdir(parents=True)
            (data / "dev.json").write_text(
                json.dumps([
                    {"id": "done", "etymon": "test", "text_form": "test"},
                    {"id": "pending", "etymon": "other", "text_form": "other"},
                ]),
                encoding="utf-8",
            )
            with patch.object(runner, "ROOT", root), patch.object(runner, "RUNS", root / "runs"):
                folder = runner.new_v3_run_dir(config, "dev")
            (folder / "dev_responses.jsonl").write_text(
                json.dumps({"id": "done", "prediction": prediction}) + "\n", encoding="utf-8"
            )
            with (
                patch.object(runner, "ROOT", root),
                patch.object(runner, "RUNS", root / "runs"),
                patch.object(runner, "build_messages", return_value=[{"content": "test"}]),
                patch("src.evaluation_v3.evaluate_files"),
                patch.object(agent, "solve", return_value=result) as solve,
            ):
                runner.run_once(config, "dev", 1, args, out_dir=folder)
            solve.assert_called_once()
            self.assertIn("other", solve.call_args.kwargs["word"])

    def test_existing_v1_and_v2_dispatch_remains_unchanged(self):
        prediction = {"latin_form": "[kópĭta]", "steps": [], "final_form": "[kópĭta]"}
        result = {"prediction": prediction, "trace": [], "diagnostics": {}}
        args = SimpleNamespace(retries=1, retry_errors=False, workers=1)
        with tempfile.TemporaryDirectory(prefix="agent-writer-test-") as directory:
            root = Path(directory)
            data = root / "data" / "dataset" / "phonetics"
            data.mkdir(parents=True)
            (data / "dev.json").write_text(
                json.dumps([{"id": "synthetic", "etymon": "test", "text_form": "test"}]),
                encoding="utf-8",
            )
            for agent_id, module in (("boost", agent_v1), ("boost_v2", agent_v2)):
                with self.subTest(agent=agent_id):
                    config = {
                        "name": agent_id,
                        "agent": agent_id,
                        "output": "agent",
                        "provider": "ollama",
                        "convert_ipa": False,
                    }
                    with (
                        patch.object(runner, "ROOT", root),
                        patch.object(runner, "RUNS", root / "runs"),
                        patch.object(runner, "build_messages", return_value=[{"content": "test"}]),
                        patch.object(runner, "evaluate_files"),
                        patch("src.agent.solve", side_effect=AssertionError("generic agent must not run")),
                        patch.object(module, "solve", return_value=result) as solve,
                    ):
                        runner.run_once(config, "dev", 1, args)
                    solve.assert_called_once()


if __name__ == "__main__":
    unittest.main()
