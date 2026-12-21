# gpt5-v4 — dev, run 3

Model `gpt-5`, prompt `v4`, last run 2026-12-18T21:24:40+00:00.

Change from `baselines/gpt5`: prompt v4 instead of v1 (says to derive the word down to modern French) and IPA symbols converted to Bourciez, like qwen8b_ipa-conversion and the agents

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 3/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.00 |
| model steps that are right, exact (precision) | 0.00 |
| order (words with 2+ steps found) | – |
| dates | – |
| weighted score: etymon / steps | 0.64 / 0.00 |

Errors (number of model steps with each tag): stress 31, substituted_chars 23, diacritic 21, missing_chars 20, unrelated 17, extra_chars 2, tie_bar 2

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✗ | 0/13 | 0/8 | – | ✗ | – | stress, missing_chars, diacritic |
| bonitate > bonté | ✓ | 0/15 | 0/5 | – | ✗ | – | diacritic, substituted_chars, missing_chars |
| pugnos > poinz | ✗ | 0/17 | 0/8 | – | ✗ | – | unrelated, missing_chars, substituted_chars |
| regem > rei | ✓ | 0/11 | 0/6 | – | ✗ | – | stress, substituted_chars, diacritic |
| peccatos > pechiez | ✗ | 0/24 | 0/9 | – | ✗ | – | unrelated, diacritic, stress |
| cinerem > cendre | ✗ | 0/10 | 0/9 | – | ✗ | – | substituted_chars, diacritic, unrelated |
| meliorem > meillor | ✗ | 0/12 | 0/9 | – | ✗ | – | stress, missing_chars, substituted_chars |
| calidum > chaut | ✓ | 0/16 | 0/9 | – | ✗ | – | stress, substituted_chars, missing_chars |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kan'tāre] | ✗ stress, extra_chars:1 |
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
| 1 | [kantare] | 1: [kantáre] | stress |
| 2 | [kantar] | 1: [kantáre] | stress, missing_chars:1 |
| 3 | [k’antar] | 1: [kantáre] | stress, extra_chars:1, missing_chars:1 |
| 4 | [čantar] | 1: [kantáre] | stress, substituted_chars:1, missing_chars:1 |
| 5 | [čanter] | 1: [kantáre] | stress, substituted_chars:2, missing_chars:1 |
| 6 | [šanter] | 8: [tšantę̄́r] | stress, diacritic:1, missing_chars:1 |
| 7 | [šãter] | 11: [šãntẹ́r] | stress, diacritic:1, missing_chars:1 |
| 8 | [šãte] | 13: [šãtẹ́] | stress, diacritic:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bonitáte] | ✓ |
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
| 1 | [bontáte] | 3: [bǫntā́tę] | diacritic:2 |
| 2 | [bontéte] | 3: [bǫntā́tę] | diacritic:2, substituted_chars:1 |
| 3 | [bontté] | 3: [bǫntā́tę] | stress, diacritic:2, missing_chars:1 |
| 4 | [bonté] | 11: [bọntę̄́] | diacritic:2 |
| 5 | [bõté] | 15: [bǫ̃tẹ́] | diacritic:2 |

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
| 1 | [púgns] | 1: [pŭ́ṅnọs] | substituted_chars:1, missing_chars:1 |
| 2 | [púñs] | 1: [pŭ́ṅnọs] | substituted_chars:1, missing_chars:2 |
| 3 | [póñs] | 5: [pọ́yn̮s] | unrelated |
| 4 | [poíñs] | 5: [pọ́yn̮s] | unrelated |
| 5 | [poíṅs] ← [poíŋs] | 5: [pọ́yn̮s] | unrelated |
| 6 | [pu̯ẹ́ṅs] ← [pu̯eŋs] | 5: [pọ́yn̮s] | unrelated |
| 7 | [pu̯ẽs] | 5: [pọ́yn̮s] | unrelated |
| 8 | [pu̯ẽ] | 17: [pwę̃́] | unrelated |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [régem] | ✓ |
| 1 | [rḗge] | | not found |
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
| 1 | [rege] | 1: [rḗge] | stress |
| 2 | [reyẹ́] ← [reje] | 1: [rḗge] | stress, diacritic:1, substituted_chars:1 |
| 3 | [rei] | 1: [rḗge] | stress, substituted_chars:1, missing_chars:1 |
| 4 | [roi] | 4: [rẹ́y] | unrelated |
| 5 | [rwe] | 8: [rwẹ́] | stress, diacritic:1 |
| 6 | [rwa] | 8: [rwẹ́] | stress, substituted_chars:1 |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pek'kātọ̄́s] ← [pek'kaːtoːs] | ✗ stress, diacritic:1, extra_chars:1 |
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
| 1 | [pek'katos] | 1: [pẹkkā́tos] | stress, diacritic:1, extra_chars:1 |
| 2 | [pek'atos] | 1: [pẹkkā́tos] | stress, diacritic:1, substituted_chars:1 |
| 3 | [pek'atu] | 1: [pẹkkā́tos] | stress, diacritic:1, substituted_chars:2, missing_chars:1 |
| 4 | [pe'ké] | 23: [pœšẹ́(z)] | unrelated |
| 5 | [pe'čé] | 23: [pœšẹ́(z)] | unrelated |
| 6 | [pe'čyé] ← [pe'čjé] | 20: [pe̥šyẹ́s] | unrelated |
| 7 | [pe'šyé] ← [pe'šjé] | 20: [pe̥šyẹ́s] | unrelated |
| 8 | [pe'šé] | 23: [pœšẹ́(z)] | unrelated |
| 9 | [péšé] | 23: [pœšẹ́(z)] | unrelated |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [cínerem] | ✗ substituted_chars:1 |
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
| 1 | [cę́nere] | 1: [kẹ́nęrę] | unrelated |
| 2 | [cę́nre] | 1: [kẹ́nęrę] | unrelated |
| 3 | [tsę́nre] | 3: [tsẹ́ndrę] | diacritic:2, missing_chars:1 |
| 4 | [tsę́ndre] | 3: [tsẹ́ndrę] | diacritic:2 |
| 5 | [tsę́ndrǝ] | 3: [tsẹ́ndrę] | diacritic:1, substituted_chars:1 |
| 6 | [sę́ndrǝ] | 7: [sã́ndre̥] | substituted_chars:2 |
| 7 | [sã́ndrǝ] | 7: [sã́ndre̥] | substituted_chars:1 |
| 8 | [sã́drǝ] | 9: [sã́drœ] | substituted_chars:1 |
| 9 | [sãdr] | 9: [sã́drœ] | stress, missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlyórem] ← [mĕljórem] | ✗ substituted_chars:1 |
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
| 1 | [melyorẹ́] ← [meljore] | 1: [melyṓre] | stress, diacritic:1 |
| 2 | [meλore] | 1: [melyṓre] | stress, substituted_chars:1, missing_chars:1 |
| 3 | [meλor] | 1: [melyṓre] | stress, substituted_chars:1, missing_chars:2 |
| 4 | [meiλor] | 1: [melyṓre] | stress, substituted_chars:2, missing_chars:1 |
| 5 | [meiλour] | 1: [melyṓre] | unrelated |
| 6 | [meiλœr] | 1: [melyṓre] | unrelated |
| 7 | [meiyœ́r] ← [meijœr] | 1: [melyṓre] | substituted_chars:2, missing_chars:1 |
| 8 | [meyœ́r] ← [mejœr] | 9: [męyœ̣́r] | diacritic:2 |
| 9 | [mèyœ́r] ← [mèjœr] | 9: [męyœ̣́r] | diacritic:2 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kálidum] | ✓ |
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
| 1 | [kaldum] | 1: [kálĭdŭ(m)] | stress, missing_chars:1 |
| 2 | [kaldu] | 2: [kál(ĭ)dŭ] | stress, missing_chars:1 |
| 3 | [tšaldu] | 6: [t͜šáłdŭ] | stress, tie_bar, substituted_chars:1 |
| 4 | [tšaudu] | 6: [t͜šáłdŭ] | stress, tie_bar, substituted_chars:1 |
| 5 | [tšaud] | 9: [tšáłd] | stress, substituted_chars:1 |
| 6 | [tšaut] | 10: [tšáłt] | stress, substituted_chars:1 |
| 7 | [šaut] | 12: [šáu̯t] | stress, diacritic:1 |
| 8 | [šot] | 12: [šáu̯t] | stress, substituted_chars:1, missing_chars:1 |
| 9 | [šo] | 16: [šọ́] | stress, diacritic:1 |
