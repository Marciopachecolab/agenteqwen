"""Regression tests for the isolated experimental writer."""

import importlib
import importlib.util
import io
import json
import unicodedata
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.tools.check import check_step


SPEC = importlib.util.find_spec("src.writer_experimental")
writer = importlib.import_module("src.writer_experimental") if SPEC else None
ROOT = Path(__file__).resolve().parents[1]


class AvailabilityTests(unittest.TestCase):
    def test_experimental_writer_exists(self):
        self.assertIsNotNone(writer, "the isolated writer has not been implemented")


@unittest.skipIf(writer is None, "experimental writer not implemented")
class WriterTests(unittest.TestCase):
    def setUp(self):
        self.rule = {
            "id": "sonorisation",
            "name": "sonorisation",
            "change": "p > b",
            "conditions": "p intervocalique",
            "example": "NEVER_COPY_UNCHECKED_EXAMPLE",
        }
        self.trace = []
        self.diagnostics = {}
        self.messages = []

    def fake_ask(self, answers):
        answers = iter(answers)

        def ask(label, messages, **kwargs):
            self.assertEqual(label, "writer")
            self.assertEqual(kwargs["schema"], writer.WRITE_SCHEMA)
            self.messages.append(json.loads(json.dumps(messages, ensure_ascii=False)))
            result = {"content": next(answers)}
            self.trace.append({"node": label, **result})
            return result

        return ask

    @staticmethod
    def answer(possible, form, explanation="p > b"):
        return json.dumps(
            {"possible": possible, "new_form": form, "explanation": explanation},
            ensure_ascii=False,
        )

    def write(self, answers, form="[ápata]", rule=None):
        return writer.write_rule(
            form,
            rule or self.rule,
            self.fake_ask(answers),
            self.trace,
            self.diagnostics,
            "System",
        )

    def first_request(self, rule_id, form):
        from src.tools.rules_v3 import BY_ID
        self.write([self.answer(False, form)], form=form, rule=BY_ID[rule_id])
        return self.messages[0][1]["content"]

    def test_first_request_names_the_sounds_the_rule_can_change(self):
        # NIGRUM: the writer changed ŭ instead of deleting m; now it is told where m is.
        self.assertIn("`m` (son 6)", self.first_request("amuis_m_final", "[nī́grŭm]"))

    def test_position_hint_comes_from_the_position_check(self):
        request = self.first_request("syncope_pen", "[pálĭtu]")
        self.assertIn("`ĭ` (son 4)", request)
        self.assertNotIn("`á`", request)

    def test_chain_hint_uses_only_the_first_stage(self):
        # bartsch_1 is á > ẹ́ > íę̯: an ẹ́ from ĭ must not be offered as its target.
        self.assertNotIn("peut changer", self.first_request("bartsch_1", "[t̮ẹ́nĕrĕm]"))

    def test_equivalent_unicode_is_no_change_before_check_step_then_retries(self):
        first = self.answer(True, unicodedata.normalize("NFD", "[ápata]"))
        second = self.answer(True, "[ábata]")
        with patch.object(writer, "check_step", wraps=check_step) as checked:
            result = self.write([first, second])
        self.assertEqual(result, ("[ábata]", "p > b"))
        self.assertEqual(checked.call_count, 1)
        self.assertEqual(self.diagnostics["writer_outcomes"]["no_change"], 1)
        self.assertEqual(self.trace[0]["writer_status"], "no_change")
        self.assertIn("identique", self.messages[1][-1]["content"].lower())

    def test_identical_answers_stop_after_two_attempts(self):
        result = self.write([self.answer(True, "[ápata]")] * 2)
        self.assertIsNone(result)
        self.assertEqual(len(self.messages), 2)
        self.assertEqual(self.diagnostics["writer_outcomes"]["no_change"], 2)
        self.assertEqual(self.diagnostics["writer_outcomes"]["exhausted"], 1)

    def test_decline_is_not_a_validation_failure(self):
        result = self.write([self.answer(False, "", "conditions incertaines")])
        self.assertIsNone(result)
        self.assertEqual(len(self.messages), 1)
        self.assertEqual(self.diagnostics["writer_outcomes"]["declined"], 1)
        self.assertEqual(self.trace[0]["writer_status"], "declined")
        self.assertEqual(self.diagnostics.get("check_step_rejections_total", 0), 0)

    def test_invalid_json_is_distinct_and_can_be_corrected(self):
        result = self.write(["{bad", self.answer(True, "[ábata]")])
        self.assertEqual(result, ("[ábata]", "p > b"))
        self.assertEqual(self.diagnostics["writer_outcomes"]["invalid_json"], 1)
        self.assertEqual(self.trace[0]["writer_status"], "invalid_json")

    def test_schema_asks_for_the_form_before_the_explanation(self):
        # The model writes fields in schema order: an unbounded explanation first
        # used up num_predict before new_form was ever written.
        self.assertEqual(list(writer.WRITE_SCHEMA["properties"]), ["possible", "new_form", "explanation"])

    def test_explanation_length_is_bounded(self):
        self.assertGreater(writer.WRITE_SCHEMA["properties"]["explanation"]["maxLength"], 0)
        self.assertIn("phrase courte", writer.WRITER)

    def test_truncated_answer_is_not_sent_back_to_the_model(self):
        truncated = '{"possible": true, "new_form": "[ába'
        self.write([truncated, self.answer(True, "[ábata]")])
        retry = json.dumps(self.messages[1], ensure_ascii=False)
        self.assertNotIn(json.dumps(truncated, ensure_ascii=False)[1:-1], retry)
        self.assertIn("JSON", self.messages[1][-1]["content"])

    def test_invalid_field_types_do_not_crash(self):
        bad = json.dumps({"possible": "true", "new_form": 4, "explanation": None})
        result = self.write([bad, self.answer(True, "[ábata]")])
        self.assertEqual(result, ("[ábata]", "p > b"))
        self.assertEqual(self.diagnostics["writer_outcomes"]["invalid_schema"], 1)

    def test_malformed_form_is_distinct_from_invalid_json(self):
        result = self.write([self.answer(True, "[...]"), self.answer(False, "", "incertain")])
        self.assertIsNone(result)
        self.assertEqual(self.diagnostics["writer_outcomes"]["check_rejected"], 1)
        self.assertEqual(self.diagnostics["check_step_rejections_by_type"]["notation"], 1)
        self.assertEqual(self.trace[0]["writer_status"], "check_rejected")
        self.assertTrue(self.trace[0]["check"]["problems"])

    def test_wrong_rule_change_is_counted_separately(self):
        result = self.write([self.answer(True, "[átata]"), self.answer(False, "", "incertain")])
        self.assertIsNone(result)
        self.assertEqual(self.diagnostics["check_step_rejections_by_type"]["rule_mismatch"], 1)
        self.assertNotIn("notation", self.diagnostics["check_step_rejections_by_type"])

    def test_rejection_log_includes_the_checker_reason(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.write([self.answer(True, "[átata]"), self.answer(False, "", "incertain")])
        self.assertIn("rule sonorisation only allows", output.getvalue())

    def test_missing_brackets_are_not_silently_fixed(self):
        result = self.write([self.answer(True, "ábata"), self.answer(False, "", "incertain")])
        self.assertIsNone(result)
        self.assertTrue(
            any("bracket" in p for p in self.trace[0]["check"]["problems"])
        )

    def test_change_of_stress_is_not_no_change(self):
        accepted = {"ok": True, "problems": [], "warnings": [], "diff": "stress"}
        with patch.object(writer, "check_step", return_value=accepted) as checked:
            result = self.write([self.answer(True, "[ápata]")], form="[apáta]")
        self.assertEqual(result, ("[ápata]", "p > b"))
        checked.assert_called_once()
        self.assertNotIn("no_change", self.diagnostics["writer_outcomes"])

    def test_change_of_length_is_not_no_change(self):
        rule = {
            "id": "boulev_quant",
            "name": "allongement",
            "change": "V́ > V̄́",
            "conditions": "voyelle tonique libre",
        }
        result = self.write([self.answer(True, "[karā́]", "allongement")], form="[kará]", rule=rule)
        self.assertEqual(result, ("[karā́]", "allongement"))

    def test_unreviewed_rule_example_is_never_injected(self):
        self.write([self.answer(False, "", "incertain")])
        prompt = json.dumps(self.messages[0], ensure_ascii=False)
        self.assertNotIn("NEVER_COPY_UNCHECKED_EXAMPLE", prompt)

    def test_rule_specific_synthetic_example_is_present(self):
        rule = {
            "id": "syncope_pen",
            "name": "syncope",
            "change": "V > Ø",
            "conditions": "voyelle pénultième atone",
        }
        self.write([self.answer(False, "", "incertain")], form="[kópĭta]", rule=rule)
        prompt = json.dumps(self.messages[0], ensure_ascii=False)
        self.assertIn("[kópĭta]", prompt)
        self.assertIn("[kópta]", prompt)

    def test_good_and_bad_examples_match_check_step(self):
        self.assertEqual(len(writer.EXAMPLES), 4)
        for example in writer.EXAMPLES:
            with self.subTest(rule=example["rule_id"]):
                for key in ("before", "good", "bad", "change"):
                    self.assertIn(example[key], writer.WRITER)
                self.assertTrue(
                    check_step(example["before"], example["good"], example["rule_id"])["ok"]
                )
                self.assertFalse(
                    check_step(example["before"], example["bad"], example["rule_id"])["ok"]
                )

    def test_synthetic_examples_do_not_occur_in_dev_or_test(self):
        for split in ("dev", "test"):
            text = (ROOT / "data" / "dataset" / "phonetics" / f"{split}.json").read_text(
                encoding="utf-8"
            )
            decoded = json.dumps(json.loads(text), ensure_ascii=False)
            text = unicodedata.normalize("NFD", decoded).casefold()
            for example in writer.EXAMPLES:
                for key in ("before", "good", "bad"):
                    form = example[key].strip("[]")
                    with self.subTest(split=split, rule=example["rule_id"], form=form):
                        self.assertNotIn(unicodedata.normalize("NFD", form).casefold(), text)


if __name__ == "__main__":
    unittest.main()
