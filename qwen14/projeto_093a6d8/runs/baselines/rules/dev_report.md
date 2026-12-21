# rules — dev

Model `none (rules.csv)`, prompt `v1`, last run 2026-12-18T19:50:57+00:00.

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 6/8 |
| final form correct | 4/8 |
| jury steps found, exact (recall) | 0.47 |
| model steps that are right, exact (precision) | 0.44 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.96 |
| weighted score: etymon / steps | 1.00 / 0.55 |

Errors (number of model steps with each tag): diacritic 40, missing_chars 19, substituted_chars 17, stress 3, parentheses 3, wrong_date 2, unrelated 2, extra_chars 2, tie_bar 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 6/13 | 6/13 | 1.00 | ✓ | 0.83 | diacritic, missing_chars, wrong_date |
| bonitate > bonté | ✓ | 15/15 | 15/15 | 1.00 | ✓ | 1.00 | – |
| pugnos > poinz | ✓ | 3/17 | 3/10 | 1.00 | ✗ | 1.00 | missing_chars, diacritic, unrelated |
| regem > rei | ✓ | 9/11 | 9/13 | 1.00 | ✓ | 1.00 | diacritic, missing_chars, stress |
| peccatos > pechiez | ✓ | 1/24 | 1/20 | – | ✗ | 1.00 | diacritic, substituted_chars, missing_chars |
| cinerem > cendre | ✗ | 8/10 | 8/17 | 1.00 | ✓ | 0.88 | substituted_chars, diacritic, missing_chars |
| meliorem > meillor | ✗ | 1/12 | 1/16 | – | ✗ | 1.00 | diacritic, substituted_chars, missing_chars |
| calidum > chaut | ✓ | 6/16 | 6/13 | 1.00 | ✗ | 1.00 | parentheses, substituted_chars, missing_chars |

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
| 8 | [tšantę̄́r] | [tšantę́r] (step 8) | ✓ |
| 9 | [tšãntę̄́r] | [tšãntę́r] (step 9) | ✓ |
| 10 | [tšãntẹ̄́r] | [tšãntẹ́r] (step 10) | ✓ |
| 11 | [šãntẹ́r] | [šãntẹ́r] (step 11) | ✓ |
| 12 | [šãntẹ́] | [šãntẹ́] (step 12) | ✓ wrong_date |
| 13 | [šãtẹ́] | [šãtẹ́] (step 13) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kantárę] | 1: [kantáre] | diacritic:1 |
| 2 | [k̮antárę] | 2: [k̮antáre] | diacritic:1 |
| 3 | [t̮antárę] | 3: [t̮antáre] | diacritic:1 |
| 4 | [t͜šantárę] | 4: [t͜šantáre] | diacritic:1 |
| 5 | [t͜šantáęrę] | 5: [t͜šantáęre] | diacritic:1 |
| 6 | [t͜šantę́rę] | 6: [t͜šantę̄́re] | diacritic:1 |
| 7 | [t͜šantę́r] | 6: [t͜šantę̄́re] | missing_chars:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
| 1 | [bǫnĭtátę] | [bǫnitátę] (step 1) | ✓ |
| 2 | [bǫnẹtā́tę] | [bǫnẹtátę] (step 2) | ✓ |
| 3 | [bǫntā́tę] | [bǫntátę] (step 3) | ✓ |
| 4 | [bọntā́tę] | [bọntátę] (step 4) | ✓ |
| 5 | [bọntā́dę] | [bọntádę] (step 5) | ✓ |
| 6 | [bọntā́δę] | [bọntáδę] (step 6) | ✓ |
| 7 | [bọntáęδę] | [bọntáęδę] (step 7) | ✓ |
| 8 | [bọntę̄́δę] | [bọntę́δę] (step 8) | ✓ |
| 9 | [bọntę̄́δ] | [bọntę́δ] (step 9) | ✓ |
| 10 | [bọntę̄́θ] | [bọntę́θ] (step 10) | ✓ |
| 11 | [bọntę̄́] | [bọntę́] (step 11) | ✓ |
| 12 | [bọntẹ̄́] | [bọntẹ́] (step 12) | ✓ |
| 13 | [bọ̃ntẹ̄́] | [bọ̃ntẹ́] (step 13) | ✓ |
| 14 | [bǫ̃ntẹ̄́] | [bǫ̃ntẹ́] (step 14) | ✓ |
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ́] (step 15) | ✓ |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púṅnōs] | ✓ |
| 1 | [pŭ́ṅnọs] | [púṅnọs] (step 1) | ✓ |
| 2 | [pŭ́yn̮n̮ọs] | [púyn̮n̮ọs] (step 2) | ✓ |
| 3 | [pọ́yn̮n̮ọs] | [pọ́yn̮n̮ọs] (step 3) | ✓ |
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
| 4 | [pọ́yn̮n̮s] | 3: [pọ́yn̮n̮ọs] | missing_chars:1 |
| 5 | [pọ́i̯ns] | 7: [pọ́i̯nts] | missing_chars:1 |
| 6 | [pọ́ĩns] | 8: [pọ́ĩnts] | missing_chars:1 |
| 7 | [pọ̃́ĩns] | 9: [pọ̃́ĩnts] | missing_chars:1 |
| 8 | [pǫ̃́ĩns] | 8: [pọ́ĩnts] | diacritic:1, missing_chars:1 |
| 9 | [pǫ̃́ĩn] | 8: [pọ́ĩnts] | diacritic:1, missing_chars:2 |
| 10 | [pǫ̃́ĩ] | 17: [pwę̃́] | unrelated |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rḗgĕm] | ✓ |
| 1 | [rḗge] | [rége] (step 1) | ✓ |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | [rẹ́y] (step 5) | ✓ |
| 5 | [rẹ́i̯] | [rẹ́i̯] (step 6) | ✓ |
| 6 | [rǫ́i̯] | [rǫ́i̯] (step 7) | ✓ |
| 7 | [rúẹ̯] | [rúẹ̯] (step 8) | ✓ |
| 8 | [rwẹ́] | [rwẹ́] (step 10) | ✓ |
| 9 | [rwę́] | [rwę́] (step 11) | ✓ |
| 10 | [Rwę́] | [Rwę́] (step 12) | ✓ |
| 11 | [Rwá] | [Rwá] (step 13) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 2 | [rẹ́gę] | 2: [rẹ́ge] | diacritic:1 |
| 3 | [rẹ́yyę] | 3: [rẹ́yye] | diacritic:1 |
| 4 | [rẹ́yy] | 3: [rẹ́yye] | missing_chars:1 |
| 9 | [ruẹ́] | 7: [rúẹ̯] | stress, diacritic:1 |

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
| 12 | [pẹtt͜šíẹδs] | [pẹtt͜šíẹδs] (step 10) | ✓ |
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
| 4 | [pẹkk̮ádọs] | 3: [pẹkk̮ā́dos] | diacritic:1 |
| 5 | [pẹtt̮ádọs] | 4: [pẹtt̮ā́dos] | diacritic:1 |
| 6 | [pẹtt͜šádọs] | 5: [pẹtt͜šā́dos] | diacritic:1 |
| 7 | [pẹtt͜šẹ́dọs] | 5: [pẹtt͜šā́dos] | diacritic:1, substituted_chars:1 |
| 8 | [pẹtt͜šíẹdọs] | 10: [pẹtt͜šíẹdos] | diacritic:1 |
| 9 | [pẹtt͜šíẹδọs] | 11: [pẹtt͜šiẹ́δos] | stress, diacritic:1 |
| 11 | [pẹttšíẹδs] | 12: [pẹtt͜šíẹδs] | tie_bar |
| 12 | [pẹtšíẹδs] | 12: [pẹtt͜šíẹδs] | missing_chars:1 |
| 13 | [pẹtšíẹθs] | 13: [pẹtt͜šíẹθs] | missing_chars:1 |
| 14 | [pętšíẹθs] | 13: [pẹtt͜šíẹθs] | diacritic:1, missing_chars:1 |
| 15 | [pętšiẹ́θs] | 13: [pẹtt͜šíẹθs] | stress, diacritic:1, missing_chars:1 |
| 16 | [pętšyẹ́θs] | 19: [pe̥tšyẹ́ts] | diacritic:1, substituted_chars:1 |
| 17 | [pęšyẹ́θs] | 20: [pe̥šyẹ́s] | diacritic:1, extra_chars:1 |
| 18 | [pęšyẹ́θ] | 20: [pe̥šyẹ́s] | diacritic:1, substituted_chars:1 |
| 19 | [pęšẹ́θ] | 23: [pœšẹ́(z)] | substituted_chars:2 |
| 20 | [pęšę́θ] | 23: [pœšẹ́(z)] | unrelated |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kĭ́nĕrĕm] | ✗ parentheses |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | [t͜sẹ́ndrę] (step 8) | ✓ |
| 3 | [tsẹ́ndrę] | | not found |
| 4 | [tsẹ́ndre̥] | [tsẹ́ndre̥] (step 10) | ✓ |
| 5 | [tsẹ̃́ndre̥] | [tsẹ̃́ndre̥] (step 11) | ✓ |
| 6 | [tsã́ndre̥] | [tsã́ndre̥] (step 12) | ✓ |
| 7 | [sã́ndre̥] | [sã́ndre̥] (step 13) | ✓ |
| 8 | [sã́ndrœ] | [sã́ndrœ] (step 14) | ✓ |
| 9 | [sã́drœ] | [sã́drœ] (step 15) | ✓ |
| 10 | [sã́dR] | [sã́dR] (step 17) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kínere] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 2 | [kínre] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [kínrę] | 1: [kẹ́nęrę] | substituted_chars:1, missing_chars:1 |
| 4 | [kẹ́nrę] | 1: [kẹ́nęrę] | missing_chars:1 |
| 5 | [kẹ́ndrę] | 1: [kẹ́nęrę] | substituted_chars:1 |
| 6 | [k̮ẹ́ndrę] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1 |
| 7 | [t̮ẹ́ndrę] | 1: [kẹ́nęrę] | substituted_chars:2 |
| 9 | [t͜sẹ́ndre̥] | 2: [t͜sẹ́ndrę] | diacritic:1 |
| 16 | [sã́dr] | 9: [sã́drœ] | missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlĭṓrĕm] | ✗ parentheses |
| 1 | [melyṓre] | [melyóre] (step 2) | ✓ |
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
| 1 | [melióre] | 1: [melyṓre] | substituted_chars:1 |
| 3 | [męlyọ́rę] | 1: [melyṓre] | diacritic:3 |
| 4 | [męl̮ọ́rę] | 2: [mel̮ọ́re] | diacritic:2 |
| 5 | [mẹl̮ọ́rę] | 3: [mẹl̮ọ́re] | diacritic:1 |
| 6 | [mẹl̮ọ́u̯rę] | 3: [mẹl̮ọ́re] | diacritic:1, extra_chars:1 |
| 7 | [mẹl̮ọ́u̯r] | 5: [mẹl̮ọ́ur] | diacritic:1 |
| 8 | [me̥l̮ọ́u̯r] | 5: [mẹl̮ọ́ur] | diacritic:2 |
| 9 | [me̥l̮ẹ́u̯r] | 6: [mẹl̮ẹ́ur] | diacritic:2 |
| 10 | [me̥l̮œ̣́u̯r] | 7: [męl̮œ̣́ur] | diacritic:2 |
| 11 | [me̥l̮œ̣́r] | 8: [męl̮œ̣́r] | diacritic:1 |
| 12 | [me̥yœ̣́r] | 9: [męyœ̣́r] | diacritic:1 |
| 13 | [me̥yœ̣́] | 9: [męyœ̣́r] | diacritic:1, missing_chars:1 |
| 14 | [mœyœ̣́] | 9: [męyœ̣́r] | substituted_chars:1, missing_chars:1 |
| 15 | [mœyœ̣́r] | 9: [męyœ̣́r] | substituted_chars:1 |
| 16 | [mœyœ̣́R] | 9: [męyœ̣́r] | substituted_chars:2 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kắlĭdŭm] | ✓ |
| 1 | [kálĭdŭ(m)] | [kálidu] (step 1) | ≈ parentheses |
| 2 | [kál(ĭ)dŭ] | [káldu] (step 2) | ≈ parentheses |
| 3 | [káłdŭ] | [káłdu] (step 3) | ✓ |
| 4 | [k̮áłdŭ] | | not found |
| 5 | [t̮áłdŭ] | | not found |
| 6 | [t͜šáłdŭ] | | not found |
| 7 | [t͜šáłdọ] | [t͜šáłdọ] (step 7) | ✓ |
| 8 | [tšáłdọ] | | not found |
| 9 | [tšáłd] | [tšáłd] (step 9) | ✓ |
| 10 | [tšáłt] | [tšáłt] (step 10) | ✓ |
| 11 | [tšáu̯t] | [tšáu̯t] (step 11) | ✓ |
| 12 | [šáu̯t] | [šáu̯t] (step 12) | ✓ |
| 13 | [šáu̯(t)] | [šáu̯] (step 13) | ≈ parentheses |
| 14 | [šáọ] | | not found |
| 15 | [šấọ] | | not found |
| 16 | [šọ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 4 | [káłdọ] | 3: [káłdŭ] | substituted_chars:1 |
| 5 | [k̮áłdọ] | 4: [k̮áłdŭ] | substituted_chars:1 |
| 6 | [t̮áłdọ] | 5: [t̮áłdŭ] | substituted_chars:1 |
| 8 | [t͜šáłd] | 6: [t͜šáłdŭ] | missing_chars:1 |
