# LLM-as-a-judge on the agents' steps (dev)

Judge: Claude Opus 5.5, on the 1844 submitted steps of every run in `runs/react/loop1/` to `runs/react/loop4/` and `runs/workflow/` (not the archive) and of the GPT-5 baseline (`runs/baselines/gpt5-v4/`).
All verdicts, step by step: `judge_dev.csv`.

| variation | config | runs | words | steps with a change | 1. change in the jury's steps | 2. and conditions met | 3. and applied right (= fully right) | fully right steps per word |
|---|---|---|---|---|---|---|---|---|
| 8B, Latin tool | qwen8b_agent-latin | 3 | 24 | 82 | 37 (45%) | 24 (29%) | **12 (15%)** | 0.5 |
| 8B, + `rules_in_period` only | qwen8b_agent-period | 3 | 24 | 104 | 28 (27%) | 17 (16%) | **7 (7%)** | 0.3 |
| 8B, + example | qwen8b_agent-period-ex | 3 | 22 | 117 | 20 (17%) | 10 (9%) | **3 (3%)** | 0.1 |
| 8B, + writer | qwen8b_agent-period-write | 1 | 8 | 49 | 18 (37%) | 12 (24%) | **6 (12%)** | 0.8 |
| 8B, workflow by century | qwen8b_workflow-centuries | 1 | 8 | 48 | 26 (54%) | 23 (48%) | **20 (42%)** | 2.5 |
| 14B, Latin tool | qwen14b_agent-latin | 3 | 24 | 88 | 50 (57%) | 42 (48%) | **28 (32%)** | 1.2 |
| 14B, + rule tools and example | qwen14b_agent-latin-rules-ex | 3 | 24 | 142 | 50 (35%) | 44 (31%) | **32 (23%)** | 1.3 |
| 14B, + `rules_in_period` only | qwen14b_agent-period | 3 | 24 | 126 | 40 (32%) | 30 (24%) | **18 (14%)** | 0.8 |
| 14B, + writer | qwen14b_agent-period-write | 1 | 8 | 38 | 9 (24%) | 9 (24%) | **7 (18%)** | 0.9 |
| GPT-5, Latin tool | gpt5_agent-latin | 1 | 8 | 64 | 56 (88%) | 53 (83%) | **53 (83%)** | 6.6 |
| GPT-5, + `rules_in_period` only | gpt5_agent-period | 3 | 24 | 296 | 268 (91%) | 263 (89%) | **257 (87%)** | 10.7 |
| GPT-5, + example | gpt5_agent-period-ex | 3 | 24 | 332 | 311 (94%) | 311 (94%) | **305 (92%)** | 12.7 |
| GPT-5, baseline (no tools) | gpt5-v4 | 3 | 24 | 201 | 176 (88%) | 170 (85%) | **168 (84%)** | 7.0 |

## Method

For each step, the judge looks at the jury's steps for the word, the model's previous form, its new form and its explanation.
Steps that claim no change (initial form, "no rule applies", "stabilisation") are left out.

1. **Change in the jury's steps?** Yes only if all of these are true:
   - the jury has this change in this word, on the same sound (several jury steps in one go are accepted, e.g. k > š);
   - if the step names a rule, it is the rule for this change;
   - if the step has several changes, all of them are right.
2. **Conditions met?** Asked only if the answer to 1 is yes. Could the change happen in the form the model had just before this step
   (the right sound is there, with the right neighbours, stress and syllable)?
3. **Applied right?** Also asked only if the answer to 1 is yes. The new form is compared with the model's own previous form. Yes only if:
   - the change is visible in the new form;
   - no other sound changed.

In the table, each column keeps only the steps that also passed the column before. "Fully right" means three times yes.

Never counted against a step (question 2 is the exception: an earlier error can remove the conditions of a change): errors from earlier steps, the date, the order, the reason given, missing brackets,
IPA symbols, missing stress or length marks.

## Limits

- One judge, not blind (it knew which variation it was reading), and not checked by a person.
- The method was made stricter after a first reading. Steps that were already "no" to question 1 were not read again.
- The runs with the Latin tool only and the GPT-5 baseline name no rule, so the rule name cannot be wrong: their percentages are not directly comparable.
- The percentages do not show what is missing: the jury has about 15 steps per word. See the last column.
- `period-ex` includes its third run, with only 6 words. `period-write` and `workflow-centuries` have one run. GPT-5 has one run for `agent-latin`.
- General Latin vowel changes (e.g. ĕ > ę) are accepted even when the jury does not write them as a step for this word.
- This is not the score of `comparison_dev.md`, which compares the whole form with the jury's.
