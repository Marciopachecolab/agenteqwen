# gpt5_agent-period — dev

Model `gpt-5`, prompt `react-period`, last run 2026-12-19T16:33:09+00:00.

Change from `agent/qwen14b_agent-latin-rules`: GPT-5 (Azure) instead of qwen3:14b; search_rules and get_rule removed, from the tools and the prompt (react-period)

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 6/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.18 |
| model steps that are right, exact (precision) | 0.19 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.89 |
| weighted score: etymon / steps | 0.88 / 0.25 |

Errors (number of model steps with each tag): diacritic 44, substituted_chars 26, extra_chars 20, stress 18, missing_chars 16, wrong_date 4, quantity 4, parentheses 3, unrelated 2, tie_bar 2

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 5/13 | 5/12 | 1.00 | ✗ | 0.80 | diacritic, missing_chars, wrong_date |
| bonitate > bonté | ✓ | 1/15 | 1/13 | – | ✗ | 1.00 | diacritic, substituted_chars, extra_chars |
| pugnos > poinz | ✓ | 0/17 | 0/16 | – | ✗ | – | diacritic, substituted_chars, missing_chars |
| regem > rei | ✓ | 7/11 | 7/12 | 1.00 | ✗ | 0.71 | diacritic, wrong_date, extra_chars |
| peccatos > pechiez | ✓ | 0/24 | 0/1 | – | ✗ | – | diacritic |
| cinerem > cendre | ✗ | 1/10 | 1/14 | – | ✗ | 1.00 | substituted_chars, extra_chars, stress |
| meliorem > meillor | ✗ | 2/12 | 2/12 | 1.00 | ✗ | 1.00 | diacritic, extra_chars, substituted_chars |
| calidum > chaut | ✓ | 2/16 | 2/10 | 1.00 | ✗ | 0.83 | parentheses, substituted_chars, missing_chars |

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
| 8 | [tšantę̄́r] | [tšantę̄́r] (step 7) | ✓ |
| 9 | [tšãntę̄́r] | [tšãntę̄́r] (step 8) | ✓ |
| 10 | [tšãntẹ̄́r] | [tšãntẹ̄́r] (step 9) | ✓ |
| 11 | [šãntẹ́r] | [šãntẹ̄́r] (step 10) | ✓ |
| 12 | [šãntẹ́] | [šãntẹ̄́] (step 11) | ✓ wrong_date |
| 13 | [šãtẹ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kantárę] | 1: [kantáre] | diacritic:1 |
| 2 | [kantá̄rę] | 1: [kantáre] | diacritic:1 |
| 3 | [t͜šantá̄rę] | 4: [t͜šantáre] | diacritic:1 |
| 4 | [t͜šantáęrę] | 5: [t͜šantáęre] | diacritic:1 |
| 5 | [t͜šantę̄́rę] | 6: [t͜šantę̄́re] | diacritic:1 |
| 6 | [t͜šantę̄́r] | 6: [t͜šantę̄́re] | missing_chars:1 |
| 12 | [šãté] | 13: [šãtẹ́] | diacritic:1 |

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
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ̄́] (step 12) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bǫnĭtā́tĕ] | 1: [bǫnĭtátę] | diacritic:1 |
| 2 | [bǫnẹtā́tĕ] | 2: [bǫnẹtā́tę] | diacritic:1 |
| 3 | [bǫnẹdā́tĕ] | 2: [bǫnẹtā́tę] | diacritic:1, substituted_chars:1 |
| 4 | [bǫndā́tĕ] | 3: [bǫntā́tę] | diacritic:1, substituted_chars:1 |
| 5 | [bǫndáętĕ] | 3: [bǫntā́tę] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 6 | [bǫndę̄́tĕ] | 3: [bǫntā́tę] | diacritic:1, substituted_chars:2 |
| 7 | [bǫnę̄́tĕ] | 3: [bǫntā́tę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 8 | [bọnę̄́tĕ] | 11: [bọntę̄́] | stress, quantity, diacritic:1, extra_chars:1 |
| 9 | [bọnẹ̄́tĕ] | 11: [bọntę̄́] | stress, quantity, diacritic:1, extra_chars:1 |
| 10 | [bọ̃nẹ̄́tĕ] | 13: [bọ̃ntẹ̄́] | stress, quantity, diacritic:1, extra_chars:1 |
| 11 | [bǫ̃nẹ̄́tĕ] | 14: [bǫ̃ntẹ̄́] | stress, quantity, diacritic:1, extra_chars:1 |
| 13 | [bǫ̃te] | 15: [bǫ̃tẹ́] | stress, diacritic:1 |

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
| 1 | [pú n̮n̮ōs] | 2: [pŭ́yn̮n̮ọs] | diacritic:1, substituted_chars:1 |
| 2 | [pǫ́ n̮n̮ōs] | 2: [pŭ́yn̮n̮ọs] | diacritic:1, substituted_chars:2 |
| 3 | [pǫ́ n̮n̮s] | 2: [pŭ́yn̮n̮ọs] | substituted_chars:2, missing_chars:1 |
| 4 | [pǫ́ n̮s] | 5: [pọ́yn̮s] | diacritic:1, substituted_chars:1 |
| 5 | [pǫ́ n̮ts] | 6: [pọ́yn̮ts] | diacritic:1, substituted_chars:1 |
| 6 | [pǫ́i̯ n̮ts] | 6: [pọ́yn̮ts] | stress, substituted_chars:2, extra_chars:1 |
| 7 | [pǫ́i̯ nts] | 7: [pọ́i̯nts] | diacritic:1, extra_chars:1 |
| 8 | [pǫ́i̯ñts] | 7: [pọ́i̯nts] | diacritic:2 |
| 9 | [púẹ̯nts] | 1: [pŭ́ṅnọs] | substituted_chars:2 |
| 10 | [wẹ́nts] | 13: [pwẹ̃́nts] | diacritic:1, missing_chars:1 |
| 11 | [wę́nts] | 13: [pwẹ̃́nts] | diacritic:1, missing_chars:1 |
| 12 | [wẽnts] | 13: [pwẹ̃́nts] | stress, diacritic:1, missing_chars:1 |
| 13 | [wẽns] | 14: [pwẹ̃́ns] | stress, diacritic:1, missing_chars:1 |
| 14 | [wẽn] | 14: [pwẹ̃́ns] | unrelated |
| 15 | [wẽ] | 17: [pwę̃́] | unrelated |
| 16 | [pwę̃] | 17: [pwę̃́] | stress |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rḗgĕm] | ✓ |
| 1 | [rḗge] | [rḗgĕ] (step 1) | ✓ wrong_date |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | [rẹ́y] (step 5) | ✓ |
| 5 | [rẹ́i̯] | [rẹ́i̯] (step 6) | ✓ |
| 6 | [rǫ́i̯] | [rǫ́i̯] (step 7) | ✓ |
| 7 | [rúẹ̯] | [rúẹ̯] (step 8) | ✓ |
| 8 | [rwẹ́] | [rwẹ́] (step 10) | ✓ wrong_date |
| 9 | [rwę́] | [rwę́] (step 11) | ✓ |
| 10 | [Rwę́] | | not found |
| 11 | [Rwá] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 2 | [rẹ́gę] | 2: [rẹ́ge] | diacritic:1 |
| 3 | [rẹ́yyę] | 3: [rẹ́yye] | diacritic:1 |
| 4 | [rẹ́yę] | 4: [rẹ́y] | extra_chars:1 |
| 9 | [ruẹ́] | 7: [rúẹ̯] | stress, diacritic:1 |
| 12 | [rwá] | 8: [rwẹ́] | substituted_chars:1 |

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

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kĭ́nĕrĕm] (acc. sg. de cinis) | ✗ missing_brackets, extra_chars:20 |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | [t͜sẹ́ndrę] (step 6) | ✓ |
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
| 1 | [kĭ́nĕrĕ] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 2 | [kĭ́nrĕ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [kĭ́ndrĕ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:2 |
| 4 | [t͜sĭ́ndrĕ] | 2: [t͜sẹ́ndrę] | diacritic:1, substituted_chars:1 |
| 5 | [t͜sĭ́ndrę] | 2: [t͜sẹ́ndrę] | substituted_chars:1 |
| 7 | [t͜sẹ́ndr e̥] | 2: [t͜sẹ́ndrę] | diacritic:1, extra_chars:1 |
| 8 | [tsẹ́ndr e̥] | 4: [tsẹ́ndre̥] | extra_chars:1 |
| 9 | [tsẹndr e̥] | 4: [tsẹ́ndre̥] | stress, extra_chars:1 |
| 10 | [sẹndr e̥] | 4: [tsẹ́ndre̥] | stress, extra_chars:1, missing_chars:1 |
| 11 | [sẽndr e̥] | 7: [sã́ndre̥] | stress, substituted_chars:1, extra_chars:1 |
| 12 | [sẽdr e̥] | 7: [sã́ndre̥] | stress, substituted_chars:1, extra_chars:1, missing_chars:1 |
| 13 | [sãdr e̥] | 7: [sã́ndre̥] | stress, extra_chars:1, missing_chars:1 |
| 14 | [sãdr] | 9: [sã́drœ] | stress, missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlĭṓrĕm] | ✗ parentheses |
| 1 | [melyṓre] | [mĕlyṓre] (step 2) | ✓ |
| 2 | [meyl̮yọ́re] / [mel̮ọ́re] | | not found |
| 3 | [mẹyl̮yọ́re] / [mẹl̮ọ́re] | [mẹl̮ọ́re] (step 5) | ✓ |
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
| 1 | [mĕlĭṓre] | 1: [melyṓre] | substituted_chars:1 |
| 3 | [mĕl̮ṓre] | 2: [mel̮ọ́re] | diacritic:1 |
| 4 | [męl̮ọ́re] | 2: [mel̮ọ́re] | diacritic:1 |
| 6 | [mẹl̮ọ́r] | 3: [mẹl̮ọ́re] | missing_chars:1 |
| 7 | [mẹi̯l̮ọ́r] | 3: [mẹl̮ọ́re] | extra_chars:1, missing_chars:1 |
| 8 | [męi̯l̮ọ́r] | 8: [męl̮œ̣́r] | substituted_chars:1, extra_chars:1 |
| 9 | [męi̯l̮ọ́u̯r] | 5: [mẹl̮ọ́ur] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 10 | [męi̯l̮ẹ́u̯r] | 6: [mẹl̮ẹ́ur] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 11 | [męi̯l̮œr] | 8: [męl̮œ̣́r] | stress, diacritic:1, extra_chars:1 |
| 12 | [męyœr] | 9: [męyœ̣́r] | stress, diacritic:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kắlĭdŭm] | ✓ |
| 1 | [kálĭdŭ(m)] | [kắlĭdŭ] (step 1) | ≈ parentheses |
| 2 | [kál(ĭ)dŭ] | [kắldŭ] (step 2) | ≈ parentheses |
| 3 | [káłdŭ] | [kắłdŭ] (step 3) | ✓ |
| 4 | [k̮áłdŭ] | | not found |
| 5 | [t̮áłdŭ] | | not found |
| 6 | [t͜šáłdŭ] | [t͜šắłdŭ] (step 4) | ✓ |
| 7 | [t͜šáłdọ] | | not found |
| 8 | [tšáłdọ] | | not found |
| 9 | [tšáłd] | | not found |
| 10 | [tšáłt] | | not found |
| 11 | [tšáu̯t] | [t͜šáu̯t] (step 7) | ≈ tie_bar, wrong_date |
| 12 | [šáu̯t] | | not found |
| 13 | [šáu̯(t)] | [šáu̯] (step 9) | ≈ parentheses |
| 14 | [šáọ] | | not found |
| 15 | [šấọ] | | not found |
| 16 | [šọ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 5 | [t͜šáu̯dŭ] | 6: [t͜šáłdŭ] | substituted_chars:1 |
| 6 | [t͜šáu̯d] | 6: [t͜šáłdŭ] | substituted_chars:1, missing_chars:1 |
| 8 | [t͜šáu̯] | 11: [tšáu̯t] | tie_bar, missing_chars:1 |
| 10 | [šó] | 16: [šọ́] | diacritic:1 |
