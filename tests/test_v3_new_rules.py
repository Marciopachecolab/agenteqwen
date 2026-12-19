"""D2: priority phenomena from Léonard that the V3 catalog did not describe."""

import unittest

from src.tools import check_v3, rules_v3


CASES = [
    # (rule, before, after, a century inside its dates)
    ("diph_cond_o", "[nǫ́yte]", "[núǫ̯yte]", (350, 399)),
    ("delta_amuis", "[veδḗre]", "[veḗre]", (1000, 1099)),
    ("init_o_u", "[vọlúnt]", "[vulúnt]", (1100, 1199)),
    ("ue_oe", "[prúęve]", "[prǘœ̣ve]", (1200, 1299)),
    ("e_ton_entr_ouv", "[mẹ́ta]", "[mę́ta]", (1100, 1199)),
    ("o_ton_entr_u", "[kọ́rte]", "[kúrte]", (1150, 1199)),
    ("kr_gr_yr", "[ákra]", "[áγra]", (400, 499)),
]


class NewRuleTests(unittest.TestCase):
    def test_each_new_rule_is_offered_in_its_century(self):
        for rule_id, _, _, (start, end) in CASES:
            with self.subTest(rule=rule_id):
                offered = {rule["id"] for rule in rules_v3.rules_for(start, end, set())}
                self.assertIn(rule_id, offered)

    def test_each_new_rule_accepts_a_valid_step(self):
        for rule_id, before, after, _ in CASES:
            with self.subTest(rule=rule_id):
                result = check_v3.check_step(before, after, rule_id)
                self.assertTrue(result["ok"], result["problems"])

    def test_ue_oe_can_reach_the_final_quality(self):
        result = check_v3.check_step("[prǘœ̣ve]", "[prœ̣́ve]", "ue_oe")
        self.assertTrue(result["ok"], result["problems"])

    def test_palatal_r_is_depalatalised(self):
        result = check_v3.check_step("[kúr̮a]", "[kúra]", "depal")
        self.assertTrue(result["ok"], result["problems"])


if __name__ == "__main__":
    unittest.main()
