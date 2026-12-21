import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pact_panphon_agent import (MinimalPhoneticVerifier, OllamaConfig, PactPanPhonAgent, check_bourciez_alphabet,
                                check_rule_plausibility, segment_bourciez_tokens)
from evaluate_suite_v2 import EXPECTED_FINAL_BOURCIEZ, WORD_EVALUATORS, evaluate_results, normalize_nfc
from evaluate_suite_v2 import eval_bonitate, eval_pugnos, count_tonic_vowels
from run_suite_v2 import load_suite
import avaliador_v5_proposto as proposed
from auditar_suite_v7 import SPEC, audit_spec
from piloto_v7 import PILOT_SUITE


def model_response(action, rule, century, form):
    step = {"action_type": action, "rule_name": rule, "century": century, "new_form": form, "backtrack_steps": 1}
    return "<summary><action>ação</action><state>estado</state><result>resultado</result></summary><step>" + json.dumps(step, ensure_ascii=False) + "</step>"


STATS = {"prompt_tokens": 1, "completion_tokens": 1, "done_reason": "stop"}


class PilotChecks(unittest.TestCase):
    def test_pilot_selects_four_development_words(self):
        self.assertEqual([item["target"] for item in PILOT_SUITE], ["bonté", "poings", "chaud", "roi"])
        self.assertTrue(all(item["block"] == "A_dev" for item in PILOT_SUITE))

    def test_sonorisation_checks_changed_consonant(self):
        tokenize = segment_bourciez_tokens
        self.assertIsNone(check_rule_plausibility("sonorisation_intervocalique", tokenize("[atá]"), tokenize("[adá]")))
        self.assertIsNotNone(check_rule_plausibility("sonorisation_intervocalique", tokenize("[atá]"), tokenize("[agá]")))

    def test_nasalisation_must_be_adjacent(self):
        tokenize = segment_bourciez_tokens
        self.assertIsNone(check_rule_plausibility("nasalisation", tokenize("[amá]"), tokenize("[ãmá]")))
        self.assertIsNotNone(check_rule_plausibility("nasalisation", tokenize("[amará]"), tokenize("[amarã́]")))

    def test_provider_error_retains_result(self):
        agent = PactPanPhonAgent(OllamaConfig(), max_turns=2)
        with patch("pact_panphon_agent.call_ollama_chat", side_effect=RuntimeError("offline")):
            result = agent.run("[bonitáte]", "bonté")
        self.assertFalse(result.submitted)
        self.assertEqual(result.finish_reason, "provider_error")
        self.assertTrue(result.events)

    def test_portuguese_rule_aliases_preserve_context_checks(self):
        tokenize = segment_bourciez_tokens
        self.assertIsNone(check_rule_plausibility("síncope", tokenize("[bonitáte]"), tokenize("[bontáte]")))
        self.assertIsNone(check_rule_plausibility("sonorização intervocálica", tokenize("[atá]"), tokenize("[adá]")))
        self.assertIsNotNone(check_rule_plausibility("sonorização intervocálica", tokenize("[atá]"), tokenize("[agá]")))
        self.assertTrue(MinimalPhoneticVerifier("[kátam]").verify_step("APPLY", "queda de -m final", "IIIe s.", "[káta]")[0])
        self.assertFalse(MinimalPhoneticVerifier("[púṅnos]").verify_step("APPLY", "queda de -m final", "IIIe s.", "[púṅns]")[0])

    def test_declared_rule_must_match_the_observed_transition(self):
        tokenize = segment_bourciez_tokens
        self.assertIsNotNone(check_rule_plausibility("syncope", tokenize("[bonitáte]"), tokenize("[bonitá]")))
        self.assertIsNotNone(check_rule_plausibility("palatalisation de /s/ en /n/", tokenize("[púṅnos]"), tokenize("[púṅnōs]")))
        self.assertIsNotNone(check_rule_plausibility("palatalisation de /s/ en /n/", tokenize("[púṅnōs]"), tokenize("[púṅnōz]")))
        self.assertIsNotNone(check_rule_plausibility("syncope et palatalisation", tokenize("[bonitáte]"), tokenize("[bontáte]")))
        self.assertIsNotNone(check_rule_plausibility("sonorisation_intervocalique", tokenize("[atá]"), tokenize("[aδá]")))
        self.assertIsNotNone(check_rule_plausibility("syncope", tokenize("[atá]"), tokenize("[at]")))
        self.assertIsNotNone(check_rule_plausibility("apocope", tokenize("[bonitáte]"), tokenize("[bontáte]")))

    def test_source_segment_must_match_name_and_family_is_token(self):
        tokenize = segment_bourciez_tokens
        self.assertIsNotNone(check_rule_plausibility("syncope de /u/", tokenize("[bonitáte]"), tokenize("[bontáte]")))
        self.assertIsNone(check_rule_plausibility("syncope de /i/", tokenize("[bonitáte]"), tokenize("[bontáte]")))
        self.assertIsNotNone(check_rule_plausibility("sonorisation intervocalique de /p/", tokenize("[atá]"), tokenize("[adá]")))
        self.assertIsNotNone(check_rule_plausibility("falsesyncope", tokenize("[bonitáte]"), tokenize("[bontáte]")))

    def test_stress_must_be_on_a_vowel_in_input_and_evaluator(self):
        self.assertIsNotNone(check_bourciez_alphabet("[ṕata]"))
        self.assertEqual(count_tonic_vowels("[ṕata]"), 0)
        with self.assertRaises(ValueError):
            MinimalPhoneticVerifier("[ṕata]")

    def test_incomplete_and_consonant_nasal_are_not_positive(self):
        initial = [{"form": "[bonitáte]", "century_val": -2}]
        self.assertTrue(all(c.status == "NOT_REACHED" for c in eval_bonitate(initial, False, -2)))
        trace = [{"form": "[púṅnos]", "century_val": -2}, {"form": "[púṇ̃os]", "century_val": 10}]
        checks = eval_pugnos(trace, False, 10)
        self.assertNotEqual(checks[1].status, "PASSED")

    def test_repeated_chronology_rejection_never_calls_auditor(self):
        outputs = [model_response("APPLY", "síncope", c, "bonté") for c in ("VIIe s.", "VIIIe s.", "VIIe s.")]
        with patch("pact_panphon_agent.call_ollama_chat", side_effect=[(out, STATS) for out in outputs]) as call:
            result = PactPanPhonAgent(OllamaConfig(), max_turns=28).run("[bonitáte]", "bonté")
        self.assertEqual(result.finish_reason, "repeated_rejection")
        self.assertEqual(result.turns_used, 3)
        self.assertEqual(len(result.trace), 1)
        self.assertEqual(call.call_count, 3)
        self.assertTrue(all(c.kwargs.get("role", "proposer") == "proposer" for c in call.call_args_list))

    def test_auditor_rejection_does_not_commit_tentative_step(self):
        response = model_response("APPLY", "apocope", "IIIe s.", "[bonitát]")
        verdict = json.dumps({"chronology_ok": False, "phonetic_context_ok": True, "approved": False, "reason": "rejeitado", "observed_changes": [{"removed": ["e"], "added": []}]})
        with patch("pact_panphon_agent.call_ollama_chat", side_effect=[(response, STATS), (verdict, STATS)]) as call:
            result = PactPanPhonAgent(OllamaConfig(), max_turns=1).run("[bonitáte]", "bonté")
        self.assertEqual(call.call_count, 2)
        self.assertEqual(call.call_args_list[1].kwargs["role"], "auditor")
        self.assertEqual(result.final_form, "[bonitáte]")
        self.assertEqual(len(result.trace), 1)
        self.assertIn("auditor_rejected", [e["event"] for e in result.events])

    def test_approved_step_is_committed_then_abstention_retains_trace(self):
        response = model_response("APPLY", "apocope", "IIIe s.", "[bonitát]")
        verdict = json.dumps({"chronology_ok": True, "phonetic_context_ok": True, "approved": True, "observed_changes": [{"removed": ["e"], "added": []}]})
        abstain = model_response("ABSTAIN", "indeterminado", "IIIe s.", "[bonitát]")
        with patch("pact_panphon_agent.call_ollama_chat", side_effect=[(response, STATS), (verdict, STATS), (abstain, STATS)]) as call:
            result = PactPanPhonAgent(OllamaConfig(), max_turns=3).run("[bonitáte]", "bonté")
        self.assertEqual(result.finish_reason, "abstained")
        self.assertEqual(result.final_form, "[bonitát]")
        self.assertEqual(len(result.trace), 2)
        self.assertIn("IIIe s. [bonitát] (apocope)", call.call_args_list[2].args[0][-1]["content"])

    def test_auditor_wrong_changed_segment_cannot_approve(self):
        response = model_response("APPLY", "apocope", "IIIe s.", "[bonitát]")
        verdict = json.dumps({"chronology_ok": True, "phonetic_context_ok": True, "approved": True,
                              "reason": "perdeu i", "observed_changes": [{"removed": ["i"], "added": []}]})
        with patch("pact_panphon_agent.call_ollama_chat", side_effect=[(response, STATS), (verdict, STATS)]):
            result = PactPanPhonAgent(OllamaConfig(), max_turns=1).run("[bonitáte]", "bonté")
        self.assertEqual(result.final_form, "[bonitáte]")
        self.assertTrue(any("AUDITOR_CHANGE_MISMATCH" in e.get("detail", "") for e in result.events))

    def test_identical_noop_with_different_rule_names_stops(self):
        outputs = [model_response("APPLY", rule, "IIIe s.", "[bonitáte]") for rule in ("syncope", "apocope", "palatalisation")]
        with patch("pact_panphon_agent.call_ollama_chat", side_effect=[(out, STATS) for out in outputs]) as call:
            result = PactPanPhonAgent(OllamaConfig(), max_turns=28).run("[bonitáte]", "bonté")
        self.assertEqual(result.finish_reason, "repeated_rejection")
        self.assertEqual(call.call_count, 3)

    def test_truncated_response_is_logged_and_not_applied(self):
        raw = model_response("APPLY", "apocope", "IIIe s.", "[bonitát]")
        with patch("pact_panphon_agent.call_ollama_chat", return_value=(raw, {**STATS, "done_reason": "length"})):
            result = PactPanPhonAgent(OllamaConfig(), max_turns=1).run("[bonitáte]", "bonté")
        self.assertEqual(result.final_form, "[bonitáte]")
        self.assertEqual(result.events[0]["response"], raw)
        self.assertIn("OUTPUT_TRUNCATED", result.events[0]["detail"])

    def test_missing_evaluator_is_inconclusive(self):
        record = {"latin": "[nŏ́ktem]", "block": "X", "target": "nuit", "submitted": False, "trace": []}
        with tempfile.TemporaryDirectory() as directory:
            source, output = Path(directory) / "results.json", Path(directory) / "eval.json"
            source.write_text(json.dumps([record], ensure_ascii=False), encoding="utf8")
            evaluation = evaluate_results(source, output)["evaluations"][0]
        self.assertIsNone(evaluation["philological_score"])
        self.assertTrue(any(c["status"] == "INCONCLUSIVE" for c in evaluation["checks"]))
        self.assertNotIn("[Rwá]", EXPECTED_FINAL_BOURCIEZ[normalize_nfc("[lḗgem]")])

    def test_suite_coverage_and_notation(self):
        suite = json.loads((Path(__file__).parent / "test_suite_v4_25_heldout.json").read_text(encoding="utf8"))
        self.assertEqual(len(suite), 25)
        self.assertEqual(sum(normalize_nfc(x["latin"]) in WORD_EVALUATORS for x in suite), 15)
        self.assertIsNotNone(check_bourciez_alphabet(suite[21]["latin"]))
        self.assertTrue(any(check_bourciez_alphabet(form) for form in suite[14]["target_bourciez"]))

    def test_v5_execution_fails_closed_for_reserved_or_unsupported(self):
        suite = Path(__file__).parent / "test_suite_v5_40_heldout.json"
        with self.assertRaisesRegex(ValueError, "reservados bloqueados"):
            load_suite(suite)
        with self.assertRaisesRegex(ValueError, "Sem avaliador"):
            load_suite(suite, block_filter="I_novas_leonard_40")
        with self.assertRaisesRegex(ValueError, "Gabarito de loi"):
            load_suite(suite, block_filter="E_agreg")

    def test_v5_examples_show_why_proposed_checks_are_not_certified(self):
        jump = [{"form": "[prŏ́bam]", "century_val": -2}, {"form": "[prœ́v]", "century_val": 18}]
        checks = proposed.eval_probam(jump, True, 18)
        self.assertTrue(all(c.passed for c in checks))  # skips the alleged intermediate stages
        checks = proposed.eval_portam([], False, -2)
        self.assertEqual(checks[0].status, "PASSED")  # absence of evidence on an empty trace

    def test_missing_suite_does_not_fall_back(self):
        with self.assertRaises(FileNotFoundError):
            load_suite(Path("this_suite_does_not_exist.json"))

    def test_v7_audit_and_block_before_inference(self):
        audit = audit_spec()
        self.assertEqual(audit["words"], 40)
        self.assertEqual(audit["active_evaluators"], 0)
        self.assertEqual(len(audit["stages_without_predicates"]), 14)
        self.assertEqual(audit["positive_cases_with_real_trace"], 0)
        self.assertTrue(any(item["target"] == "vertu" for item in audit["candidate_exposure_evidence"]))
        with self.assertRaisesRegex(ValueError, "Sem avaliador"):
            load_suite(SPEC)

    def test_v7_inconclusive_is_not_a_failure_rate(self):
        record = {"latin": "[wĭrtū́tem]", "block": "leonard_cap03_tonicas", "target": "vertu", "submitted": False, "trace": []}
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "results.json"
            source.write_text(json.dumps([record], ensure_ascii=False), encoding="utf8")
            report = evaluate_results(source, suite_path=SPEC)
        self.assertEqual(report["evaluations"][0]["partition"], "candidate_pending_local_audit")
        self.assertIsNone(report["evaluations"][0]["completed_word_pass"])
        self.assertEqual(report["inconclusive_runs"], 1)
        self.assertEqual(report["evaluable_runs"], 0)
        self.assertIsNone(report["completed_word_pass_rate"])


if __name__ == "__main__":
    unittest.main()
