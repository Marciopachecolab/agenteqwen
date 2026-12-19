# agent_century — dev

Model `qwen3:8b`, prompt `v4`, last run 2026-12-15T17:43:57+00:00.

Change from `agent/agent_stepwise`: same century-by-century driving as agent_stepwise, but inside each century a small ReAct loop: the model applies rules one at a time with apply_rule, each step checked by check_step (rejected steps come back with the problems), and ends the century with done_century; only accepted steps go into the answer (agent_century.py)

## Summary

| | |
|---|---|
| words scored | 1/8 |
| Latin form correct | 1/1 |
| final form correct | 0/1 |
| jury steps found, exact (recall) | 0.15 |
| model steps that are right, exact (precision) | 0.25 |
| order (words with 2+ steps found) | 1.00 |
| dates | 1.00 |
| weighted score: etymon / steps | 1.00 / 0.35 |

Errors (number of model steps with each tag): extra_chars 5, substituted_chars 5, stress 2, unrelated 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 2/13 | 2/8 | 1.00 | ✗ | 1.00 | extra_chars, substituted_chars, stress |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantā́rĕ] | ✓ |
| 1 | [kantáre] | | not found |
| 2 | [k̮antáre] | [k̮antā́rĕ] (step 1) | ✓ |
| 3 | [t̮antáre] | [t̮antā́rĕ] (step 2) | ✓ |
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
| 3 | [t̮intíẹrĕ] | 3: [t̮antáre] | stress, substituted_chars:2, extra_chars:1 |
| 4 | [t̮intíẹr] | 11: [šãntẹ́r] | stress, substituted_chars:2, extra_chars:1 |
| 5 | [t̮intiẹ́r] | 11: [šãntẹ́r] | substituted_chars:2, extra_chars:1 |
| 6 | [t̮intyẹ́r] | 11: [šãntẹ́r] | substituted_chars:2, extra_chars:1 |
| 7 | [t̮intyẹ́] | 12: [šãntẹ́] | substituted_chars:2, extra_chars:1 |
| 8 | [t̮intyę́] | 3: [t̮antáre] | unrelated |
