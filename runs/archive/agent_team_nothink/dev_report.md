# agent_team_nothink — dev

Model `qwen3:8b`, prompt `v4`, last run 2026-12-16T20:12:39+00:00.

Change from `agent/agent_team`: same as agent_team, with Qwen's thinking turned off (reasoning_effort none), to make it much faster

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

Errors (number of model steps with each tag): diacritic 2, missing_chars 1, substituted_chars 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/3 | – | ✗ | – | diacritic, missing_chars, substituted_chars |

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
| 1 | [kantā́r̮ĕ] | 1: [kantáre] | diacritic:1 |
| 2 | [k̮antā́r̮ĕ] | 2: [k̮antáre] | diacritic:1 |
| 3 | [k̮antā́r̮] | 2: [k̮antáre] | substituted_chars:1, missing_chars:1 |
