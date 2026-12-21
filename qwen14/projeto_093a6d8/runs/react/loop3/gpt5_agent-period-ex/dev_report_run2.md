# gpt5_agent-period-ex — dev, run 2

Model `gpt-5`, prompt `react-period-ex`, last run 2026-12-19T14:16:10+00:00.

Change from `agent/qwen14b_agent-latin-rules-ex`: GPT-5 (Azure) instead of qwen3:14b; search_rules and get_rule removed, from the tools and the prompt (react-period-ex)

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 6/8 |
| final form correct | 4/8 |
| jury steps found, exact (recall) | 0.35 |
| model steps that are right, exact (precision) | 0.32 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.88 |
| weighted score: etymon / steps | 1.00 / 0.48 |

Errors (number of model steps with each tag): diacritic 41, missing_chars 27, substituted_chars 23, extra_chars 11, stress 11, wrong_date 5, parentheses 4, tie_bar 2

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 5/13 | 5/12 | 1.00 | ✓ | 0.60 | diacritic, wrong_date, missing_chars |
| bonitate > bonté | ✓ | 5/15 | 5/14 | 1.00 | ✓ | 0.80 | substituted_chars, extra_chars, diacritic |
| pugnos > poinz | ✓ | 3/17 | 3/18 | 1.00 | ✗ | 1.00 | missing_chars, diacritic, substituted_chars |
| regem > rei | ✓ | 9/11 | 9/14 | 1.00 | ✓ | 0.89 | diacritic, missing_chars, stress |
| peccatos > pechiez | ✓ | 0/24 | 0/14 | – | ✗ | – | diacritic, substituted_chars, missing_chars |
| cinerem > cendre | ✗ | 6/10 | 6/16 | 1.00 | ✓ | 0.83 | diacritic, substituted_chars, missing_chars |
| meliorem > meillor | ✗ | 1/12 | 1/13 | – | ✗ | 1.00 | diacritic, substituted_chars, missing_chars |
| calidum > chaut | ✓ | 7/16 | 7/14 | 1.00 | ✗ | 1.00 | parentheses, tie_bar, missing_chars |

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
| 8 | [tšantę̄́r] | [tšantę̄́r] (step 6) | ✓ |
| 9 | [tšãntę̄́r] | | not found |
| 10 | [tšãntẹ̄́r] | [tšãntẹ̄́r] (step 8) | ✓ |
| 11 | [šãntẹ́r] | [šãntẹ̄́r] (step 9) | ✓ |
| 12 | [šãntẹ́] | [šãntẹ̄́] (step 10) | ✓ wrong_date |
| 13 | [šãtẹ́] | [šãtẹ́] (step 12) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kantárę] | 1: [kantáre] | diacritic:1 |
| 2 | [t͜šantárę] | 4: [t͜šantáre] | diacritic:1 |
| 3 | [t͜šantáęrę] | 5: [t͜šantáęre] | diacritic:1 |
| 4 | [t͜šantę̄́rę] | 6: [t͜šantę̄́re] | diacritic:1 |
| 5 | [t͜šantę̄́r] | 6: [t͜šantę̄́re] | missing_chars:1 |
| 7 | [tšantẹ̄́r] | 8: [tšantę̄́r] | diacritic:1 |
| 11 | [šãtẹ̄́] | 13: [šãtẹ́] |  |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
| 1 | [bǫnĭtátę] | [bǫnĭtátę] (step 1) | ✓ |
| 2 | [bǫnẹtā́tę] | [bǫnẹtátę] (step 2) | ✓ |
| 3 | [bǫntā́tę] | [bǫntátę] (step 3) | ✓ |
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
| 14 | [bǫ̃ntẹ̄́] | [bǫ̃ntẹ̄́] (step 13) | ✓ wrong_date |
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ̄́] (step 14) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 4 | [bǫntá̄tę] | 3: [bǫntā́tę] |  |
| 5 | [bǫntáętę] | 3: [bǫntā́tę] | extra_chars:1 |
| 6 | [bǫntę̄́tę] | 3: [bǫntā́tę] | substituted_chars:1 |
| 7 | [bọntę̄́tę] | 4: [bọntā́tę] | substituted_chars:1 |
| 8 | [bọntẹ̄́tę] | 4: [bọntā́tę] | substituted_chars:1 |
| 9 | [bọ̃ntẹ̄́tę] | 3: [bǫntā́tę] | diacritic:1, substituted_chars:1 |
| 10 | [bǫ̃ntẹ̄́tę] | 3: [bǫntā́tę] | diacritic:1, substituted_chars:1 |
| 11 | [bǫ̃ntẹ̄́te̥] | 14: [bǫ̃ntẹ̄́] | extra_chars:2 |
| 12 | [bǫ̃ntẹ̄́tœ] | 14: [bǫ̃ntẹ̄́] | extra_chars:2 |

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
| 7 | [pọ́i̯nts] | [pọ́i̯nts] (step 7) | ✓ |
| 8 | [pọ́ĩnts] | [pọ́ĩnts] (step 8) | ✓ |
| 9 | [pọ̃́ĩnts] | [pọ̃́ĩnts] (step 9) | ✓ |
| 10 | [pọ̃́ẹ̃nts] | | not found |
| 11 | [pṹẹ̃nts] | | not found |
| 12 | [pũẹ̃́nts] | | not found |
| 13 | [pwẹ̃́nts] | | not found |
| 14 | [pwẹ̃́ns] | | not found |
| 15 | [pwę̃́ns] | | not found |
| 16 | [pwę̃́n(s)] | [pwę̃́n] (step 17) | ≈ parentheses |
| 17 | [pwę̃́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [pún̮n̮ōs] | 2: [pŭ́yn̮n̮ọs] | diacritic:1, missing_chars:1 |
| 2 | [pọ́n̮n̮ōs] | 3: [pọ́yn̮n̮ọs] | diacritic:1, missing_chars:1 |
| 3 | [pọ́n̮n̮s] | 5: [pọ́yn̮s] | substituted_chars:1 |
| 4 | [pọ́n̮n̮ts] | 6: [pọ́yn̮ts] | substituted_chars:1 |
| 5 | [pọ́i̯n n̮ts] | 7: [pọ́i̯nts] | extra_chars:2 |
| 6 | [pọ́i̯n i̯nts] | 7: [pọ́i̯nts] | extra_chars:3 |
| 10 | [pọ̃́ĩns] | 9: [pọ̃́ĩnts] | missing_chars:1 |
| 11 | [pọ̃́ĩnz] | 9: [pọ̃́ĩnts] | substituted_chars:1, missing_chars:1 |
| 12 | [pọ̃́ĩn] | 9: [pọ̃́ĩnts] | missing_chars:2 |
| 13 | [pǫ̃́ĩn] | 8: [pọ́ĩnts] | diacritic:1, missing_chars:2 |
| 14 | [pṹẹ̯̃n] | 11: [pṹẹ̃nts] | diacritic:1, missing_chars:2 |
| 15 | [pũẹ̃́n] | 11: [pṹẹ̃nts] | stress, missing_chars:2 |
| 16 | [pwẹ̃́n] | 14: [pwẹ̃́ns] | missing_chars:1 |
| 18 | [pwę̃] | 17: [pwę̃́] | stress |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rḗgĕm] | ✓ |
| 1 | [rḗge] | [rḗgĕ] (step 1) | ✓ |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | [rẹ̄́y] (step 6) | ✓ |
| 5 | [rẹ́i̯] | [rẹ̄́i̯] (step 7) | ✓ |
| 6 | [rǫ́i̯] | [rǫ́i̯] (step 8) | ✓ |
| 7 | [rúẹ̯] | [rúẹ̯] (step 9) | ✓ |
| 8 | [rwẹ́] | [rwẹ́] (step 11) | ✓ wrong_date |
| 9 | [rwę́] | [rwę́] (step 12) | ✓ |
| 10 | [Rwę́] | [Rwę́] (step 13) | ✓ |
| 11 | [Rwá] | [Rwá] (step 14) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 2 | [rẹ́gę] | 2: [rẹ́ge] | diacritic:1 |
| 3 | [rẹ́yyę] | 3: [rẹ́yye] | diacritic:1 |
| 4 | [rẹ̄́yyę] | 3: [rẹ́yye] | diacritic:1 |
| 5 | [rẹ̄́yy] | 3: [rẹ́yye] | missing_chars:1 |
| 10 | [ruẹ́] | 7: [rúẹ̯] | stress, diacritic:1 |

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
| 1 | [pękkátọs] | 1: [pẹkkā́tos] | diacritic:2 |
| 2 | [pẹkkátọs] | 1: [pẹkkā́tos] | diacritic:1 |
| 3 | [pekk̮átọs] | 1: [pẹkkā́tos] | diacritic:3 |
| 4 | [pekt̮átọs] | 1: [pẹkkā́tos] | diacritic:2, substituted_chars:1 |
| 5 | [pekt͜šátọs] | 1: [pẹkkā́tos] | diacritic:2, substituted_chars:1, extra_chars:1 |
| 6 | [pekt͜šíẹtọs] | 14: [pẹtt͜šíẹts] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 7 | [pet͜šíẹtọs] | 14: [pẹtt͜šíẹts] | substituted_chars:1, extra_chars:1, missing_chars:1 |
| 8 | [pet͜šíẹts] | 14: [pẹtt͜šíẹts] | substituted_chars:1, missing_chars:1 |
| 9 | [petšíẹts] | 16: [pẹtšíẹts] | diacritic:1 |
| 10 | [petši̯ets] | 16: [pẹtšíẹts] | stress, diacritic:3 |
| 11 | [petšẹts] | 16: [pẹtšíẹts] | stress, diacritic:1, missing_chars:1 |
| 12 | [petšẹs] | 16: [pẹtšíẹts] | stress, diacritic:1, missing_chars:2 |
| 13 | [pešẹs] | 20: [pe̥šyẹ́s] | stress, diacritic:1, missing_chars:1 |
| 14 | [pešẹ] | 23: [pœšẹ́(z)] | stress, substituted_chars:1, missing_chars:1 |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kĭ́nĕrĕm] | ✗ parentheses |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | | not found |
| 3 | [tsẹ́ndrę] | | not found |
| 4 | [tsẹ́ndre̥] | [tsẹ́ndre̥] (step 9) | ✓ |
| 5 | [tsẹ̃́ndre̥] | [tsẹ̃́ndre̥] (step 10) | ✓ |
| 6 | [tsã́ndre̥] | [tsã́ndre̥] (step 11) | ✓ |
| 7 | [sã́ndre̥] | [sã́ndre̥] (step 12) | ✓ |
| 8 | [sã́ndrœ] | [sã́ndrœ] (step 13) | ✓ |
| 9 | [sã́drœ] | | not found |
| 10 | [sã́dR] | [sã́dR] (step 16) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kĭ́nĕre] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 2 | [kĭ́nre] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [kẹ́nre] | 1: [kẹ́nęrę] | diacritic:1, missing_chars:1 |
| 4 | [k̮ẹ́nre] | 1: [kẹ́nęrę] | diacritic:2, missing_chars:1 |
| 5 | [t̮ẹ́nre] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 6 | [t͜sẹ́nre] | 2: [t͜sẹ́ndrę] | diacritic:1, missing_chars:1 |
| 7 | [t͜sẹ́ndre] | 2: [t͜sẹ́ndrę] | diacritic:1 |
| 8 | [tsẹ́ndre] | 3: [tsẹ́ndrę] | diacritic:1 |
| 14 | [sã́ndRœ] | 8: [sã́ndrœ] | substituted_chars:1 |
| 15 | [sã́dRœ] | 9: [sã́drœ] | substituted_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlĭṓrĕm] | ✗ parentheses |
| 1 | [melyṓre] | | not found |
| 2 | [meyl̮yọ́re] / [mel̮ọ́re] | | not found |
| 3 | [mẹyl̮yọ́re] / [mẹl̮ọ́re] | [mẹl̮ọ́rĕ] (step 5) | ✓ |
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
| 1 | [mĕlĭṓrĕ] | 1: [melyṓre] | substituted_chars:1 |
| 2 | [męlĭọ́rĕ] | 1: [melyṓre] | diacritic:2, substituted_chars:1 |
| 3 | [męlyọ́rĕ] | 1: [melyṓre] | diacritic:2 |
| 4 | [męl̮ọ́rĕ] | 2: [mel̮ọ́re] | diacritic:1 |
| 6 | [mẹl̮ọ́u̯rĕ] | 3: [mẹl̮ọ́re] | extra_chars:1 |
| 7 | [mẹl̮úọrĕ] | 3: [mẹl̮ọ́re] | stress, extra_chars:1 |
| 8 | [mẹl̮úọr] | 3: [mẹl̮ọ́re] | stress, extra_chars:1, missing_chars:1 |
| 9 | [mẹl̮ór] | 3: [mẹl̮ọ́re] | diacritic:1, missing_chars:1 |
| 10 | [mẹl̮œ́r] | 3: [mẹl̮ọ́re] | substituted_chars:1, missing_chars:1 |
| 11 | [mẹi̯œ́r] | 3: [mẹl̮ọ́re] | substituted_chars:2, missing_chars:1 |
| 12 | [mẹyœ́r] ← [mẹjœ́r] | 9: [męyœ̣́r] | diacritic:2 |
| 13 | [męyœ́r] ← [męjœ́r] | 9: [męyœ̣́r] | diacritic:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kắlĭdŭm] | ✓ |
| 1 | [kálĭdŭ(m)] | [kắlĭdŭ] (step 1) | ≈ parentheses |
| 2 | [kál(ĭ)dŭ] | [káldŭ] (step 2) | ≈ parentheses |
| 3 | [káłdŭ] | [káłdŭ] (step 3) | ✓ |
| 4 | [k̮áłdŭ] | [k̮áłdŭ] (step 4) | ✓ |
| 5 | [t̮áłdŭ] | [t̮áłdŭ] (step 5) | ✓ |
| 6 | [t͜šáłdŭ] | [t͜šáłdŭ] (step 6) | ✓ |
| 7 | [t͜šáłdọ] | [t͜šáłdọ] (step 7) | ✓ |
| 8 | [tšáłdọ] | | not found |
| 9 | [tšáłd] | [t͜šáłd] (step 8) | ≈ tie_bar |
| 10 | [tšáłt] | [tšáłt] (step 10) | ✓ |
| 11 | [tšáu̯t] | [tšáu̯t] (step 11) | ✓ |
| 12 | [šáu̯t] | | not found |
| 13 | [šáu̯(t)] | [šáu̯] (step 13) | ≈ parentheses |
| 14 | [šáọ] | | not found |
| 15 | [šấọ] | | not found |
| 16 | [šọ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 9 | [t͜šáłt] | 10: [tšáłt] | tie_bar |
| 12 | [tšáu̯] | 11: [tšáu̯t] | missing_chars:1 |
| 14 | [šo] | 16: [šọ́] | stress, diacritic:1 |
