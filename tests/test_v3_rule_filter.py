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
