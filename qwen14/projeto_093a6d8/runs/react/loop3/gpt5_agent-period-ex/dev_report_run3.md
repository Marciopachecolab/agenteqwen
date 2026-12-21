# gpt5_agent-period-ex — dev, run 3

Model `gpt-5`, prompt `react-period-ex`, last run 2026-12-19T14:50:00+00:00.

Change from `agent/qwen14b_agent-latin-rules-ex`: GPT-5 (Azure) instead of qwen3:14b; search_rules and get_rule removed, from the tools and the prompt (react-period-ex)

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 6/8 |
| final form correct | 3/8 |
| jury steps found, exact (recall) | 0.35 |
| model steps that are right, exact (precision) | 0.32 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.94 |
| weighted score: etymon / steps | 1.00 / 0.46 |

Errors (number of model steps with each tag): diacritic 32, stress 22, substituted_chars 21, extra_chars 15, missing_chars 14, parentheses 4, tie_bar 3, wrong_date 3

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 3/13 | 3/12 | 1.00 | ✗ | 1.00 | stress, tie_bar, diacritic |
| bonitate > bonté | ✓ | 4/15 | 4/12 | 1.00 | ✗ | 0.75 | diacritic, substituted_chars, wrong_date |
| pugnos > poinz | ✓ | 1/17 | 1/17 | – | ✗ | 1.00 | diacritic, stress, extra_chars |
| regem > rei | ✓ | 9/11 | 9/13 | 1.00 | ✓ | 0.89 | diacritic, extra_chars, stress |
| peccatos > pechiez | ✓ | 1/24 | 1/12 | – | ✗ | 1.00 | missing_chars, substituted_chars, stress |
| cinerem > cendre | ✗ | 8/10 | 8/15 | 1.00 | ✓ | 0.88 | substituted_chars, diacritic, missing_chars |
| meliorem > meillor | ✗ | 1/12 | 1/16 | – | ✗ | 1.00 | diacritic, extra_chars, substituted_chars |
| calidum > chaut | ✓ | 8/16 | 8/15 | 1.00 | ✓ | 1.00 | parentheses, tie_bar, missing_chars |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantā́rĕ] | ✓ |
| 1 | [kantáre] | [kantáre] (step 1) | ✓ |
| 2 | [k̮antáre] | | not found |
| 3 | [t̮antáre] | | not found |
| 4 | [t͜šantáre] | [t͜šantáre] (step 2) | ✓ |
| 5 | [t͜šantáęre] | [t͜šantáęre] (step 3) | ✓ |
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
| 4 | [tšantáęre] | 5: [t͜šantáęre] | tie_bar |
| 5 | [tšantę̄re] | 7: [tšantę̄́re] | stress |
| 6 | [tšantę̄r] | 8: [tšantę̄́r] | stress |
| 7 | [tšantẹ̄r] | 8: [tšantę̄́r] | stress, diacritic:1 |
| 8 | [tšãntẹ̄r] | 10: [tšãntẹ̄́r] | stress |
| 9 | [šãntẹ̄r] | 11: [šãntẹ́r] | stress |
| 10 | [šãntẹ̄] | 12: [šãntẹ́] | stress |
| 11 | [šãntẹ] | 12: [šãntẹ́] | stress |
| 12 | [šãtẹ] | 13: [šãtẹ́] | stress |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
| 1 | [bǫnĭtátę] | [bǫnĭtā́tę] (step 1) | ✓ |
| 2 | [bǫnẹtā́tę] | [bǫnẹtā́tę] (step 2) | ✓ |
| 3 | [bǫntā́tę] | | not found |
| 4 | [bọntā́tę] | [bọntā́tę] (step 4) | ✓ wrong_date |
| 5 | [bọntā́dę] | | not found |
| 6 | [bọntā́δę] | | not found |
| 7 | [bọntáęδę] | | not found |
| 8 | [bọntę̄́δę] | | not found |
| 9 | [bọntę̄́δ] | | not found |
| 10 | [bọntę̄́θ] | | not found |
| 11 | [bọntę̄́] | [bọntę̄́] (step 8) | ✓ |
| 12 | [bọntẹ̄́] | | not found |
| 13 | [bọ̃ntẹ̄́] | | not found |
| 14 | [bǫ̃ntẹ̄́] | | not found |
| 15 | [bǫ̃tẹ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 3 | [bọnẹtā́tę] | 2: [bǫnẹtā́tę] | diacritic:1 |
| 5 | [bọntáętę] | 4: [bọntā́tę] | extra_chars:1 |
| 6 | [bọntę̄́tę] | 4: [bọntā́tę] | substituted_chars:1 |
| 7 | [bọntę̄́t] | 9: [bọntę̄́δ] | substituted_chars:1 |
| 9 | [bọ̃ntę̄́] | 11: [bọntę̄́] | diacritic:1 |
| 10 | [bǫ̃ntę̄́] | 11: [bọntę̄́] | diacritic:1 |
| 11 | [bǫ̃tę̄́] | 15: [bǫ̃tẹ́] | diacritic:1 |
| 12 | [bǫ̃tẹ] | 15: [bǫ̃tẹ́] | stress |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púṅnōs] | ✓ |
| 1 | [pŭ́ṅnọs] | [púṅnọs] (step 1) | ✓ |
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
| 2 | [pún̮n̮ọs] | 2: [pŭ́yn̮n̮ọs] | missing_chars:1 |
| 3 | [púy n̮n̮ọs] | 2: [pŭ́yn̮n̮ọs] | extra_chars:1 |
| 4 | [póy n̮n̮ọs] | 2: [pŭ́yn̮n̮ọs] | substituted_chars:1, extra_chars:1 |
| 5 | [póy n̮ọs] | 2: [pŭ́yn̮n̮ọs] | substituted_chars:2 |
| 6 | [póy n̮s] | 5: [pọ́yn̮s] | diacritic:1, extra_chars:1 |
| 7 | [póy n̮ts] | 6: [pọ́yn̮ts] | diacritic:1, extra_chars:1 |
| 8 | [póy i̯nts] | 7: [pọ́i̯nts] | stress, substituted_chars:1, extra_chars:2 |
| 9 | [pói̯nts] | 7: [pọ́i̯nts] | diacritic:1 |
| 10 | [póĩnts] | 8: [pọ́ĩnts] | diacritic:1 |
| 11 | [põĩnts] | 8: [pọ́ĩnts] | stress, diacritic:1 |
| 12 | [pũ̯ẽ̃nts] | 7: [pọ́i̯nts] | stress, substituted_chars:2 |
| 13 | [pwẽ̃nts] | 13: [pwẹ̃́nts] | stress, diacritic:1 |
| 14 | [pwẽ̃ns] | 14: [pwẹ̃́ns] | stress, diacritic:1 |
| 15 | [pwẽ̃n] | 14: [pwẹ̃́ns] | stress, diacritic:1, missing_chars:1 |
| 16 | [pwẽ̃] | 17: [pwę̃́] | stress, diacritic:1 |
| 17 | [pwę̃] | 17: [pwę̃́] | stress |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rḗgĕm] | ✓ |
| 1 | [rḗge] | [rḗgĕ] (step 1) | ✓ |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | [rẹ́y] (step 5) | ✓ |
| 5 | [rẹ́i̯] | [rẹ́i̯] (step 6) | ✓ |
| 6 | [rǫ́i̯] | [rǫ́i̯] (step 7) | ✓ |
| 7 | [rúẹ̯] | [rúẹ̯] (step 8) | ✓ |
| 8 | [rwẹ́] | [rwẹ́] (step 10) | ✓ wrong_date |
| 9 | [rwę́] | [rwę́] (step 11) | ✓ |
| 10 | [Rwę́] | [Rwę́] (step 12) | ✓ |
| 11 | [Rwá] | [Rwá] (step 13) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 2 | [rẹ́gę] | 2: [rẹ́ge] | diacritic:1 |
| 3 | [rẹ́yyę] | 3: [rẹ́yye] | diacritic:1 |
| 4 | [rẹ́yę] | 4: [rẹ́y] | extra_chars:1 |
| 9 | [ruẹ́] | 7: [rúẹ̯] | stress, diacritic:1 |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pekkā́tōs] | ✓ |
| 1 | [pẹkkā́tos] | [pẹkkā́tōs] (step 2) | ✓ |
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
| 22 | [pe̥š(y)ẹ́(z)] / [pẹš(y)ẹ́(z)] | [pe̥šẹ́] (step 11) | ≈ parentheses |
| 23 | [pœšẹ́(z)] / [pẹšẹ́(z)] | | not found |
| 24 | [pẹšẹ́(z)] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [pękkā́tōs] | 1: [pẹkkā́tos] | diacritic:1 |
| 3 | [pẹt͜šā́tōs] | 1: [pẹkkā́tos] | substituted_chars:2 |
| 4 | [pẹt͜šíẹtōs] | 10: [pẹtt͜šíẹdos] | substituted_chars:1, missing_chars:1 |
| 5 | [pẹt͜šíẹs] | 12: [pẹtt͜šíẹδs] | missing_chars:2 |
| 6 | [pẹtšíẹs] | 16: [pẹtšíẹts] | missing_chars:1 |
| 7 | [pe̥tšíẹs] | 17: [pe̥tšíẹts] | missing_chars:1 |
| 8 | [pe̥tšüę́s] ← [pe̥tšyɛ́s] | 17: [pe̥tšíẹts] | stress, substituted_chars:2, missing_chars:1 |
| 9 | [pe̥šüę́s] ← [pe̥šyɛ́s] | 20: [pe̥šyẹ́s] | diacritic:1, substituted_chars:1 |
| 10 | [pe̥šüę́] ← [pe̥šyɛ́] | 20: [pe̥šyẹ́s] | stress, substituted_chars:2, missing_chars:1 |
| 12 | [pẹšẹ] | 23: [pẹšẹ́(z)] | stress, missing_chars:1 |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kĭ́nĕrĕm] | ✗ parentheses |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | [t͜sẹ́ndrę] (step 6) | ✓ |
| 3 | [tsẹ́ndrę] | | not found |
| 4 | [tsẹ́ndre̥] | [tsẹ́ndre̥] (step 8) | ✓ |
| 5 | [tsẹ̃́ndre̥] | [tsẹ̃́ndre̥] (step 9) | ✓ |
| 6 | [tsã́ndre̥] | [tsã́ndre̥] (step 10) | ✓ |
| 7 | [sã́ndre̥] | [sã́ndre̥] (step 11) | ✓ |
| 8 | [sã́ndrœ] | [sã́ndrœ] (step 12) | ✓ |
| 9 | [sã́drœ] | [sã́drœ] (step 13) | ✓ |
| 10 | [sã́dR] | [sã́dR] (step 15) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kĭ́nĕrĕ] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 2 | [kínrĕ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [kínrę] | 1: [kẹ́nęrę] | substituted_chars:1, missing_chars:1 |
| 4 | [kíndrę] | 1: [kẹ́nęrę] | substituted_chars:2 |
| 5 | [kẹ́ndrę] | 1: [kẹ́nęrę] | substituted_chars:1 |
| 7 | [t͜sẹ́ndre̥] | 2: [t͜sẹ́ndrę] | diacritic:1 |
| 14 | [sã́dRœ] | 9: [sã́drœ] | substituted_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlĭṓrĕm] | ✗ parentheses |
| 1 | [melyṓre] | [mĕlyṓrĕ] (step 2) | ✓ |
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
| 1 | [mĕlĭṓrĕ] | 1: [melyṓre] | substituted_chars:1 |
| 3 | [męlyọ́rĕ] | 1: [melyṓre] | diacritic:2 |
| 4 | [męl̮ọ́rĕ] | 2: [mel̮ọ́re] | diacritic:1 |
| 5 | [męyl̮ọ́rĕ] | 2: [meyl̮yọ́re] | diacritic:1, missing_chars:1 |
| 6 | [mẹyl̮ọ́rĕ] | 3: [mẹyl̮yọ́re] | missing_chars:1 |
| 7 | [mẹyl̮ọ́u̯rĕ] | 3: [mẹyl̮yọ́re] | stress, substituted_chars:2 |
| 8 | [mẹyl̮ọ́u̯r] | 5: [mẹl̮ọ́ur] | diacritic:1, extra_chars:1 |
| 9 | [mẹi̯l̮ọ́u̯r] | 5: [mẹl̮ọ́ur] | diacritic:1, extra_chars:1 |
| 10 | [mẹi̯l̮ẹ́u̯r] | 6: [mẹl̮ẹ́ur] | diacritic:1, extra_chars:1 |
| 11 | [mẹi̯l̮œ̣́u̯r] | 5: [mẹl̮ọ́ur] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 12 | [mẹi̯l̮œ̣́r] | 8: [męl̮œ̣́r] | substituted_chars:1, extra_chars:1 |
| 13 | [męi̯l̮œ̣́r] | 8: [męl̮œ̣́r] | extra_chars:1 |
| 14 | [męi̯yœ̣́r] | 9: [męyœ̣́r] | extra_chars:1 |
| 15 | [męi̯yœ́r] | 9: [męyœ̣́r] | diacritic:1, extra_chars:1 |
| 16 | [męyœ́r] | 9: [męyœ̣́r] | diacritic:1 |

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
| 16 | [šọ́] | [šọ́] (step 15) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 9 | [t͜šáłt] | 10: [tšáłt] | tie_bar |
| 12 | [tšáu̯] | 11: [tšáu̯t] | missing_chars:1 |
| 14 | [šǫ́] | 16: [šọ́] | diacritic:1 |
