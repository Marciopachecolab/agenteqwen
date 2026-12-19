"""D4: contradictions inside the V3 catalog fixed, multi-stage rules split by date."""

import unittest

from src.tools import check_v3, rules_v3


class CatalogFixTests(unittest.TestCase):
    def test_diphthongs_follow_the_jury_notation_without_semivowel_mark(self):
        # The jury writes íę, íẹ, ọ́u (Bartsch, conditioned diphthong); ̯ only on glides.
        expected = {
            "bartsch_1": "á > ẹ́ > íę",
            "diph_cond_e": "ę́ > ę́ę > íę",
            "diph_cond_o": "ǫ́ > ǫ́ǫ > úǫ",
            "diph_fr_o": "ọ́ > ọ́u",
        }
        for rule_id, change in expected.items():
            with self.subTest(rule=rule_id):
                rule = rules_v3.BY_ID[rule_id]
                self.assertEqual(rule["change"], change)
                self.assertNotIn("̯", rule["example"])

    def test_latin_ae_oe_are_split_by_date(self):
        # L p.9-10: oe > ẹ and ae > ẹ (PRAEDA) in the Ier s.; ae > ę (CAELUM) in the IIe s.
        closed, open_ = rules_v3.BY_ID["ae_oe"], rules_v3.BY_ID["ae_ouv"]
        self.assertEqual(closed["change"], "oe > ẹ ; ae > ẹ")
        self.assertEqual((closed["date_start"], closed["date_end"]), ("0", "99"))
        self.assertEqual(open_["change"], "ae > ę")
        self.assertEqual((open_["date_start"], open_["date_end"]), ("100", "199"))
        for rule in (closed, open_):
            self.assertIn("L p.10", rule["source"])
            self.assertEqual(rule["to_check"], "")

    def test_implosive_labials_fall_only_before_s_or_t(self):
        # L §2.2.3 (p.179): p, b, v + s/t > f > Ø (~IXe s.); m + C > n, which stays.
        rule = rules_v3.BY_ID["labiales_impl"]
        self.assertEqual(rule["change"], "p, b, v + s, t > f > Ø ; m + C > n")
        accepted = [("[nẹ́fs]", "[nẹ́s]"), ("[dẹ́bt]", "[dẹ́ft]"), ("[kómte]", "[kónte]")]
        refused = [("[téfra]", "[téra]"), ("[kápla]", "[káfla]")]
        for before, after in accepted:
            with self.subTest(before=before):
                result = check_v3.check_step(before, after, "labiales_impl")
                self.assertTrue(result["ok"], result["problems"])
        for before, after in refused:
            with self.subTest(before=before):
                self.assertFalse(check_v3.check_step(before, after, "labiales_impl")["ok"])

    def test_kt_ps_change_is_restricted_to_kty(self):
        # ps > ss (Straka only) removed by the 2026-12-18 audit.
        self.assertEqual(rules_v3.BY_ID["kt_ps"]["change"], "kty > tty")

    def test_nasal_e_ouv_condition_matches_its_change(self):
        rule = rules_v3.BY_ID["nasal_e_ouv"]
        self.assertIn("ę̃", rule["conditions"])
        self.assertNotIn("> ẹ̃", rule["conditions"])

    def test_initial_a_palatal_stage_stops_at_the_sixth_century(self):
        rule = rules_v3.BY_ID["a_init_palat"]
        self.assertEqual((rule["date_start"], rule["date_end"]), ("500", "599"))
        self.assertEqual(rule["change"], "a > ẹ")

    def test_geminate_stages_are_dated_separately(self):
        periods = {
            label: {rule["id"] for rule in rules_v3.rules_for(start, end, set())}
            for label, (start, end) in {
                "IVe": (350, 399), "VIIe": (600, 699), "XVIIe": (1600, 1699),
            }.items()
        }
        self.assertIn("gemin_ll_long", periods["IVe"])
        self.assertNotIn("gemin", periods["IVe"])
        self.assertIn("gemin", periods["VIIe"])
        self.assertNotIn("gemin_rr", periods["VIIe"])
        self.assertIn("gemin_rr", periods["XVIIe"])
        self.assertNotIn("gemin", periods["XVIIe"])

    def test_palatal_n_is_depalatalised_in_two_dated_stages(self):
        first = check_v3.check_step("[k\u00e1n\u032e]", "[k\u00e1i\u032fn\u032e]", "depal")
        self.assertTrue(first["ok"], first["problems"])
        self.assertFalse(check_v3.check_step("[k\u00e1n\u032e]", "[k\u00e1i\u032fn]", "depal")["ok"])
        second = check_v3.check_step("[k\u00e1i\u032fn\u032e]", "[k\u00e1i\u032fn]", "depal_n_impl")
        self.assertTrue(second["ok"], second["problems"])
        self.assertIn("depal_n_impl", {r["id"] for r in rules_v3.rules_for(1100, 1199, set())})


if __name__ == "__main__":
    unittest.main()
