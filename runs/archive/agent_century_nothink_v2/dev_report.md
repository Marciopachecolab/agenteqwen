# agent_century_nothink_v2 — dev

Model `qwen3:8b`, prompt `v4`, last run 2026-12-16T19:20:05+00:00.

Change from `agent/agent_century_nothink`: centuries close less easily: a form sent back unchanged counts as 'this rule does not apply' (skipped) instead of a rejection, 3 rejections block only that rule and not the whole century, and the call limit is the number of rules + 5 instead of 8 (agent_century.py)

## Summary

| | |
|---|---|
| words scored | 1/8 |
| Latin form correct | 1/1 |
| final form correct | 0/1 |
| jury steps found, exact (recall) | 0.08 |
| model steps that are right, exact (precision) | 0.25 |
| order (words with 2+ steps found) | – |
| dates | 0.00 |
| weighted score: etymon / steps | 1.00 / 0.06 |

Errors (number of model steps with each tag): wrong_date 1, extra_chars 1, substituted_chars 1, missing_chars 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 1/13 | 1/4 | – | ✗ | 0.00 | wrong_date, extra_chars, substituted_chars |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantā́rĕ] | ✓ |
| 1 | [kantáre] | [kantā́rē] (step 1) | ✓ wrong_date |
| 2 | [k̮antáre] | | not found |
| 3 | [t̮antáre] | | not found |
| 4 | [t͜šantáre] | | not found |
| 5 | [t͜šantáęre] | | not found |
| 6 | [t͜šantę̄́re] | | not found |
| 7 | [tšantę̄́re] | | not found |
| 8 | [tšantę̄́r] | | not found |
| 9 | [tšãntę̄́r] | | not found |
| 10 | [tšãntẹ̄́r] | | not found |
| 11 | [šãntẹ́r] | | not found |
| 12 | [šãntẹ́] | | not found |
| 13 | [šãtẹ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 2 | [kantā́rœē] | 1: [kantáre] | extra_chars:1 |
| 3 | [kantā́rœ] | 1: [kantáre] | substituted_chars:1 |
| 4 | [kantā́r] | 1: [kantáre] | missing_chars:1 |
