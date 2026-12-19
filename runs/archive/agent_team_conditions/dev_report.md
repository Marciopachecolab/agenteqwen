# agent_team_conditions — dev

Model `qwen3:8b`, prompt `v4`, last run 2026-12-16T21:05:16+00:00.

Change from `agent/agent_team_filter`: the reviewer must check at least one condition before it decides (in agent_team_filter it could leave the list empty, and then refused good rules); if the list is still empty, it is asked again

## Summary

| | |
|---|---|
| words scored | 1/8 |
| Latin form correct | 1/1 |
| final form correct | 0/1 |
| jury steps found, exact (recall) | 0.00 |
| model steps that are right, exact (precision) | 0.00 |
| order (words with 2+ steps found) | – |
| dates | – |
| weighted score: etymon / steps | 1.00 / 0.00 |

Errors (number of model steps with each tag): missing_chars 3, diacritic 2, stress 1, substituted_chars 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/4 | – | ✗ | – | missing_chars, diacritic, stress |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantā́rĕ] | ✓ |
| 1 | [kantáre] | | not found |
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
| 1 | [kantā́rę] | 1: [kantáre] | diacritic:1 |
| 2 | [kantā́r] | 1: [kantáre] | missing_chars:1 |
| 3 | [kantã́r] | 1: [kantáre] | diacritic:1, missing_chars:1 |
| 4 | [kantã́] | 1: [kantáre] | stress, substituted_chars:1, missing_chars:2 |
