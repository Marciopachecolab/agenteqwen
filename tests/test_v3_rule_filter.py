"""D9: a sound-presence filter for the V3 catalog, with no known false negatives."""

import re
import unittest

from src.tools import check_v3, rules_v3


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

    def test_unreadable_change_is_kept(self):
        self.assertTrue(rules_v3.can_apply("prothese", "[spáta]"))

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
