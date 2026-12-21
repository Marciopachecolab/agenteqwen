# gpt5-v4 — dev, run 2

Model `gpt-5`, prompt `v4`, last run 2026-12-18T21:09:49+00:00.

Change from `baselines/gpt5`: prompt v4 instead of v1 (says to derive the word down to modern French) and IPA symbols converted to Bourciez, like qwen8b_ipa-conversion and the agents

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 3/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.01 |
| model steps that are right, exact (precision) | 0.02 |
| order (words with 2+ steps found) | – |
| dates | 0.00 |
| weighted score: etymon / steps | 0.72 / 0.01 |

Errors (number of model steps with each tag): substituted_chars 34, diacritic 31, stress 23, missing_chars 21, unrelated 13, extra_chars 6, wrong_date 2, parentheses 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/7 | – | ✗ | – | substituted_chars, diacritic, missing_chars |
| bonitate > bonté | ✗ | 0/15 | 0/7 | – | ✗ | – | diacritic, extra_chars, stress |
| pugnos > poinz | ✗ | 0/17 | 0/9 | – | ✗ | – | stress, diacritic, substituted_chars |
| regem > rei | ✓ | 1/11 | 1/8 | – | ✗ | 0.00 | substituted_chars, unrelated, missing_chars |
| peccatos > pechiez | ✗ | 0/24 | 0/11 | – | ✗ | – | diacritic, substituted_chars, missing_chars |
| cinerem > cendre | ✗ | 0/10 | 0/11 | – | ✗ | – | substituted_chars, diacritic, stress |
| meliorem > meillor | ✗ | 0/12 | 0/8 | – | ✗ | – | missing_chars, substituted_chars, stress |
| calidum > chaut | ✓ | 0/16 | 0/9 | – | ✗ | 0.00 | substituted_chars, missing_chars, wrong_date |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantáre] | ✓ |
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
| 1 | [kantár] | 1: [kantáre] | missing_chars:1 |
| 2 | [t∫antár] | 8: [tšantę̄́r] | substituted_chars:2 |
| 3 | [t∫antér] | 8: [tšantę̄́r] | diacritic:1, substituted_chars:1 |
| 4 | [∫antér] | 1: [kantáre] | substituted_chars:2, missing_chars:1 |
| 5 | [∫ãnter] | 11: [šãntẹ́r] | stress, diacritic:1, substituted_chars:1 |
| 6 | [∫ãter] | 11: [šãntẹ́r] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 7 | [∫ãté] | 13: [šãtẹ́] | diacritic:1, substituted_chars:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [boni'tātem] | ✗ stress, extra_chars:2 |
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
| 15 | [bǫ̃tẹ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [boni'tāte] | 1: [bǫnĭtátę] | stress, diacritic:2, extra_chars:1 |
| 2 | [boni'tate] | 1: [bǫnĭtátę] | stress, diacritic:2, extra_chars:1 |
| 3 | [bon'tate] | 1: [bǫnĭtátę] | stress, diacritic:2, substituted_chars:1 |
| 4 | [bon'téte] | 1: [bǫnĭtátę] | diacritic:2, substituted_chars:2 |
| 5 | [bon'té] | 11: [bọntę̄́] | diacritic:2, extra_chars:1 |
| 6 | [bõn'té] | 11: [bọntę̄́] | diacritic:2, extra_chars:1 |
| 7 | [bõ'té] | 11: [bọntę̄́] | unrelated |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púgnōs] | ✗ substituted_chars:1 |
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
| 1 | [pognōs] | 1: [pŭ́ṅnọs] | stress, diacritic:1, substituted_chars:2 |
| 2 | [poños] | 5: [pọ́yn̮s] | unrelated |
| 3 | [poinos] | 1: [pŭ́ṅnọs] | stress, diacritic:1, substituted_chars:2 |
| 4 | [poins] | 14: [pwẹ̃́ns] | stress, substituted_chars:2 |
| 5 | [poinz] | 14: [pwẹ̃́ns] | unrelated |
| 6 | [pwens] | 14: [pwẹ̃́ns] | stress, diacritic:1 |
| 7 | [pwen] | 14: [pwẹ̃́ns] | stress, diacritic:1, missing_chars:1 |
| 8 | [pwèn] | 14: [pwẹ̃́ns] | stress, diacritic:1, missing_chars:1 |
| 9 | [pwẽ] | 17: [pwę̃́] | stress, diacritic:1 |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [ré̄gem] | ✓ |
| 1 | [rḗge] | [ré̄ge] (step 1) | ✓ wrong_date |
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
| 2 | [ré̄ye] ← [ré̄je] | 1: [rḗge] | substituted_chars:1 |
| 3 | [réy] ← [réj] | 4: [rẹ́y] | diacritic:1 |
| 4 | [réi] | 1: [rḗge] | substituted_chars:1, missing_chars:1 |
| 5 | [rói] | 4: [rẹ́y] | unrelated |
| 6 | [ru̯é] | 1: [rḗge] | stress, substituted_chars:1, missing_chars:1 |
| 7 | [ru̯è] | 4: [rẹ́y] | unrelated |
| 8 | [ru̯a] | 4: [rẹ́y] | unrelated |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pĕkkatós] | ✗ stress |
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
| 1 | [pĕkkátum] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:2 |
| 2 | [pĕkkátu] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [pĕkátu] | 1: [pẹkkā́tos] | substituted_chars:2, missing_chars:2 |
| 4 | [pĕké] | 23: [pœšẹ́(z)] | unrelated |
| 5 | [pĕtšé] | 23: [pœšẹ́(z)] | unrelated |
| 6 | [pĕtšyé] ← [pĕtšjé] | 19: [pe̥tšyẹ́ts] | stress, diacritic:1, substituted_chars:1, missing_chars:2 |
| 7 | [pĕtšyéts] ← [pĕtšjéts] | 19: [pe̥tšyẹ́ts] | diacritic:2 |
| 8 | [pĕšyéts] ← [pĕšjéts] | 19: [pe̥tšyẹ́ts] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 9 | [pĕšéts] | 20: [pe̥šyẹ́s] | stress, diacritic:1, substituted_chars:2 |
| 10 | [pĕšé] | 23: [pœšẹ́(z)] | unrelated |
| 11 | [péšé] | 23: [pœšẹ́(z)] | unrelated |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [cínĕrem] | ✗ substituted_chars:1 |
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
| 1 | [cínĕre] | 1: [kẹ́nęrę] | unrelated |
| 2 | [cénere] | 1: [kẹ́nęrę] | unrelated |
| 3 | [tsénere] | 3: [tsẹ́ndrę] | diacritic:2, substituted_chars:1 |
| 4 | [tsénre] | 3: [tsẹ́ndrę] | diacritic:2, missing_chars:1 |
| 5 | [tséndre] | 3: [tsẹ́ndrę] | diacritic:2 |
| 6 | [tséndre̥] ← [tséndrə] | 4: [tsẹ́ndre̥] | diacritic:1 |
| 7 | [séndre̥] ← [séndrə] | 7: [sã́ndre̥] | substituted_chars:1 |
| 8 | [sẽndrǝ] | 7: [sã́ndre̥] | stress, substituted_chars:2 |
| 9 | [sẽdrǝ] | 9: [sã́drœ] | stress, substituted_chars:2 |
| 10 | [sãdrǝ] | 9: [sã́drœ] | stress, substituted_chars:1 |
| 11 | [sãdr] | 9: [sã́drœ] | stress, missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕliórem] | ✗ parentheses |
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
| 1 | [mĕliore] | 1: [melyṓre] | stress, substituted_chars:1 |
| 2 | [mĕlyorẹ́] ← [mĕljore] | 1: [melyṓre] | stress, diacritic:1 |
| 3 | [mel̮orẹ́] ← [meʎore] | 2: [mel̮ọ́re] | stress, diacritic:2 |
| 4 | [mel̮ọ́r] ← [meʎor] | 2: [mel̮ọ́re] | missing_chars:1 |
| 5 | [meil̮ọ́r] ← [meiʎor] | 2: [mel̮ọ́re] | extra_chars:1, missing_chars:1 |
| 6 | [meil̮œ́r] ← [meiʎœr] | 2: [mel̮ọ́re] | substituted_chars:1, extra_chars:1, missing_chars:1 |
| 7 | [meiyœ́r] ← [meijœr] | 1: [melyṓre] | substituted_chars:2, missing_chars:1 |
| 8 | [mèyœ́r] ← [mèjœr] | 9: [męyœ̣́r] | diacritic:2 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kálidum] | ✓ |
| 1 | [kálĭdŭ(m)] | [kálidu] (step 1) | ≈ parentheses, wrong_date |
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
| 2 | [čálidu] | 2: [kál(ĭ)dŭ] | substituted_chars:1 |
| 3 | [čáldu] | 2: [kál(ĭ)dŭ] | substituted_chars:1, missing_chars:1 |
| 4 | [čáld] | 2: [kál(ĭ)dŭ] | substituted_chars:1, missing_chars:2 |
| 5 | [čáwd] | 3: [káłdŭ] | unrelated |
| 6 | [šáwd] | 9: [tšáłd] | substituted_chars:1, missing_chars:1 |
| 7 | [šáwt] | 12: [šáu̯t] | substituted_chars:1 |
| 8 | [šót] | 12: [šáu̯t] | stress, substituted_chars:1, missing_chars:1 |
| 9 | [šó] | 16: [šọ́] | diacritic:1 |
