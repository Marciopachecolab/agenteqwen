"""Rules added by the 2026-12-18 audit (step 9): sources, examples and positions."""
import json
import re
import unittest
from pathlib import Path

from src.tools import check_v3, rules_v3

NEW_IDS = (
    "palat_ge_forte", "kl_gl_interv", "au_l_o", "eau_transition", "eau_bascule", "eau_monoph",
    "o_l_u", "iu_l_i", "nasal_i_u", "nasal_i_u_ouv", "trit_ie_i", "trit_uo_i", "au_u_coalesc",
    "trit_uo_u", "trit_uo_u_reduc", "trit_ie_u", "labial_y", "mny_mmy", "palat_ng_ei",
    "palat_ng_y", "kw_forte", "w_germ", "gw_germ_g", "palat_ssy", "yod_bry",
)
DATA = Path(__file__).resolve().parents[1] / "data" / "dataset" / "phonetics"


def ok(before, after, rule_id):
    return check_v3.check_step(before, after, rule_id)["ok"]


def _etymons(split):
    items = json.loads((DATA / f"{split}.json").read_text(encoding="utf-8"))
    return {re.sub(r"[^a-z]", "", item["etymon"].lower()) for item in items}


class CatalogGapTests(unittest.TestCase):
    def test_new_rules_have_a_leonard_source_date_and_book_example(self):
        for rule_id in NEW_IDS:
            with self.subTest(rule=rule_id):
                rule = rules_v3.BY_ID[rule_id]
                self.assertTrue(rule["source"].startswith("L p."), rule["source"])
                self.assertLessEqual(int(rule["date_start"]), int(rule["date_end"]))
                self.assertEqual(rule["example_source"], "leonard")
                self.assertRegex(rule["example"], r"\(p\.\d+")

    def test_no_example_uses_a_dev_or_test_etymon(self):
        reserved = _etymons("dev") | _etymons("test")
        for rule in rules_v3.RULES:
            etymon = re.sub(r"[^a-z]", "", rule["example"].split(":")[0].lower())
            with self.subTest(rule=rule["id"], etymon=etymon):
                self.assertNotIn(etymon, reserved)

    def test_positions_of_new_rules_block_certainly_wrong_changes(self):
        cases = [
            ("palat_ge_forte", "[rḗge]", "[rḗd͜že]"),      # intervocalic: spir_g_ei
            ("palat_ge_forte", "[gáta]", "[d͜žáta]"),      # g + a: palat_ga
            ("kl_gl_interv", "[mákla]", "[mákya]"),       # changes l, not the k of kl
            ("kl_gl_interv", "[áṅkla]", "[áṅl̮a]"),        # kl after a consonant is kept
            ("nasal_i_u", "[vída]", "[vĩ́da]"),            # no nasal consonant follows
            ("kw_forte", "[ákwa]", "[áka]"),              # intervocalic kw is not forte
            ("yod_bry", "[ẹ́βryu]", "[ẹ́βru]"),            # the yod moves, it is not dropped
        ]
        for rule_id, before, after in cases:
            with self.subTest(rule=rule_id, before=before, after=after):
                self.assertFalse(ok(before, after, rule_id))

    def test_positions_of_new_rules_accept_valid_changes(self):
        cases = [
            ("palat_ge_forte", "[argę́ntu]", "[ard͜žę́ntu]"),
            ("kl_gl_interv", "[vẹgláre]", "[vẹl̮áre]"),
            ("nasal_i_u", "[ǘna]", "[ǘ̃na]"),
            ("kw_forte", "[kwátro]", "[kátro]"),
        ]
        for rule_id, before, after in cases:
            with self.subTest(rule=rule_id, before=before, after=after):
                self.assertTrue(ok(before, after, rule_id), check_v3.check_step(before, after, rule_id)["problems"])


if __name__ == "__main__":
    unittest.main()
