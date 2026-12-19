"""D9: a sound-presence filter for the V3 catalog, with no known false negatives."""

import re
import unittest
from unittest.mock import patch

from src.tools import check_v3, rule_filter, rules_v3


class V3RuleFilterTests(unittest.TestCase):
    def test_rules_whose_sound_is_present_are_kept(self):
        cases = [
            ("boulev_quant", "[kará]"),
            ("palat_ka", "[kánta]"),
            ("sonorisation", "[ápata]"),
            ("syncope_pen", "[kópĭta]"),
        ]
        for rule_id, form in cases:
            with self.subTest(rule=rule_id):
                self.assertTrue(rules_v3.can_apply(rule_id, form))

    def test_rules_whose_sound_is_certainly_absent_are_removed(self):
        self.assertFalse(rules_v3.can_apply("palat_ky", "[ápa]"))

    def test_identical_changes_are_told_apart_by_the_rule_they_follow(self):
        # dental_ke and dental_ka both write k̮ > t̮: only the origin of k̮ separates them.
        # Judged when the rule is applied: palat_ke and dental_ke share a century.
        self.assertFalse(rules_v3.origin_applied("dental_ke", set()))
        self.assertTrue(rules_v3.origin_applied("dental_ke", {"palat_ke"}))
        self.assertFalse(rules_v3.origin_applied("dental_ka", {"palat_ke"}))
        self.assertTrue(rules_v3.origin_applied("dental_ka", {"palat_ka"}))
        # Rules with an `after` but no identical twin are not held back.
        self.assertTrue(rules_v3.origin_applied("boulev_voc_u_final", set()))

    def test_chosen_rules_follow_their_dates_and_the_rules_they_follow(self):
        # The run wrote bartsch_1 (450) before palat_ka (400), which makes its palatal.
        self.assertEqual(rules_v3.order_chosen(["bartsch_1", "palat_ka"]), ["palat_ka", "bartsch_1"])
        # Same date: the `after` column decides (dental_ke follows palat_ke).
        self.assertEqual(rules_v3.order_chosen(["dental_ke", "palat_ke"]), ["palat_ke", "dental_ke"])
        # Otherwise the classifier's order is kept.
        self.assertEqual(rules_v3.order_chosen(["spir_g_ei", "palat_ke"]), ["spir_g_ei", "palat_ke"])

    def test_sounds_of_vocalised_l_and_of_latin_au_are_told_apart(self):
        # ǫ́u̯ > ú (fous) needs the u̯ of ł; ǫ́u̯ > ẹ́u̯ (peu) needs the ǫ of latin au̯.
        for rule_id in ("au_l_o", "o_l_u", "iu_l_i", "eau_transition"):
            with self.subTest(rule=rule_id):
                self.assertFalse(rules_v3.origin_applied(rule_id, {"au_monoph"}))
                self.assertTrue(rules_v3.origin_applied(rule_id, {"vocal_l"}))
        self.assertFalse(rules_v3.origin_applied("au_u_coalesc", {"vocal_l"}))
        self.assertTrue(rules_v3.origin_applied("au_u_coalesc", {"au_monoph"}))
        self.assertEqual(rules_v3.BY_ID["au_u_coalesc"]["after"], "au_monoph")

    def test_unreadable_change_is_kept(self):
        # A synthetic rule: prothese, used here before, became readable in the 2026-12-18 audit.
        unreadable = {"id": "synthetic_unreadable", "change": "voyelles finales (voir note) > Ø"}
        with patch.dict(rules_v3.BY_ID, {unreadable["id"]: unreadable}):
            self.assertIsNone(rule_filter._patterns(unreadable["change"]))
            self.assertTrue(rules_v3.can_apply(unreadable["id"], "[pára]"))

    def test_no_valid_example_is_filtered_out(self):
        """If check_step accepts a rule's own example, its sounds must be found."""
        checked = 0
        for rule in rules_v3.RULES:
            forms = re.findall(r"\[[^\]]+\]", rule.get("example", ""))
            if len(forms) < 2:
                continue
            if not check_v3.check_step(forms[0], forms[1], rule["id"])["ok"]:
                continue
            checked += 1
            with self.subTest(rule=rule["id"]):
                self.assertTrue(rules_v3.can_apply(rule["id"], forms[0]))
        self.assertGreater(checked, 40)


if __name__ == "__main__":
    unittest.main()
