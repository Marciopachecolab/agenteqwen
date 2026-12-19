"""2026-12-18 audit: catalog errors and examples fixed through audit_rules.CORRECTIONS."""

import re
import unittest

from src.tools import check_v3, rules_v3


def ok(before, after, rule_id):
    return check_v3.check_step(before, after, rule_id)["ok"]


class CatalogAuditTests(unittest.TestCase):
    def test_kt_ps_keeps_only_the_branch_with_a_leonard_source(self):
        rule = rules_v3.BY_ID["kt_ps"]
        self.assertEqual(rule["change"], "kty > tty")
        self.assertEqual((rule["date_start"], rule["date_end"]), ("100", "199"))
        self.assertIn("148", rule["source"])

    def test_prothese_is_readable_and_offered_only_before_s_plus_consonant(self):
        self.assertTrue(ok("[skóla]", "[ĭskóla]", "prothese"))
        self.assertFalse(ok("[skóla]", "[skúla]", "prothese"))
        self.assertTrue(rules_v3.can_apply("prothese", "[spáta]"))
        self.assertFalse(rules_v3.can_apply("prothese", "[pára]"))

    def test_final_consonant_restoration_validates_r_and_other_consonants(self):
        self.assertTrue(ok("[vulwá]", "[vulwáR]", "retab_fin"))
        self.assertTrue(ok("[sẹ́]", "[sẹ́k]", "retab_fin"))
        self.assertFalse(ok("[vulwá]", "[vulwé]", "retab_fin"))

    def test_intervocalic_k_rule_leaves_voicing_to_sonorisation(self):
        rule = rules_v3.BY_ID["palat_ke_interv"]
        self.assertNotIn("d͜z", rule["change"])
        self.assertEqual(rule["date_end"], "299")
        self.assertTrue(ok("[plakḗre]", "[playt͜sḗre]", "palat_ke_interv"))
        self.assertTrue(ok("[playt͜sḗre]", "[playd͜zḗre]", "sonorisation"))

    def test_beta_falls_with_coalescence_of_a_final_u(self):
        # CLAVUM, L p.43: w > β absorbed before a velar vowel, á + ŭ coalesce (IIIe s.).
        self.assertTrue(ok("[kláβŭ]", "[kláu̯]", "beta_amuis"))
        self.assertTrue(ok("[paβóre]", "[paóre]", "beta_amuis"))

    def test_g_before_a_ends_in_a_geminate_yod(self):
        self.assertTrue(rules_v3.BY_ID["g_a_y"]["change"].endswith("yy"))
        self.assertTrue(ok("[amíga]", "[amíyya]", "g_a_y"))

    def test_velar_gamma_falls_in_the_fifth_century(self):
        rule = rules_v3.BY_ID["g_ou_amuis"]
        self.assertEqual((rule["date_start"], rule["date_end"]), ("400", "499"))

    def test_initial_yod_uses_the_catalog_notation(self):
        rule = rules_v3.BY_ID["y_init"]
        self.assertNotIn("ḑ", rule["change"])
        self.assertTrue(ok("[yokátu]", "[d̮okátu]", "y_init"))

    def test_every_active_rule_example_passes_the_checker_step_by_step(self):
        for rule in rules_v3.RULES:
            if rule["id"] in rules_v3.RETIRED:
                continue
            forms = re.findall(r"\[[^\]]+\]", rule["example"])
            for before, after in zip(forms, forms[1:]):
                with self.subTest(rule=rule["id"], before=before, after=after):
                    result = check_v3.check_step(before, after, rule["id"])
                    self.assertTrue(result["ok"], result["problems"])


if __name__ == "__main__":
    unittest.main()
