"""V3-only latin_form: no 'long by position' macron taken from Collatinus stem columns (D-2 E)."""

import unittest

import src.agent_boost_v3_writer as agent
from src.tools import latin, latin_v3


def forms(function, word: str) -> list[str]:
    return [analysis["latin_form"] for analysis in function(word)]


class LatinV3Tests(unittest.TestCase):
    def test_position_macron_gives_way_to_the_lemma_mark(self):
        # lemmes.la: nĭger=nĭgĕr|pulcher|nīgr: the stem column marks ī "by position" before gr.
        self.assertEqual(forms(latin_v3.latin_form, "nigrum")[0], "[nĭ́grŭm]")

    def test_position_macron_without_a_lemma_mark_becomes_unknown(self):
        # gens=gēns|ciuis|gēnt: the e of gentem is a hidden quantity, left unmarked.
        analysis = latin_v3.latin_form("gentem")[0]
        self.assertEqual(analysis["latin_form"], "[géntĕm]")
        self.assertTrue(any("hidden quantity" in note for note in analysis["notes"]))

    def test_words_without_a_position_macron_are_unchanged(self):
        for word in ("murum", "honorem", "maculam", "tela", "caelum"):
            with self.subTest(word=word):
                self.assertEqual(forms(latin_v3.latin_form, word), forms(latin.latin_form, word))

    def test_shared_tool_is_left_untouched(self):
        latin_v3.latin_form("nigrum")
        self.assertEqual(forms(latin.latin_form, "nigrum")[0], "[nī́grŭm]")

    def test_v3_agent_uses_the_v3_tool(self):
        self.assertIs(agent.latin_form, latin_v3.latin_form)


if __name__ == "__main__":
    unittest.main()
