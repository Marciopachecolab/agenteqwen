"""Tests proving the V3 classifier, writer and validator use the same catalog."""

import csv
import hashlib
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from src import agent_boost_v3_writer as agent
from src import writer_experimental as writer
from src.tools import check as original_check
from src.tools import check_v3, rules_v3


ROOT = Path(__file__).resolve().parents[1]
# [pulíeta] > [pulyéta]: the writer names each changed sound by its number.
HIATUS_EDITS = [{"son": 4, "ancien": "í", "nouveau": "y"}, {"son": 5, "ancien": "e", "nouveau": "é"}]


def v3_rules():
    with (ROOT / "src" / "tools" / "rules_v3.csv").open(
        encoding="utf-8", newline=""
    ) as source:
        return {row["id"]: row for row in csv.DictReader(source)}


class V3RuleSourceTests(unittest.TestCase):
    def test_classifier_and_validator_share_the_complete_v3_catalog(self):
        expected = v3_rules()
        with (ROOT / "src" / "tools" / "rules.csv").open(encoding="utf-8-sig", newline="") as source:
            original_ids = {row["id"] for row in csv.DictReader(source)}
        self.assertLessEqual(original_ids, set(expected), "a V1 rule disappeared from V3")
        self.assertEqual(agent.BY_ID, expected)
        self.assertIs(agent.BY_ID, rules_v3.BY_ID)
        self.assertIs(check_v3.BY_ID, rules_v3.BY_ID)
        self.assertIs(writer.check_step, check_v3.check_step)
        self.assertEqual(
            rules_v3.SHA256,
            hashlib.sha256((ROOT / "src" / "tools" / "rules_v3.csv").read_bytes()).hexdigest(),
        )

    def test_sourceless_rules_are_kept_but_never_offered(self):
        retired = {"lw_rw", "gm", "g_velaire_amuis", "finale_proparox"}
        self.assertEqual(rules_v3.RETIRED, frozenset(retired))
        self.assertLessEqual(retired, set(rules_v3.BY_ID), "retired rules must not be deleted")
        offered = {rule["id"] for start, end in rules_v3.centuries()
                   for rule in rules_v3.rules_for(start, end, set())}
        self.assertFalse(retired & offered)
        self.assertIn("sonorisation", offered)

    def test_disputed_dates_are_offered_in_every_supported_century(self):
        def offered(start, end):
            return {rule["id"] for rule in rules_v3.rules_for(start, end, set())}

        # palat_ry: IIe in the CORIUM fiche, IVe¹ in the Rappel
        self.assertIn("palat_ry", offered(100, 199))
        self.assertIn("palat_ry", offered(300, 349))
        # boulev_voc_u: IVe¹ and generic IVe are both inside 300–399
        self.assertIn("boulev_voc_u", offered(300, 349))
        self.assertIn("boulev_voc_u", offered(350, 399))

    def test_every_classifier_pool_matches_v3_catalog(self):
        expected = v3_rules()
        for start, end in agent.centuries():
            for rule in agent.rules_for(start, end, set()):
                with self.subTest(period=(start, end), rule=rule["id"]):
                    source = expected[rule["id"]]
                    self.assertEqual(rule["change"], source["change"])
                    self.assertEqual(rule["conditions"], source["conditions"])
                    self.assertEqual(rule["date"], source["date_label"])
                    self.assertNotIn("example", rule)

    def test_rule_details_come_from_v3_not_original(self):
        expected = v3_rules()["hiatus_accent"]
        self.assertEqual(agent.BY_ID["hiatus_accent"]["change"], expected["change"])
        self.assertNotEqual(
            expected["change"], original_check.BY_ID["hiatus_accent"]["change"]
        )

    def test_classifier_pool_uses_v3_dates_and_rule_changes(self):
        expected = v3_rules()["hiatus_accent"]
        early = agent.rules_for(-100, -1, set())
        hiatus = next(rule for rule in early if rule["id"] == "hiatus_accent")
        self.assertEqual(hiatus["change"], expected["change"])
        later_ids = {rule["id"] for rule in agent.rules_for(500, 599, set())}
        self.assertNotIn("bartsch_1", later_ids)

    def test_writer_validator_applies_v3_change(self):
        form, target = "[pulíeta]", "[pulyéta]"
        rule = v3_rules()["hiatus_accent"]
        trace, diagnostics = [], {}

        def ask(label, messages, **kwargs):
            content = json.dumps(
                {"possible": True, "edits": HIATUS_EDITS, "explanation": "hiatus"},
                ensure_ascii=False,
            )
            trace.append({"node": label, "content": content})
            return {"content": content}

        self.assertFalse(original_check.check_step(form, target, rule["id"])["ok"])
        result = writer.write_rule(form, rule, ask, trace, diagnostics)
        self.assertEqual(result, (target, "hiatus"))
        self.assertTrue(trace[-1]["check"]["ok"])

    def test_full_agent_flow_exposes_and_checks_the_v3_rule(self):
        prompts = []

        def fake_call(*args, **kwargs):
            prompts.append(kwargs["prompt"])
            required = kwargs["schema"]["required"]
            if "latin_form" in required:
                answer = {"latin_form": "[pulíeta]", "accent_justification": "synthetic"}
            elif "rules" in required:
                answer = {"rules": [{"rule_id": "hiatus_accent", "reason": "hiatus"}]}
            else:
                answer = {"possible": True, "edits": HIATUS_EDITS, "explanation": "hiatus"}
            return {
                "content": json.dumps(answer, ensure_ascii=False),
                "reasoning": None,
                "finish_reason": "stop",
                "usage": {},
            }

        with (
            patch.object(agent, "latin_form", return_value=[]),
            patch.object(agent, "centuries", return_value=[(-100, -1)]),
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
        change = v3_rules()["hiatus_accent"]["change"]
        self.assertIn(change, prompts[1])
        self.assertIn(change, prompts[2])
        self.assertEqual(result["prediction"]["final_form"], "[pulyéta]")
        self.assertEqual(result["diagnostics"]["rules_source"], "src/tools/rules_v3.csv")


if __name__ == "__main__":
    unittest.main()
