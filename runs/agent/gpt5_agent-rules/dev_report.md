# 05_react-v2-gpt5 — dev

Model `gpt-5`, prompt `react-v2`, last run 2026-12-02T17:50:51+00:00.

Change from `baselines/gpt5`: ReAct agent with tools latin_form, rules_in_period, search_rules, get_rule; walks through the derivation period by period (prompt react-v2)

## Summary

| | |
|---|---|
| words scored | 1/8 |
| Latin form correct | 1/1 |
| final form correct | 1/1 |
| jury steps found, exact (recall) | 0.77 |
| model steps that are right, exact (precision) | 0.83 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.90 |
| weighted score: etymon / steps | 1.00 / 0.87 |

Errors (number of model steps with each tag): missing_chars 1, diacritic 1, wrong_date 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 10/13 | 10/12 | 1.00 | ✓ | 0.90 | missing_chars, diacritic, wrong_date |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantā́rĕ] | ✓ |
| 1 | [kantáre] | | not found |
| 2 | [k̮antáre] | [k̮antā́rĕ] (step 1) | ✓ |
| 3 | [t̮antáre] | [t̮antā́rĕ] (step 2) | ✓ |
| 4 | [t͜šantáre] | [t͜šantā́rĕ] (step 3) | ✓ |
| 5 | [t͜šantáęre] | [t͜šantáęrĕ] (step 4) | ✓ |
| 6 | [t͜šantę̄́re] | [t͜šantę̄́rĕ] (step 5) | ✓ |
| 7 | [tšantę̄́re] | | not found |
| 8 | [tšantę̄́r] | [tšantę̄́r] (step 7) | ✓ |
| 9 | [tšãntę̄́r] | | not found |
| 10 | [tšãntẹ̄́r] | [tšãntẹ̄́r] (step 9) | ✓ |
| 11 | [šãntẹ́r] | [šãntẹ̄́r] (step 10) | ✓ |
| 12 | [šãntẹ́] | [šãntẹ̄́] (step 11) | ✓ wrong_date |
| 13 | [šãtẹ́] | [šãtẹ̄́] (step 12) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 6 | [t͜šantę̄́r] | 6: [t͜šantę̄́re] | missing_chars:1 |
| 8 | [tšantẹ̄́r] | 8: [tšantę̄́r] | diacritic:1 |
