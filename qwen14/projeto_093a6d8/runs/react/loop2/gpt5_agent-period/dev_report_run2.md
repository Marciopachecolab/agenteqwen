# gpt5_agent-period — dev, run 2

Model `gpt-5`, prompt `react-period`, last run 2026-12-19T16:33:10+00:00.

Change from `agent/qwen14b_agent-latin-rules`: GPT-5 (Azure) instead of qwen3:14b; search_rules and get_rule removed, from the tools and the prompt (react-period)

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 5/8 |
| final form correct | 3/8 |
| jury steps found, exact (recall) | 0.34 |
| model steps that are right, exact (precision) | 0.30 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.94 |
| weighted score: etymon / steps | 0.74 / 0.39 |

Errors (number of model steps with each tag): diacritic 33, substituted_chars 28, missing_chars 21, stress 12, extra_chars 10, unrelated 5, wrong_date 3, tie_bar 3, parentheses 3, quantity 1, missing_brackets 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/11 | – | ✗ | – | diacritic, missing_chars, extra_chars |
| bonitate > bonté | ✓ | 14/15 | 14/17 | 1.00 | ✓ | 0.93 | extra_chars, wrong_date |
| pugnos > poinz | ✗ | 1/17 | 1/14 | – | ✗ | 1.00 | missing_chars, substituted_chars, stress |
| regem > rei | ✓ | 6/11 | 6/12 | 1.00 | ✓ | 0.83 | substituted_chars, extra_chars, diacritic |
| peccatos > pechiez | ✓ | 0/24 | 0/15 | – | ✗ | – | substituted_chars, diacritic, missing_chars |
| cinerem > cendre | ✗ | 6/10 | 6/15 | 1.00 | ✗ | 1.00 | substituted_chars, diacritic, missing_chars |
| meliorem > meillor | ✗ | 0/12 | 0/10 | – | ✗ | – | stress, diacritic, unrelated |
| calidum > chaut | ✓ | 9/16 | 9/14 | 1.00 | ✓ | 0.92 | parentheses, tie_bar, wrong_date |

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
| 1 | [kantárę] | 1: [kantáre] | diacritic:1 |
| 2 | [t͜šantárę] | 4: [t͜šantáre] | diacritic:1 |
| 3 | [t͜šantáęrę] | 5: [t͜šantáęre] | diacritic:1 |
| 4 | [t͜šantę́rę] | 6: [t͜šantę̄́re] | diacritic:1 |
| 5 | [t͜šantę́re̥] | 6: [t͜šantę̄́re] | diacritic:1 |
| 6 | [tšantę́re̥] | 7: [tšantę̄́re] | diacritic:1 |
| 7 | [tšantére̥] | 7: [tšantę̄́re] | diacritic:2 |
| 8 | [tšãtére̥] | 9: [tšãntę̄́r] | diacritic:1, extra_chars:1, missing_chars:1 |
| 9 | [šãtére̥] | 11: [šãntẹ́r] | diacritic:1, extra_chars:1, missing_chars:1 |
| 10 | [šãte̥] | 13: [šãtẹ́] | stress, diacritic:1 |
| 11 | [šãté] | 13: [šãtẹ́] | diacritic:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
| 1 | [bǫnĭtátę] | [bǫnĭtátę] (step 1) | ✓ |
| 2 | [bǫnẹtā́tę] | [bǫnẹtā́tę] (step 3) | ✓ |
| 3 | [bǫntā́tę] | [bǫntā́tę] (step 4) | ✓ |
| 4 | [bọntā́tę] | [bọntā́tę] (step 5) | ✓ |
| 5 | [bọntā́dę] | [bọntā́dę] (step 6) | ✓ |
| 6 | [bọntā́δę] | | not found |
| 7 | [bọntáęδę] | [bọntáęδę] (step 8) | ✓ |
| 8 | [bọntę̄́δę] | [bọntę̄́δę] (step 9) | ✓ |
| 9 | [bọntę̄́δ] | [bọntę̄́δ] (step 10) | ✓ |
| 10 | [bọntę̄́θ] | [bọntę̄́θ] (step 11) | ✓ |
| 11 | [bọntę̄́] | [bọntę̄́] (step 12) | ✓ |
| 12 | [bọntẹ̄́] | [bọntẹ̄́] (step 13) | ✓ |
| 13 | [bọ̃ntẹ̄́] | [bọ̃ntẹ̄́] (step 14) | ✓ |
| 14 | [bǫ̃ntẹ̄́] | [bǫ̃ntẹ́] (step 16) | ✓ wrong_date |
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ́] (step 17) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 2 | [bǫnĭtā́tę] | 1: [bǫnĭtátę] |  |
| 7 | [bọntáędę] | 5: [bọntā́dę] | extra_chars:1 |
| 15 | [bǫ̃ntẹ̄́] | 14: [bǫ̃ntẹ̄́] |  |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púṅnus] | ✗ substituted_chars:1 |
| 1 | [pŭ́ṅnọs] | | not found |
| 2 | [pŭ́yn̮n̮ọs] | | not found |
| 3 | [pọ́yn̮n̮ọs] | | not found |
| 4 | [pọ́yn̮ọs] | | not found |
| 5 | [pọ́yn̮s] | | not found |
| 6 | [pọ́yn̮ts] | | not found |
| 7 | [pọ́i̯nts] | [pọ́i̯nts] (step 6) | ✓ |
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
| 1 | [pún̮n̮us] | 2: [pŭ́yn̮n̮ọs] | substituted_chars:1, missing_chars:1 |
| 2 | [pọ́n̮n̮us] | 3: [pọ́yn̮n̮ọs] | substituted_chars:1, missing_chars:1 |
| 3 | [pọ́n̮n̮s] | 5: [pọ́yn̮s] | substituted_chars:1 |
| 4 | [pọ́n̮s] | 5: [pọ́yn̮s] | missing_chars:1 |
| 5 | [pọ́n̮ts] | 6: [pọ́yn̮ts] | missing_chars:1 |
| 7 | [úẹ̯nts] | 1: [pŭ́ṅnọs] | substituted_chars:2, missing_chars:1 |
| 8 | [uẹ́nts] | 1: [pŭ́ṅnọs] | stress, substituted_chars:2, missing_chars:1 |
| 9 | [wẹ́nts] | 13: [pwẹ̃́nts] | diacritic:1, missing_chars:1 |
| 10 | [wẹ̃́nts] | 13: [pwẹ̃́nts] | missing_chars:1 |
| 11 | [wę̃́nts] | 13: [pwẹ̃́nts] | diacritic:1, missing_chars:1 |
| 12 | [wę̃́s] | 15: [pwę̃́ns] | missing_chars:2 |
| 13 | [wę̃́] | 17: [pwę̃́] | missing_chars:1 |
| 14 | [pwę̃] | 17: [pwę̃́] | stress |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rḗgĕm] | ✓ |
| 1 | [rḗge] | | not found |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | [rẹ́y] (step 5) | ✓ |
| 5 | [rẹ́i̯] | [rẹ́i̯] (step 6) | ✓ |
| 6 | [rǫ́i̯] | [rǫ́i̯] (step 7) | ✓ |
| 7 | [rúẹ̯] | [rúẹ̯] (step 8) | ✓ |
| 8 | [rwẹ́] | [rwẹ́] (step 10) | ✓ |
| 9 | [rwę́] | | not found |
| 10 | [Rwę́] | | not found |
| 11 | [Rwá] | [Rwá] (step 12) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [rẹ́gęm] | 2: [rẹ́ge] | substituted_chars:1, extra_chars:1 |
| 2 | [rẹ́yyęm] | 3: [rẹ́yye] | substituted_chars:1, extra_chars:1 |
| 3 | [rẹ́yyę] | 3: [rẹ́yye] | diacritic:1 |
| 4 | [rẹ́yę] | 4: [rẹ́y] | extra_chars:1 |
| 9 | [ruẹ́] | 7: [rúẹ̯] | stress, diacritic:1 |
| 11 | [rwá] | 8: [rwẹ́] | substituted_chars:1 |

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
| 3 | [pẹkkádọs] | 2: [pẹkkā́dos] | diacritic:1 |
| 4 | [pẹkt͜šádọs] | 5: [pẹtt͜šā́dos] | diacritic:1, substituted_chars:1 |
| 5 | [pẹkt͜šíẹdọs] | 10: [pẹtt͜šíẹdos] | diacritic:1, substituted_chars:1 |
| 6 | [pẹkt͜šíẹδọs] | 11: [pẹtt͜šiẹ́δos] | stress, diacritic:1, substituted_chars:1 |
| 7 | [pẹkt͜šíẹδs] | 12: [pẹtt͜šíẹδs] | substituted_chars:1 |
| 8 | [pẹkt͜šíẹθs] | 13: [pẹtt͜šíẹθs] | substituted_chars:1 |
| 9 | [pẹktšíẹθs] | 13: [pẹtt͜šíẹθs] | tie_bar, substituted_chars:1 |
| 10 | [pẹktšíęs] | 15: [pẹttšíẹts] | substituted_chars:2, missing_chars:1 |
| 11 | [pẹtšíęs] | 16: [pẹtšíẹts] | substituted_chars:1, missing_chars:1 |
| 12 | [petšíęs] | 16: [pẹtšíẹts] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 13 | [pešíęs] | 20: [pe̥šyẹ́s] | stress, diacritic:2, substituted_chars:1 |
| 14 | [pešés] | 20: [pe̥šyẹ́s] | diacritic:2, missing_chars:1 |
| 15 | [pešé] | 23: [pœšẹ́(z)] | unrelated |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kĭ́nĕrĕm] (accusatif singulier de cinis) | ✗ missing_brackets, extra_chars:31 |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | [t͜sẹ́ndrę] (step 8) | ✓ |
| 3 | [tsẹ́ndrę] | | not found |
| 4 | [tsẹ́ndre̥] | [tsẹ́ndre̥] (step 10) | ✓ |
| 5 | [tsẹ̃́ndre̥] | [tsẹ̃́ndre̥] (step 11) | ✓ |
| 6 | [tsã́ndre̥] | [tsã́ndre̥] (step 12) | ✓ |
| 7 | [sã́ndre̥] | [sã́ndre̥] (step 13) | ✓ |
| 8 | [sã́ndrœ] | [sã́ndrœ] (step 14) | ✓ |
| 9 | [sã́drœ] | | not found |
| 10 | [sã́dR] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kĭ́nĕre] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 2 | [kĭ́nrĕ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [kĭ́nrę] | 1: [kẹ́nęrę] | substituted_chars:1, missing_chars:1 |
| 4 | [kĭ́ndrę] | 1: [kẹ́nęrę] | substituted_chars:2 |
| 5 | [kẹ́ndrę] | 1: [kẹ́nęrę] | substituted_chars:1 |
| 6 | [k̮ẹ́ndrę] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1 |
| 7 | [t̮ẹ́ndrę] | 1: [kẹ́nęrę] | substituted_chars:2 |
| 9 | [t͜sẹ́ndre̥] | 2: [t͜sẹ́ndrę] | diacritic:1 |
| 15 | [sãdr] | 9: [sã́drœ] | stress, missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlíŏrĕm] | ✗ stress, quantity |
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
| 1 | [mĕlíŏrĕ] | 1: [melyṓre] | stress, quantity, substituted_chars:1 |
| 2 | [mĕlyŏrĕ]→[mĕlüŏrẹ̆́] ← [mĕljŏrĕ] → [mĕlyŏrĕ] | 1: [melyṓre] | unrelated |
| 3 | [mę́lyǫrĕ] → [mę́l̮ǫrĕ] | 1: [melyṓre] | unrelated |
| 4 | [míęl̮ǫrĕ] | 2: [mel̮ọ́re] | stress, diacritic:2, extra_chars:1 |
| 5 | [míẹl̮ǫrĕ] | 3: [mẹl̮ọ́re] | stress, diacritic:1, extra_chars:1 |
| 6 | [míẹl̮ǫr] | 3: [mẹl̮ọ́re] | stress, diacritic:1, extra_chars:1, missing_chars:1 |
| 7 | [míẹl̮ǫr] (graphie: meillor) | 3: [mẹl̮ọ́re] | missing_brackets, unrelated |
| 8 | [míẹyǫr] | 9: [męyœ̣́r] | stress, diacritic:1, substituted_chars:1, extra_chars:1 |
| 9 | [méüǫr]~[mę́üǫr] ← [méyɔr] ~ [mɛ́yɔr] | 2: [mel̮ọ́re] | unrelated |
| 10 | [męüœ́r] ← [mɛyœr] | 8: [męl̮œ̣́r] | diacritic:1, substituted_chars:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kắlĭdŭm] | ✓ |
| 1 | [kálĭdŭ(m)] | [kắlĭdŭ] (step 1) | ≈ parentheses |
| 2 | [kál(ĭ)dŭ] | [kắldŭ] (step 2) | ≈ parentheses |
| 3 | [káłdŭ] | [kắłdŭ] (step 3) | ✓ |
| 4 | [k̮áłdŭ] | [k̮áłdŭ] (step 4) | ✓ |
| 5 | [t̮áłdŭ] | [t̮áłdŭ] (step 5) | ✓ |
| 6 | [t͜šáłdŭ] | [t͜šáłdŭ] (step 6) | ✓ |
| 7 | [t͜šáłdọ] | [t͜šáłdọ] (step 7) | ✓ |
| 8 | [tšáłdọ] | | not found |
| 9 | [tšáłd] | [t͜šáłd] (step 8) | ≈ tie_bar |
| 10 | [tšáłt] | [tšáłt] (step 10) | ✓ |
| 11 | [tšáu̯t] | [tšáu̯t] (step 11) | ✓ |
| 12 | [šáu̯t] | [šáu̯t] (step 12) | ✓ |
| 13 | [šáu̯(t)] | [šáu̯] (step 13) | ≈ parentheses |
| 14 | [šáọ] | | not found |
| 15 | [šấọ] | | not found |
| 16 | [šọ́] | [šọ́] (step 14) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 9 | [t͜šáłt] | 10: [tšáłt] | tie_bar |
