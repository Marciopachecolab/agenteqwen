# qwen14b_agent-period — dev

Model `qwen3:14b`, prompt `react-period`, last run 2026-12-19T09:39:34+00:00.

Change from `agent/qwen14b_agent-latin-rules`: search_rules and get_rule removed (from the tools and the prompt): only latin_form and rules_in_period, as in the 8B period runs (prompt react-period)

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 6/8 |
| final form correct | 1/8 |
| jury steps found, exact (recall) | 0.02 |
| model steps that are right, exact (precision) | 0.05 |
| order (words with 2+ steps found) | – |
| dates | 0.50 |
| weighted score: etymon / steps | 0.88 / 0.03 |

Errors (number of model steps with each tag): stress 21, substituted_chars 18, diacritic 15, unrelated 13, missing_chars 10, quantity 3, extra_chars 3, wrong_date 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/3 | – | ✗ | – | missing_chars, substituted_chars, stress |
| bonitate > bonté | ✓ | 1/15 | 1/5 | – | ✓ | 0.00 | diacritic, stress, quantity |
| pugnos > poinz | ✓ | 0/17 | 0/5 | – | ✗ | – | unrelated, diacritic, stress |
| regem > rei | ✓ | 1/11 | 1/6 | – | ✗ | 1.00 | stress, missing_chars, diacritic |
| peccatos > pechiez | ✓ | 0/24 | 0/6 | – | ✗ | – | unrelated |
| cinerem > cendre | ✗ | 0/10 | 0/4 | – | ✗ | – | unrelated, substituted_chars, stress |
| meliorem > meillor | ✗ | 0/12 | 0/8 | – | ✗ | – | stress, substituted_chars, diacritic |
| calidum > chaut | ✓ | 0/16 | 0/7 | – | ✗ | – | substituted_chars, stress, diacritic |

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
| 1 | [kantā́r] | 1: [kantáre] | missing_chars:1 |
| 2 | [tantár] | 1: [kantáre] | substituted_chars:1, missing_chars:1 |
| 3 | [tantaŕ] | 1: [kantáre] | stress, substituted_chars:1, missing_chars:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
| 1 | [bǫnĭtátę] | | not found |
| 2 | [bǫnẹtā́tę] | | not found |
| 3 | [bǫntā́tę] | | not found |
| 4 | [bọntā́tę] | | not found |
| 5 | [bọntā́dę] | | not found |
| 6 | [bọntā́δę] | | not found |
| 7 | [bọntáęδę] | | not found |
| 8 | [bọntę̄́δę] | | not found |
| 9 | [bọntę̄́δ] | | not found |
| 10 | [bọntę̄́θ] | | not found |
| 11 | [bọntę̄́] | | not found |
| 12 | [bọntẹ̄́] | | not found |
| 13 | [bọ̃ntẹ̄́] | | not found |
| 14 | [bǫ̃ntẹ̄́] | | not found |
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ́] ← [bɔ̃.te] (step 5) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bŏnĭtā́tĕ] | 1: [bǫnĭtátę] | diacritic:2 |
| 2 | [bŏnĭtĕ] | 11: [bọntę̄́] | stress, quantity, diacritic:2, extra_chars:1 |
| 3 | [bŏnĕtĕ] | 11: [bọntę̄́] | stress, quantity, diacritic:2, extra_chars:1 |
| 4 | [bǫ̃tę́] ← [bɔ̃.tɛ] | 15: [bǫ̃tẹ́] | diacritic:1 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púṅnōs] | ✓ |
| 1 | [pŭ́ṅnọs] | | not found |
| 2 | [pŭ́yn̮n̮ọs] | | not found |
| 3 | [pọ́yn̮n̮ọs] | | not found |
| 4 | [pọ́yn̮ọs] | | not found |
| 5 | [pọ́yn̮s] | | not found |
| 6 | [pọ́yn̮ts] | | not found |
| 7 | [pọ́i̯nts] | | not found |
| 8 | [pọ́ĩnts] | | not found |
| 9 | [pọ̃́ĩnts] | | not found |
| 10 | [pọ̃́ẹ̃nts] | | not found |
| 11 | [pṹẹ̃nts] | | not found |
| 12 | [pũẹ̃́nts] | | not found |
| 13 | [pwẹ̃́nts] | | not found |
| 14 | [pwẹ̃́ns] | | not found |
| 15 | [pwę̃́ns] | | not found |
| 16 | [pwę̃́n(s)] | | not found |
| 17 | [pwę̃́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [pōnōs] | 1: [pŭ́ṅnọs] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 2 | [pōnō] | 14: [pwẹ̃́ns] | unrelated |
| 3 | [pōnz] | 14: [pwẹ̃́ns] | unrelated |
| 4 | [pǫ̃́nz] ← [pɔ̃nz] | 14: [pwẹ̃́ns] | unrelated |
| 5 | [pǫ̃́z] ← [pɔ̃z] | 17: [pwę̃́] | unrelated |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rḗgĕm] | ✓ |
| 1 | [rḗge] | [rḗgē] (step 1) | ✓ |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | | not found |
| 5 | [rẹ́i̯] | | not found |
| 6 | [rǫ́i̯] | | not found |
| 7 | [rúẹ̯] | | not found |
| 8 | [rwẹ́] | | not found |
| 9 | [rwę́] | | not found |
| 10 | [Rwę́] | | not found |
| 11 | [Rwá] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 2 | [rẹgē] | 2: [rẹ́ge] | stress |
| 3 | [rẹg] | 2: [rẹ́ge] | stress, missing_chars:1 |
| 4 | [rẹ̃g] | 1: [rḗge] | stress, diacritic:1, missing_chars:1 |
| 5 | [rẹg] | 2: [rẹ́ge] | stress, missing_chars:1 |
| 6 | [rę́] ← [rɛ] | 9: [rwę́] | missing_chars:1 |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pekkā́tōs] | ✓ |
| 1 | [pẹkkā́tos] | | not found |
| 2 | [pẹkkā́dos] | | not found |
| 3 | [pẹkk̮ā́dos] | | not found |
| 4 | [pẹtt̮ā́dos] | | not found |
| 5 | [pẹtt͜šā́dos] | | not found |
| 6 | [pẹtt͜šáędos] | | not found |
| 7 | [pẹtt͜šíaędos] | | not found |
| 8 | [pẹtt͜šíęędos] | | not found |
| 9 | [pẹtt͜šíędos] | | not found |
| 10 | [pẹtt͜šíẹdos] | | not found |
| 11 | [pẹtt͜šiẹ́δos] | | not found |
| 12 | [pẹtt͜šíẹδs] | | not found |
| 13 | [pẹtt͜šíẹθs] | | not found |
| 14 | [pẹtt͜šíẹts] | | not found |
| 15 | [pẹttšíẹts] | | not found |
| 16 | [pẹtšíẹts] | | not found |
| 17 | [pe̥tšíẹts] / [pẹtšíẹts] | | not found |
| 18 | [pe̥tšiẹ́ts] / [pẹtšiẹ́ts] | | not found |
| 19 | [pe̥tšyẹ́ts] / [pẹtšyẹ́ts] | | not found |
| 20 | [pe̥šyẹ́s] / [pẹšyẹ́s] | | not found |
| 21 | [pe̥šyẹ́(z)] / [pẹšyẹ́(z)] | | not found |
| 22 | [pe̥š(y)ẹ́(z)] / [pẹš(y)ẹ́(z)] | | not found |
| 23 | [pœšẹ́(z)] / [pẹšẹ́(z)] | | not found |
| 24 | [pẹšẹ́(z)] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [pekkā́tōs] > [pet̮ā́tōs] | 1: [pẹkkā́tos] | unrelated |
| 2 | [pet̮ā́tōs] > [pet̮ẹ́tōs] | 4: [pẹtt̮ā́dos] | unrelated |
| 3 | [pet̮ẹ́tōs] > [pet̮ẹ́i̯tōs] | 4: [pẹtt̮ā́dos] | unrelated |
| 4 | [pet̮ẹ́i̯tōs] > [pet̮ẹ́i̯tọ̃] | 14: [pẹtt͜šíẹts] | unrelated |
| 5 | [pet̮ẹ́i̯tọ̃] > [pēki̯e̥z] | 4: [pẹtt̮ā́dos] | unrelated |
| 6 | [pēki̯e̥z]>[pękí] ← [pēki̯e̥z] > [pɛki] | 1: [pẹkkā́tos] | unrelated |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kĭ́nĕrĕm] | ✗ parentheses |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | | not found |
| 3 | [tsẹ́ndrę] | | not found |
| 4 | [tsẹ́ndre̥] | | not found |
| 5 | [tsẹ̃́ndre̥] | | not found |
| 6 | [tsã́ndre̥] | | not found |
| 7 | [sã́ndre̥] | | not found |
| 8 | [sã́ndrœ] | | not found |
| 9 | [sã́drœ] | | not found |
| 10 | [sã́dR] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kĭ́rĕm] | 1: [kẹ́nęrę] | unrelated |
| 2 | [kĭ́rę] ← [kĭ́rɛ] | 1: [kẹ́nęrę] | stress, substituted_chars:1, missing_chars:2 |
| 3 | [kĭ́rę̃] ← [kĭ́rɛ̃] | 1: [kẹ́nęrę] | unrelated |
| 4 | [cę̃́dR] ← [cɛ̃dʁ] | 10: [sã́dR] | substituted_chars:2 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕ́lĭŏr] | ✗ stress, quantity, missing_chars:2 |
| 1 | [melyṓre] | | not found |
| 2 | [meyl̮yọ́re] / [mel̮ọ́re] | | not found |
| 3 | [mẹyl̮yọ́re] / [mẹl̮ọ́re] | | not found |
| 4 | [mẹyl̮yọ́ure] / [mẹl̮ọ́ure] | | not found |
| 5 | [mẹl̮ọ́ur] | | not found |
| 6 | [mẹl̮ẹ́ur] | | not found |
| 7 | [męl̮œ̣́ur] | | not found |
| 8 | [męl̮œ̣́r] | | not found |
| 9 | [męl̮œ̣́r] / [męyœ̣́r] | | not found |
| 10 | [męl̮œ̣́] | | not found |
| 11 | [męl̮œ̨́R] | | not found |
| 12 | [męyœ̨́R] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [mę́lĭŏr] ← [mɛ́lĭŏr] | 1: [melyṓre] | stress, quantity, diacritic:1, substituted_chars:1, missing_chars:1 |
| 2 | [mę́lĭǫr] ← [mɛ́lĭǫr] | 7: [męl̮œ̣́ur] | stress, diacritic:1, substituted_chars:2 |
| 3 | [mę́lĭǭr] ← [mɛ́lĭǭr] | 7: [męl̮œ̣́ur] | stress, diacritic:1, substituted_chars:2 |
| 4 | [mę́lĭǭ̃r] ← [mɛ́lĭǭ̃r] | 7: [męl̮œ̣́ur] | stress, diacritic:1, substituted_chars:2 |
| 5 | [mę́lĭǭ̃́r] ← [mɛ́lĭǭ̃́r] | 7: [męl̮œ̣́ur] | stress, diacritic:1, substituted_chars:2 |
| 6 | [mę́lĭw̃r] ← [mɛ́lĭw̃r] | 7: [męl̮œ̣́ur] | stress, diacritic:1, substituted_chars:2 |
| 7 | [mę́lĭwr] ← [mɛ́lĭwr] | 7: [męl̮œ̣́ur] | stress, diacritic:1, substituted_chars:2 |
| 8 | [mę́lüwr] ← [mɛ́lywr] | 7: [męl̮œ̣́ur] | stress, diacritic:1, substituted_chars:2 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kắlĭdŭm] | ✓ |
| 1 | [kálĭdŭ(m)] | | not found |
| 2 | [kál(ĭ)dŭ] | | not found |
| 3 | [káłdŭ] | | not found |
| 4 | [k̮áłdŭ] | | not found |
| 5 | [t̮áłdŭ] | | not found |
| 6 | [t͜šáłdŭ] | | not found |
| 7 | [t͜šáłdọ] | | not found |
| 8 | [tšáłdọ] | | not found |
| 9 | [tšáłd] | | not found |
| 10 | [tšáłt] | | not found |
| 11 | [tšáu̯t] | | not found |
| 12 | [šáu̯t] | | not found |
| 13 | [šáu̯(t)] | | not found |
| 14 | [šáọ] | | not found |
| 15 | [šấọ] | | not found |
| 16 | [šọ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [k̮álidum] | 1: [kálĭdŭ(m)] | diacritic:1 |
| 2 | [t̮álidum] | 1: [kálĭdŭ(m)] | substituted_chars:1 |
| 3 | [t̮ẹlidum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:2 |
| 4 | [tšẹlidum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:2, extra_chars:1 |
| 5 | [šẹlidum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:2 |
| 6 | [šolidum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:2 |
| 7 | [šol] | 14: [šáọ] | unrelated |
