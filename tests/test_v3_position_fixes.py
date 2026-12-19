"""Positions found missing by the interrupted dev run of 2026-12-19 (plan step 1)."""
import unittest

from src.tools import check_v3


def ok(before, after, rule_id):
    return check_v3.check_step(before, after, rule_id)["ok"]


class PositionFixTests(unittest.TestCase):
    def test_certainly_wrong_changes_are_rejected(self):
        cases = [
            ("hiatus_y_w", "[kantā́rĕ]", "[kantā́ry]"),     # final ĕ: no vowel follows
            ("y_init", "[ayyúta]", "[ad͜žúta]"),           # yy after a vowel: dy_gy, not y_init
            ("palat_ng_ei", "[sáṅktu]", "[sán̮n̮tu]"),      # ṅk before t
            ("palat_ng_ei", "[áṅka]", "[án̮n̮a]"),          # ṅk before a
            ("retab_fin", "[šãté]", "[šãtéR]"),            # never after the -er of infinitives
            ("retab_fin", "[pwá]", "[pRwá]"),              # only at the end of the word
            # Found by the step-8 probes (NIGRUM, MURUM):
            ("init_o_u", "[nī́grọ]", "[nī́gru]"),          # final ọ, not the initial syllable
            ("consonif", "[nī́gru]", "[nī́grw]"),          # a full vowel, not part of a diphthong
            ("consonif", "[mū́rüm]", "[mū́rẅm]"),
            ("u_long_palat", "[mū́rŭm]", "[mū́rüm]"),      # ŭ is not ū (ŭ > ọ, IVe-Ve s.)
        ]
        for rule_id, before, after in cases:
            with self.subTest(rule=rule_id, before=before, after=after):
                self.assertFalse(ok(before, after, rule_id))

    def test_valid_changes_are_still_accepted(self):
        cases = [
            ("hiatus_y_w", "[mĕ́dĭŭ]", "[mĕ́dyŭ]"),
            ("y_init", "[yyokátŭ]", "[d͜žokátŭ]"),
            ("y_init", "[órdyyu]", "[órdd͜žu]"),           # yy after a consonant (dy forte)
            ("palat_ng_ei", "[pŭ́ṅgẹt]", "[pŭ́n̮n̮ẹt]"),
            ("palat_ng_ei", "[wĭ́nkẹt]", "[wĭ́n̮n̮ẹt]"),      # n written for ṅ
            ("retab_fin", "[flœ̨́]", "[flœ̨́R]"),
            ("retab_fin", "[fíni]", "[fíniR]"),
            ("init_o_u", "[vọlúnt]", "[vulúnt]"),
            ("consonif", "[bẹziẹ́r]", "[bẹzyẹ́r]"),
            ("consonif", "[nü̯í]", "[nẅí]"),
            ("u_long_palat", "[mū́rọ]", "[mǘ̄rọ]"),
            ("u_long_palat", "[duráre]", "[düráre]"),
        ]
        for rule_id, before, after in cases:
            with self.subTest(rule=rule_id, before=before, after=after):
                result = check_v3.check_step(before, after, rule_id)
                self.assertTrue(result["ok"], result["problems"])


class ImpossibleRuleTests(unittest.TestCase):
    """Rules offered where they cannot apply: the dev run cc75a685 got 'no_change' from them."""

    def test_rules_are_impossible_where_the_position_is_certainly_absent(self):
        cases = [
            ("loi_position", "[parā́ta]"),       # tonic ā́, not ẹ or œ̣
            ("loi_position", "[pę́r]"),          # tonic already open
            ("boulev_quant", "[parā́ta]"),       # tonic already long
            ("boulev_quant", "[parásta]"),      # tonic checked by s + t
            ("velar_l", "[mála]"),              # l before a vowel
            ("r_final", "[pára]"),              # no final r
            ("t_final_apres_C", "[páta]"),      # t before a vowel
            ("t_final_apres_C", "[pát]"),       # final t after a vowel: t_final_apres_V
            ("amuis_m_final", "[mára]"),        # m not final
            ("amuis_m_final", "[rém]"),         # monosyllable keeps its m
        ]
        for rule_id, form in cases:
            with self.subTest(rule=rule_id, form=form):
                self.assertFalse(check_v3.position_possible(rule_id, form))

    def test_rules_stay_possible_where_the_position_exists_or_is_unsure(self):
        cases = [
            ("loi_position", "[ǫnœ̣́r]"),
            ("loi_position", "[pẹ́r]"),
            ("loi_position", "[pér]"),          # quality unmarked: may be ẹ
            ("boulev_quant", "[pará]"),
            ("boulev_quant", "[parắta]"),
            ("boulev_quant", "[pátre]"),        # occlusive + r leaves the syllable free
            ("boulev_quant", "[mél]"),          # final single consonant: unsure, kept
            ("velar_l", "[málta]"),
            ("velar_l", "[mál]"),               # final l: unsure, kept
            ("r_final", "[pár]"),
            ("r_final", "[párs]"),
            ("t_final_apres_C", "[párt]"),
            ("t_final_apres_C", "[pái̯t]"),      # after a glide
            ("amuis_m_final", "[múrum]"),
        ]
        for rule_id, form in cases:
            with self.subTest(rule=rule_id, form=form):
                self.assertTrue(check_v3.position_possible(rule_id, form))

    def test_final_m_rule_names_only_the_final_m(self):
        rule = "amuis_m_final"
        self.assertEqual(check_v3.target_sounds(rule, "m > Ø", "[mū́rŭm]"), [4])
        self.assertFalse(ok("[múrum]", "[úrum]", rule))
        self.assertTrue(ok("[múrum]", "[múru]", rule))


if __name__ == "__main__":
    unittest.main()
