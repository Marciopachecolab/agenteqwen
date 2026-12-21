# gpt5-v4 — dev

Model `gpt-5`, prompt `v4`, last run 2026-12-18T20:54:04+00:00.

Change from `baselines/gpt5`: prompt v4 instead of v1 (says to derive the word down to modern French) and IPA symbols converted to Bourciez, like qwen8b_ipa-conversion and the agents

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 4/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.01 |
| model steps that are right, exact (precision) | 0.02 |
| order (words with 2+ steps found) | – |
| dates | 0.00 |
| weighted score: etymon / steps | 0.85 / 0.01 |

Errors (number of model steps with each tag): stress 37, diacritic 34, substituted_chars 33, missing_chars 19, unrelated 12, wrong_date 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 1/13 | 1/6 | – | ✗ | 0.00 | diacritic, substituted_chars, missing_chars |
| bonitate > bonté | ✗ | 0/15 | 0/6 | – | ✗ | – | diacritic, substituted_chars |
| pugnos > poinz | ✗ | 0/17 | 0/10 | – | ✗ | – | unrelated, stress, substituted_chars |
| regem > rei | ✓ | 0/11 | 0/8 | – | ✗ | – | stress, substituted_chars, diacritic |
| peccatos > pechiez | ✓ | 0/24 | 0/10 | – | ✗ | – | diacritic, stress, missing_chars |
| cinerem > cendre | ✗ | 0/10 | 0/12 | – | ✗ | – | diacritic, substituted_chars, stress |
| meliorem > meillor | ✗ | 0/12 | 0/8 | – | ✗ | – | stress, substituted_chars, diacritic |
| calidum > chaut | ✓ | 0/16 | 0/10 | – | ✗ | – | stress, substituted_chars, missing_chars |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantā́re] | ✓ |
| 1 | [kantáre] | [kantáre] (step 1) | ✓ wrong_date |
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
| 2 | [čantáre] | 1: [kantáre] | substituted_chars:1 |
| 3 | [šantáre] | 1: [kantáre] | substituted_chars:1 |
| 4 | [šantér] | 8: [tšantę̄́r] | diacritic:1, missing_chars:1 |
| 5 | [šãtér] | 11: [šãntẹ́r] | diacritic:1, missing_chars:1 |
| 6 | [šãté] | 13: [šãtẹ́] | diacritic:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bonitā́tem] | ✗ extra_chars:1 |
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
| 1 | [bonitā́te] | 1: [bǫnĭtátę] | diacritic:2 |
| 2 | [bontā́te] | 3: [bǫntā́tę] | diacritic:2 |
| 3 | [bontéte] | 3: [bǫntā́tę] | diacritic:2, substituted_chars:1 |
| 4 | [bonté] | 11: [bọntę̄́] | diacritic:2 |
| 5 | [bònté] | 11: [bọntę̄́] | diacritic:2 |
| 6 | [bõté] | 15: [bǫ̃tẹ́] | diacritic:2 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [pugnós] | ✗ stress, substituted_chars:1 |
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
| 1 | [puñós] | 1: [pŭ́ṅnọs] | stress, diacritic:2, missing_chars:1 |
| 2 | [puñs] | 1: [pŭ́ṅnọs] | stress, substituted_chars:1, missing_chars:2 |
| 3 | [poĭñs] | 5: [pọ́yn̮s] | unrelated |
| 4 | [poĭ́ṅgs] ← [poĭŋgs] | 1: [pŭ́ṅnọs] | unrelated |
| 5 | [poĭ́ṅgts] ← [poĭŋgts] | 1: [pŭ́ṅnọs] | unrelated |
| 6 | [poĭ́ṅts] ← [poĭŋts] | 6: [pọ́yn̮ts] | stress, diacritic:2, substituted_chars:1 |
| 7 | [põĭts] | 5: [pọ́yn̮s] | unrelated |
| 8 | [pu̯ẽts] | 5: [pọ́yn̮s] | unrelated |
| 9 | [pu̯ẽ] | 17: [pwę̃́] | unrelated |
| 10 | [pu̯ę̃́] ← [pu̯ɛ̃] | 17: [pwę̃́] | substituted_chars:1 |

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
| 3 | [reiyẹ́] ← [reije] | 1: [rḗge] | unrelated |
| 4 | [reie] | 1: [rḗge] | stress, substituted_chars:1 |
| 5 | [rei] | 1: [rḗge] | stress, substituted_chars:1, missing_chars:1 |
| 6 | [roi] | 4: [rẹ́y] | unrelated |
| 7 | [rwe] | 8: [rwẹ́] | stress, diacritic:1 |
| 8 | [rwa] | 8: [rwẹ́] | stress, substituted_chars:1 |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pĕkkátōs] | ✓ |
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
| 1 | [pekkatos] | 1: [pẹkkā́tos] | stress, diacritic:1 |
| 2 | [pekatos] | 1: [pẹkkā́tos] | stress, substituted_chars:1, missing_chars:1 |
| 3 | [petšatos] | 1: [pẹkkā́tos] | stress, diacritic:1, substituted_chars:2 |
| 4 | [petšaos] | 4: [pẹtt̮ā́dos] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 5 | [petšas] | 4: [pẹtt̮ā́dos] | stress, diacritic:1, substituted_chars:1, missing_chars:2 |
| 6 | [petšés] | 16: [pẹtšíẹts] | stress, diacritic:1, substituted_chars:1, missing_chars:2 |
| 7 | [petšyés] ← [petšjés] | 19: [pe̥tšyẹ́ts] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 8 | [pešyés] ← [pešjés] | 20: [pe̥šyẹ́s] | diacritic:2 |
| 9 | [pešés] | 20: [pe̥šyẹ́s] | diacritic:2, missing_chars:1 |
| 10 | [pešé] | 23: [pœšẹ́(z)] | unrelated |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kínerĕm] | ✗ parentheses |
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
| 1 | [kínerĕ] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 2 | [kénerĕ] | 1: [kẹ́nęrę] | diacritic:3 |
| 3 | [tsénerĕ] | 3: [tsẹ́ndrę] | diacritic:2, substituted_chars:1 |
| 4 | [tsénrĕ] | 3: [tsẹ́ndrę] | diacritic:2, missing_chars:1 |
| 5 | [tséndrĕ] | 3: [tsẹ́ndrę] | diacritic:2 |
| 6 | [tsèndrĕ] | 3: [tsẹ́ndrę] | stress, diacritic:2 |
| 7 | [tsèndrǝ] | 3: [tsẹ́ndrę] | stress, diacritic:1, substituted_chars:1 |
| 8 | [sèndrǝ] | 7: [sã́ndre̥] | stress, substituted_chars:2 |
| 9 | [sẽndrǝ] | 7: [sã́ndre̥] | stress, substituted_chars:2 |
| 10 | [sẽdrǝ] | 9: [sã́drœ] | stress, substituted_chars:2 |
| 11 | [sãdrǝ] | 9: [sã́drœ] | stress, substituted_chars:1 |
| 12 | [sãdr] | 9: [sã́drœ] | stress, missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [meliṓrem] | ✗ parentheses |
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
| 1 | [meliōre] | 1: [melyṓre] | stress, substituted_chars:1 |
| 2 | [melyōrẹ́] ← [meljōre] | 1: [melyṓre] | stress, diacritic:1 |
| 3 | [meľōre] | 1: [melyṓre] | stress, substituted_chars:1, missing_chars:1 |
| 4 | [meľu̯ere] | 1: [melyṓre] | stress, diacritic:1, substituted_chars:2 |
| 5 | [meľœre] | 2: [mel̮ọ́re] | stress, diacritic:1, substituted_chars:1 |
| 6 | [meľœr] | 2: [mel̮ọ́re] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 7 | [mèľœr] | 8: [męl̮œ̣́r] | unrelated |
| 8 | [mèyœ́r] ← [mèjœr] | 9: [męyœ̣́r] | diacritic:2 |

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
| 3 | [čaldu] | 2: [kál(ĭ)dŭ] | stress, substituted_chars:1, missing_chars:1 |
| 4 | [čawdu] | 3: [káłdŭ] | stress, substituted_chars:2 |
| 5 | [čawdo] | 3: [káłdŭ] | unrelated |
| 6 | [čawd] | 3: [káłdŭ] | unrelated |
| 7 | [čawt] | 12: [šáu̯t] | stress, substituted_chars:2 |
| 8 | [šawt] | 12: [šáu̯t] | stress, substituted_chars:1 |
| 9 | [šot] | 12: [šáu̯t] | stress, substituted_chars:1, missing_chars:1 |
| 10 | [šo] | 16: [šọ́] | stress, diacritic:1 |
