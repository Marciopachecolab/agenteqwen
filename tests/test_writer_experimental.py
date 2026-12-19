"""Regression tests for the isolated experimental writer (edits by sound number, D-8 B)."""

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


def edit(son, old, new):
    return {"son": son, "ancien": old, "nouveau": new}


class AvailabilityTests(unittest.TestCase):
    def test_experimental_writer_exists(self):
        self.assertIsNotNone(writer, "the isolated writer has not been implemented")


@unittest.skipIf(writer is None, "experimental writer not implemented")
class ApplyEditsTests(unittest.TestCase):
    """The code builds the form; the model only says which sound becomes what."""

    def test_replace_delete_and_insert(self):
        self.assertEqual(writer.apply_edits("[ápata]", [edit(2, "p", "b")]), ("[ábata]", ""))
        self.assertEqual(writer.apply_edits("[múrum]", [edit(5, "m", "")]), ("[múru]", ""))
        self.assertEqual(writer.apply_edits("[pará]", [edit(4, "á", "áę")]), ("[paráę]", ""))

    def test_stress_lost_in_nouveau_moves_to_its_first_vowel(self):
        # Probe finding: the model wrote nouveau "ẹ" for a stressed "ḗ"; a form
        # without stress is always refused, so the code keeps the stress.
        self.assertEqual(writer.apply_edits("[tḗla]", [edit(2, "ḗ", "ẹ")]), ("[tẹ́la]", ""))
        self.assertEqual(writer.apply_edits("[tẹ́la]", [edit(2, "ẹ́", "ẹi̯")]), ("[tẹ́i̯la]", ""))

    def test_stress_is_not_moved_when_the_form_keeps_one(self):
        # The other edit carries the stress: nothing is added.
        built, _ = writer.apply_edits("[múru]", [edit(2, "ú", "u"), edit(4, "u", "ọ́")])
        self.assertEqual(built, "[murọ́]")

    def test_stress_is_not_moved_onto_a_sound_without_vowel(self):
        built, _ = writer.apply_edits("[múru]", [edit(2, "ú", "w")])
        self.assertEqual(built, "[mwru]")

    def test_several_edits_make_a_transposition(self):
        # yod_bry: bry > ybr, the same sounds in another order.
        built, _ = writer.apply_edits("[ẹ́βryu]", [edit(2, "β", "yβ"), edit(4, "y", "")])
        self.assertEqual(built, "[ẹ́yβru]")

    def test_old_sound_is_compared_after_unicode_normalisation(self):
        old = unicodedata.normalize("NFD", "á")
        self.assertEqual(writer.apply_edits("[apáta]", [edit(3, old, "é")])[0], "[apéta]")

    def test_wrong_old_sound_names_the_real_one(self):
        built, problem = writer.apply_edits("[múrum]", [edit(4, "m", "")])
        self.assertIsNone(built)
        self.assertIn("`u`", problem)
        self.assertIn("son 4", problem)

    def test_number_outside_the_word_is_refused(self):
        built, problem = writer.apply_edits("[múrum]", [edit(6, "m", "")])
        self.assertIsNone(built)
        self.assertIn("5", problem)

    def test_same_sound_edited_twice_is_refused(self):
        built, _ = writer.apply_edits("[múrum]", [edit(5, "m", ""), edit(5, "m", "n")])
        self.assertIsNone(built)

    def test_new_sound_cannot_carry_brackets_or_spaces(self):
        for new in ("[b]", "b a", "..."):
            with self.subTest(new=new):
                self.assertIsNone(writer.apply_edits("[ápata]", [edit(2, "p", new)])[0])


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
    def answer(possible, edits, explanation="p > b"):
        return json.dumps(
            {"possible": possible, "edits": edits, "explanation": explanation},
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
        self.write([self.answer(False, [])], form=form, rule=BY_ID[rule_id])
        return self.messages[0][1]["content"]

    def test_first_request_numbers_the_sounds_of_the_word(self):
        self.assertIn("1 m · 2 ū́ · 3 r · 4 ŭ · 5 m", self.first_request("r_uvulaire", "[mū́rŭm]"))

    def test_first_request_names_the_sounds_the_rule_can_change(self):
        # NIGRUM: the writer changed ŭ instead of deleting m; now it is told where m is.
        self.assertIn("`m` (son 6)", self.first_request("amuis_m_final", "[nī́grŭm]"))

    def test_position_hint_comes_from_the_position_check(self):
        request = self.first_request("syncope_pen", "[pálĭtu]")
        self.assertIn("`ĭ` (son 4)", request)
        self.assertNotIn("`á`", request)

    def test_chain_hint_uses_only_the_first_stage(self):
        # bartsch_1 is á > ẹ́ > íę: an ẹ́ from ĭ must not be offered as its target.
        self.assertNotIn("peut changer", self.first_request("bartsch_1", "[t̮ẹ́nĕrĕm]"))

    def test_accepted_edit_returns_the_built_form(self):
        result = self.write([self.answer(True, [edit(2, "p", "b")])])
        self.assertEqual(result, ("[ábata]", "p > b"))
        self.assertEqual(self.trace[0]["writer_status"], "accepted")
        self.assertEqual(self.trace[0]["new_form"], "[ábata]")

    def test_unchanged_sound_is_no_change_before_check_step_then_retries(self):
        first = self.answer(True, [edit(2, "p", "p")])
        second = self.answer(True, [edit(2, "p", "b")])
        with patch.object(writer, "check_step", wraps=check_step) as checked:
            result = self.write([first, second])
        self.assertEqual(result, ("[ábata]", "p > b"))
        self.assertEqual(checked.call_count, 1)
        self.assertEqual(self.diagnostics["writer_outcomes"]["no_change"], 1)
        self.assertEqual(self.trace[0]["writer_status"], "no_change")
        self.assertIn("identique", self.messages[1][-1]["content"].lower())

    def test_possible_without_edits_is_no_change(self):
        self.write([self.answer(True, []), self.answer(False, [], "incertain")])
        self.assertEqual(self.trace[0]["writer_status"], "no_change")

    def test_identical_answers_stop_after_two_attempts(self):
        result = self.write([self.answer(True, [edit(2, "p", "p")])] * 2)
        self.assertIsNone(result)
        self.assertEqual(len(self.messages), 2)
        self.assertEqual(self.diagnostics["writer_outcomes"]["no_change"], 2)
        self.assertEqual(self.diagnostics["writer_outcomes"]["exhausted"], 1)

    def test_wrong_old_sound_is_a_distinct_outcome_with_feedback(self):
        result = self.write([self.answer(True, [edit(3, "p", "b")]), self.answer(True, [edit(2, "p", "b")])])
        self.assertEqual(result, ("[ábata]", "p > b"))
        self.assertEqual(self.trace[0]["writer_status"], "invalid_edit")
        self.assertIn("`a`", self.messages[1][-1]["content"])

    def test_decline_is_not_a_validation_failure(self):
        result = self.write([self.answer(False, [], "conditions incertaines")])
        self.assertIsNone(result)
        self.assertEqual(len(self.messages), 1)
        self.assertEqual(self.diagnostics["writer_outcomes"]["declined"], 1)
        self.assertEqual(self.trace[0]["writer_status"], "declined")
        self.assertEqual(self.diagnostics.get("check_step_rejections_total", 0), 0)

    def test_invalid_json_is_distinct_and_can_be_corrected(self):
        result = self.write(["{bad", self.answer(True, [edit(2, "p", "b")])])
        self.assertEqual(result, ("[ábata]", "p > b"))
        self.assertEqual(self.diagnostics["writer_outcomes"]["invalid_json"], 1)
        self.assertEqual(self.trace[0]["writer_status"], "invalid_json")

    def test_schema_asks_for_the_edits_before_the_explanation(self):
        # The model writes fields in schema order: an unbounded explanation first
        # used up num_predict before the answer was ever written.
        self.assertEqual(list(writer.WRITE_SCHEMA["properties"]), ["possible", "edits", "explanation"])
        item = writer.WRITE_SCHEMA["properties"]["edits"]["items"]
        self.assertEqual(list(item["properties"]), ["son", "ancien", "nouveau"])

    def test_explanation_length_is_bounded(self):
        self.assertGreater(writer.WRITE_SCHEMA["properties"]["explanation"]["maxLength"], 0)
        self.assertIn("phrase courte", writer.WRITER)

    def test_truncated_answer_is_not_sent_back_to_the_model(self):
        truncated = '{"possible": true, "edits": [{"son": 2'
        self.write([truncated, self.answer(True, [edit(2, "p", "b")])])
        retry = json.dumps(self.messages[1], ensure_ascii=False)
        self.assertNotIn(json.dumps(truncated, ensure_ascii=False)[1:-1], retry)
        self.assertIn("JSON", self.messages[1][-1]["content"])

    def test_invalid_field_types_do_not_crash(self):
        for bad in (
            json.dumps({"possible": "true", "edits": 4, "explanation": None}),
            json.dumps({"possible": True, "edits": [{"son": "2", "ancien": "p", "nouveau": "b"}],
                        "explanation": "x"}),
        ):
            with self.subTest(bad=bad):
                self.trace, self.diagnostics, self.messages = [], {}, []
                result = self.write([bad, self.answer(True, [edit(2, "p", "b")])])
                self.assertEqual(result, ("[ábata]", "p > b"))
                self.assertEqual(self.diagnostics["writer_outcomes"]["invalid_schema"], 1)

    def test_wrong_rule_change_is_counted_separately(self):
        result = self.write([self.answer(True, [edit(2, "p", "t")]), self.answer(False, [], "incertain")])
        self.assertIsNone(result)
        self.assertEqual(self.diagnostics["check_step_rejections_by_type"]["rule_mismatch"], 1)
        self.assertNotIn("notation", self.diagnostics["check_step_rejections_by_type"])

    def test_rejection_log_includes_the_checker_reason(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.write([self.answer(True, [edit(2, "p", "t")]), self.answer(False, [], "incertain")])
        self.assertIn("rule sonorisation only allows", output.getvalue())

    def test_two_stresses_are_refused_by_the_checker(self):
        result = self.write([self.answer(True, [edit(3, "a", "á")]), self.answer(False, [], "incertain")])
        self.assertIsNone(result)
        self.assertEqual(self.trace[0]["writer_status"], "check_rejected")
        self.assertTrue(self.trace[0]["check"]["problems"])

    def test_change_of_stress_is_not_no_change(self):
        accepted = {"ok": True, "problems": [], "warnings": [], "diff": "stress"}
        with patch.object(writer, "check_step", return_value=accepted) as checked:
            result = self.write([self.answer(True, [edit(1, "a", "á"), edit(3, "á", "a")])], form="[apáta]")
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
        result = self.write([self.answer(True, [edit(4, "á", "ā́")], "allongement")], form="[kará]", rule=rule)
        self.assertEqual(result, ("[karā́]", "allongement"))

    def test_unreviewed_rule_example_is_never_injected(self):
        self.write([self.answer(False, [], "incertain")])
        prompt = json.dumps(self.messages[0], ensure_ascii=False)
        self.assertNotIn("NEVER_COPY_UNCHECKED_EXAMPLE", prompt)

    def test_rule_specific_synthetic_example_is_present(self):
        rule = {
            "id": "syncope_pen",
            "name": "syncope",
            "change": "V > Ø",
            "conditions": "voyelle pénultième atone",
        }
        self.write([self.answer(False, [], "incertain")], form="[kópĭta]", rule=rule)
        prompt = json.dumps(self.messages[0], ensure_ascii=False)
        self.assertIn("[kópĭta]", prompt)
        self.assertIn("[kópta]", prompt)

    def test_good_and_bad_examples_match_check_step(self):
        self.assertEqual(len(writer.EXAMPLES), 4)
        for example in writer.EXAMPLES:
            with self.subTest(rule=example["rule_id"]):
                for key in ("before", "good", "bad", "change"):
                    self.assertIn(example[key], writer.WRITER)
                built, problem = writer.apply_edits(example["before"], example["edits"])
                self.assertEqual(built, example["good"], problem)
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
