"""Regression tests for V3 final-form scoring."""

import importlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


SPEC = importlib.util.find_spec("src.evaluation_v3")
evaluation = importlib.import_module("src.evaluation_v3") if SPEC else None


class AvailabilityTests(unittest.TestCase):
    def test_v3_evaluator_exists(self):
        self.assertIsNotNone(evaluation)


@unittest.skipIf(evaluation is None, "V3 evaluator not implemented")
class V3EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.gold = {
            "id": "synthetic",
            "etymon": "fake",
            "text_form": "fake",
            "latin_form": "[ká]",
            "final_form": "[gó]",
            "steps": [{"forms": ["[ká]"], "period": {"start": 0, "end": 99}}],
        }

    def test_final_form_is_correct_without_any_intermediate_steps(self):
        pred = {"latin_form": "[ká]", "steps": [], "final_form": "[gó]"}
        result = evaluation.score_entry(pred, self.gold)
        self.assertEqual(result["transformations"]["final_form"], 1.0)

    def test_last_step_matching_is_not_a_correct_wrong_final_form(self):
        pred = {
            "latin_form": "[ká]",
            "steps": [{"form": "[ká]", "period": {"start": 0, "end": 99}}],
            "final_form": "[ká]",
        }
        result = evaluation.score_entry(pred, self.gold)
        self.assertEqual(result["transformations"]["final_form"], 0.0)

    def test_score_preserves_notation_penalty(self):
        gold = {**self.gold, "final_form": "[ká]"}
        pred = {
            "id": "synthetic",
            "latin_form": "[ká]",
            "steps": [{"form": "ká", "period": {"start": 0, "end": 99}}],
            "final_form": "[ká]",
        }
        result = evaluation.score_entry(pred, gold)["transformations"]
        self.assertEqual(result["final_form"], 1.0)
        self.assertEqual(result["base_score"], 1.0)
        self.assertEqual(result["score"], 0.9)

    def test_base_score_stays_nonnegative_when_gold_has_no_steps(self):
        gold = {**self.gold, "steps": []}
        pred = {
            "latin_form": "[ká]",
            "steps": [{"form": "[ká]", "period": {"start": 0, "end": 99}}],
            "final_form": "[ká]",
        }
        result = evaluation.score_entry(pred, gold)["transformations"]
        self.assertGreaterEqual(result["base_score"], 0.0)
        self.assertGreaterEqual(result["score"], 0.0)

    def test_v3_evaluation_writes_versioned_metric_and_correct_summary(self):
        pred = {"id": "synthetic", "latin_form": "[ká]", "steps": [], "final_form": "[gó]"}
        with tempfile.TemporaryDirectory(prefix="v3-eval-test-") as directory:
            root = Path(directory)
            gold_path, pred_path = root / "gold.json", root / "dev_predictions.json"
            gold_path.write_text(json.dumps([self.gold], ensure_ascii=False), encoding="utf-8")
            pred_path.write_text(json.dumps([pred], ensure_ascii=False), encoding="utf-8")
            output = evaluation.evaluate_files(gold_path, pred_path)
            persisted = json.loads((root / "dev_evaluation.json").read_text(encoding="utf-8"))
            self.assertTrue((root / "dev_report.md").exists())
        self.assertEqual(output["evaluation_method"], "v3_actual_final_form")
        self.assertEqual(persisted["summary"]["final_form_correct"], 1)


if __name__ == "__main__":
    unittest.main()
