"""Known V3 validation regressions and conservative condition handling."""

import unittest

from src.evaluation import step_similarity
from src.tools import check_v3


class V3ValidationTests(unittest.TestCase):
    def test_sonorisation_cannot_insert_an_unrelated_b(self):
        result = check_v3.check_step("[káta]", "[kábta]", "sonorisation")
        self.assertFalse(result["ok"])

    def test_sonorisation_cannot_delete_p_without_a_replacement(self):
        result = check_v3.check_step("[ápata]", "[áata]", "sonorisation")
        self.assertFalse(result["ok"])

    def test_simple_substitutions_cannot_be_only_insertions_or_deletions(self):
        cases = [
            ("assourd", "[káta]", "[kápta]"),
            ("assourd", "[kábta]", "[káta]"),
            ("spir_d", "[káta]", "[káδta]"),
            ("spir_d", "[kádta]", "[káta]"),
        ]
        for rule_id, before, after in cases:
            with self.subTest(rule=rule_id, before=before):
                self.assertFalse(check_v3.check_step(before, after, rule_id)["ok"])

    def test_initial_k_is_not_intervocalic_sonorisation(self):
        result = check_v3.check_step("[káta]", "[gáta]", "sonorisation")
        self.assertFalse(result["ok"])
        self.assertEqual(result["condition_status"], "violated")

    def test_accent_on_a_consonant_is_not_valid_notation(self):
        self.assertTrue(check_v3.check_notation("[ḱata]"))

    def test_prose_words_in_change_are_not_accepted_as_sounds(self):
        cases = [
            ("ae_oe", "[k\u00e1el\u016dm]", "[k\u00f3l\u016dm]"),
            ("prothese", "[sp\u00e1ta]", "[ssp\u00e1ta]"),
            ("nasal_e_ouv", "[b\u1eb9\u0303\u0301n]", "[\u00e3\u1eb9\u0303\u0301n]"),
        ]
        for rule_id, before, after in cases:
            with self.subTest(rule=rule_id):
                self.assertFalse(check_v3.check_step(before, after, rule_id)["ok"])

    def test_rules_with_prose_still_accept_their_real_changes(self):
        cases = [
            ("ae_ouv", "[k\u00e1el\u016dm]", "[k\u0119\u0301l\u016dm]"),
            ("ae_oe", "[pr\u00e1eda]", "[pr\u1eb9\u0301da]"),
            ("prothese", "[sp\u00e1ta]", "[\u012dsp\u00e1ta]"),
            ("nasal_e_ouv", "[b\u1eb9\u0303\u0301n]", "[b\u0119\u0303\u0301n]"),
        ]
        for rule_id, before, after in cases:
            with self.subTest(rule=rule_id):
                self.assertTrue(check_v3.check_step(before, after, rule_id)["ok"])

    def test_omitted_semivowel_mark_does_not_break_a_valid_step(self):
        result = check_v3.check_step("[mę́yyŭ]", "[míęyyŭ]", "diph_cond_e")
        self.assertTrue(result["ok"], result["problems"])

    def test_semivowel_tolerance_does_not_ignore_a_different_sound(self):
        result = check_v3.check_step("[mę́yyŭ]", "[móęyyŭ]", "diph_cond_e")
        self.assertFalse(result["ok"])

    def test_evaluation_stays_strict_about_the_semivowel_mark(self):
        self.assertNotEqual(step_similarity("[míęyyŭ]", "[míę̯yyŭ]"), 1.0)

    def test_multiple_changes_are_accepted_when_all_follow_the_rule(self):
        result = check_v3.check_step("[b\u014fn\u0115t\u014d\u0301]", "[b\u01ebn\u0119t\u1ecd\u0301]",
                                     "boulev_voc_e_o")
        self.assertTrue(result["ok"], result["problems"])

    def test_multiple_changes_are_rejected_when_one_does_not_follow_the_rule(self):
        result = check_v3.check_step("[b\u014fn\u0115t\u014d\u0301]", "[b\u01ebn\u0119\u03b8\u1ecd\u0301]",
                                     "boulev_voc_e_o")
        self.assertFalse(result["ok"])
        self.assertTrue(any("`t`" in problem and "does not change" in problem
                            for problem in result["problems"]), result["problems"])

    def test_many_changes_without_a_rule_are_still_rejected(self):
        result = check_v3.check_step("[b\u014fn\u0115t\u014d\u0301]", "[b\u01ebn\u0119t\u1ecd\u0301]")
        self.assertFalse(result["ok"])

    def test_unknown_conditions_do_not_block_a_possible_step(self):
        result = check_v3.check_step("[mę́yyŭ]", "[míęyyŭ]", "diph_cond_e")
        self.assertTrue(result["ok"])
        self.assertEqual(result["condition_status"], "unknown")
        self.assertTrue(result["warnings"])

    def test_position_conditions_block_certainly_wrong_changes(self):
        cases = [
            ("syncope_pen", "[kópĭta]", "[kópĭt]"),      # the final vowel is not penultimate
            ("syncope_pen", "[kópĭta]", "[kóĭta]"),       # a consonant is not a syncopated vowel
            ("syncope_pret", "[bŏnĭtā́tĕ]", "[bŏnĭtā́t]"),  # the final vowel is not pretonic
            ("amuis_fin", "[ánma]", "[ánm]"),              # final a is kept
            ("palat_ka", "[ámika]", "[ámik̮a]"),            # k intervocalic, not strong
            ("nasal_a", "[ákra]", "[ã́kra]"),              # a is not before a nasal
        ]
        for rule_id, before, after in cases:
            with self.subTest(rule=rule_id):
                result = check_v3.check_step(before, after, rule_id)
                self.assertFalse(result["ok"], result["problems"])
                self.assertEqual(result["condition_status"], "violated")

    def test_position_conditions_accept_certainly_valid_changes(self):
        cases = [
            ("sonorisation", "[ápata]", "[ábata]"),
            ("syncope_pen", "[kópĭta]", "[kópta]"),
            ("syncope_pret", "[bŏnĭtā́tĕ]", "[bŏntā́tĕ]"),
            ("amuis_fin", "[ọnọ́ure]", "[ọnọ́ur]"),
            ("palat_ka", "[kánta]", "[k̮ánta]"),
            ("nasal_a", "[ánima]", "[ã́nima]"),
        ]
        for rule_id, before, after in cases:
            with self.subTest(rule=rule_id):
                result = check_v3.check_step(before, after, rule_id)
                self.assertTrue(result["ok"], result["problems"])
                self.assertEqual(result["condition_status"], "ok")

    def test_more_position_conditions_block_certainly_wrong_changes(self):
        # Synthetic forms: each wrong step was accepted before (see the 2026-12-18 audit).
        cases = [
            ("assourd", "[bánab]", "[pánab]"),            # initial b is not final
            ("s_preconson", "[pástos]", "[pásto]"),       # final s is not before a consonant
            ("t_final_apres_V", "[pátat]", "[páat]"),     # internal t is not final
            ("t_final_apres_V", "[párt]", "[pár]"),       # t after a consonant
            ("a_init_palat", "[k̮artáne]", "[k̮ẹrtáne]"),  # a entravé by r + t
            ("a_init_palat", "[maróne]", "[mẹróne]"),     # a not after a palatal
            ("loi_position", "[pẹtẹ́r]", "[pętẹ́r]"),      # pretonic, not tonic
            ("diph_fr_a", "[parátu]", "[paęrátu]"),       # atonic a
            ("spir_g_ei", "[légĕ]", "[légyy]"),           # the vowel after g is context
            ("spir_g_ei", "[lḗga]", "[lḗyya]"),           # g before a, not before e, i
            ("bascule", "[píę̯r]", "[píer]"),              # the stress did not move
        ]
        for rule_id, before, after in cases:
            with self.subTest(rule=rule_id, before=before, after=after):
                result = check_v3.check_step(before, after, rule_id)
                self.assertFalse(result["ok"], result["problems"])
                self.assertEqual(result["condition_status"], "violated")

    def test_more_position_conditions_accept_certainly_valid_changes(self):
        cases = [
            ("assourd", "[bánab]", "[bánap]"),
            ("s_preconson", "[pástos]", "[pátos]"),
            ("t_final_apres_V", "[pátat]", "[páta]"),
            ("a_init_palat", "[k̮aróne]", "[k̮ẹróne]"),
            ("a_init_palat", "[k̮apróne]", "[k̮ẹpróne]"),  # occlusive + r leaves a free
            ("loi_position", "[pẹtẹ́r]", "[pẹtę́r]"),
            ("diph_fr_a", "[paráta]", "[paráęta]"),
            ("spir_g_ei", "[légĕ]", "[léyyĕ]"),
            ("bascule", "[píę̯r]", "[pię́r]"),
        ]
        for rule_id, before, after in cases:
            with self.subTest(rule=rule_id, before=before, after=after):
                result = check_v3.check_step(before, after, rule_id)
                self.assertTrue(result["ok"], result["problems"])
                self.assertEqual(result["condition_status"], "ok")

    def test_position_feedback_names_the_sounds_the_rule_can_change(self):
        # Without the target the model deleted the final vowel eight times in a row.
        problems = check_v3.check_step("[kópĭta]", "[kópĭt]", "syncope_pen")["problems"]
        self.assertIn("`ĭ`", problems[-1])
        problems = check_v3.check_step("[pásto]", "[páto]", "assourd")["problems"]
        self.assertIn("no sound", problems[-1])

    def test_a_chain_rule_starts_from_its_first_stage(self):
        # Each rule is used once per word, so á > ẹ́ > íę̯ cannot start from an ẹ́ of another origin.
        self.assertFalse(check_v3.check_step("[t̮ẹ́ra]", "[t̮íę̯ra]", "bartsch_1")["ok"])
        self.assertTrue(check_v3.check_step("[t̮ára]", "[t̮ẹ́ra]", "bartsch_1")["ok"])
        self.assertTrue(check_v3.check_step("[t̮ára]", "[t̮íę̯ra]", "bartsch_1")["ok"])
        self.assertIn("`ẹ`", check_v3.check_step("[t̮ẹ́ra]", "[t̮íę̯ra]", "bartsch_1")["problems"][0])

    def test_chains_that_may_start_later_are_justified_chain_rules(self):
        from src.tools.check import _rule_stages
        from src.tools.rules_v3 import BY_ID

        for rule_id in check_v3.CHAINS_MAY_START_LATER:
            with self.subTest(rule=rule_id):
                stages = _rule_stages(check_v3._sound_change(BY_ID[rule_id]["change"]))
                self.assertTrue(any(len(alternative) >= 3 for alternative in stages))
        # f from a devoiced final v (assourd) may fall before a consonant.
        self.assertTrue(check_v3.check_step("[nẹ́fs]", "[nẹ́s]", "labiales_impl")["ok"])

    def test_legitimate_insertions_and_deletions_remain_possible(self):
        examples = [
            ("diph_fr_a", "[pará]", "[paráę]"),
            ("syncope_pen", "[kópĭta]", "[kópta]"),
            ("sonorisation", "[ápata]", "[ábata]"),
            ("prothese", "[spáta]", "[ĭspáta]"),
        ]
        for rule_id, before, after in examples:
            with self.subTest(rule=rule_id):
                self.assertTrue(check_v3.check_step(before, after, rule_id)["ok"])


if __name__ == "__main__":
    unittest.main()
