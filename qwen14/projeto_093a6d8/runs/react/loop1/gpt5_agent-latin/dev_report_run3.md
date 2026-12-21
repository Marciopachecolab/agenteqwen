# gpt5_agent-latin — dev, run 3

Model `gpt-5`, prompt `react-latin`, last run 2026-12-19T22:38:54+00:00.

Change from `agent/qwen14b_agent-latin`: same agent, other model: GPT-5 (Azure) instead of qwen3:14b

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 3/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.01 |
| model steps that are right, exact (precision) | 0.01 |
| order (words with 2+ steps found) | – |
| dates | 0.00 |
| weighted score: etymon / steps | 0.72 / 0.01 |

Errors (number of model steps with each tag): stress 35, substituted_chars 31, diacritic 30, missing_chars 21, unrelated 8, quantity 4, extra_chars 3, missing_brackets 1, wrong_date 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/6 | – | ✗ | – | stress, diacritic, missing_chars |
| bonitate > bonté | ✓ | 0/15 | 0/7 | – | ✗ | – | diacritic, stress, missing_chars |
| pugnos > poinz | ✗ | 0/17 | 0/10 | – | ✗ | – | stress, unrelated, missing_chars |
| regem > rei | ✗ | 0/11 | 0/8 | – | ✗ | – | quantity, stress, substituted_chars |
| peccatos > pechiez | ✓ | 0/24 | 0/9 | – | ✗ | – | diacritic, substituted_chars, missing_chars |
| cinerem > cendre | ✗ | 0/10 | 0/11 | – | ✗ | – | substituted_chars, diacritic, stress |
| meliorem > meillor | ✗ | 1/12 | 1/10 | – | ✗ | 0.00 | substituted_chars, extra_chars, diacritic |
| calidum > chaut | ✗ | 0/16 | 0/9 | – | ✗ | – | stress, missing_chars, substituted_chars |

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
| 1 | [kantār] | 1: [kantáre] | stress, missing_chars:1 |
| 2 | [tšantar] | 8: [tšantę̄́r] | stress, substituted_chars:1 |
| 3 | [tšanter] | 8: [tšantę̄́r] | stress, diacritic:1 |
| 4 | [šanter] | 8: [tšantę̄́r] | stress, diacritic:1, missing_chars:1 |
| 5 | [šãter] | 11: [šãntẹ́r] | stress, diacritic:1, missing_chars:1 |
| 6 | [šãte] | 13: [šãtẹ́] | stress, diacritic:1 |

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
| 15 | [bǫ̃tẹ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bonitate] | 1: [bǫnĭtátę] | stress, diacritic:2 |
| 2 | [bontate] | 3: [bǫntā́tę] | stress, diacritic:2 |
| 3 | [bontade] | 5: [bọntā́dę] | stress, diacritic:2 |
| 4 | [bontae] | 3: [bǫntā́tę] | stress, diacritic:2, missing_chars:1 |
| 5 | [bonté] | 11: [bọntę̄́] | diacritic:2 |
| 6 | [bõnte] | 11: [bọntę̄́] | stress, diacritic:2 |
| 7 | [bõté] | 15: [bǫ̃tẹ́] | diacritic:2 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púṅnōs] (acc. pl. de pugnus) | ✗ missing_brackets, extra_chars:21 |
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
| 1 | [púños] | 1: [pŭ́ṅnọs] | diacritic:2, missing_chars:1 |
| 2 | [poños] | 5: [pọ́yn̮s] | unrelated |
| 3 | [poiños] | 1: [pŭ́ṅnọs] | unrelated |
| 4 | [poiñs] | 5: [pọ́yn̮s] | unrelated |
| 5 | [poins] | 14: [pwẹ̃́ns] | stress, substituted_chars:2 |
| 6 | [poins] (poinz) | 14: [pwẹ̃́ns] | missing_brackets, unrelated |
| 7 | [puens] | 1: [pŭ́ṅnọs] | stress, substituted_chars:1, missing_chars:1 |
| 8 | [pwens] | 14: [pwẹ̃́ns] | stress, diacritic:1 |
| 9 | [pwę̃s] | 15: [pwę̃́ns] | stress, missing_chars:1 |
| 10 | [pwę̃] | 17: [pwę̃́] | stress |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rĕ́gĕm] | ✗ quantity |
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
| 1 | [rĕ́gĕ] | 1: [rḗge] | quantity |
| 2 | [rĕ́ǧe] | 1: [rḗge] | quantity, diacritic:1 |
| 3 | [rĕ́že] | 1: [rḗge] | quantity, substituted_chars:1 |
| 4 | [rĕ́ye] ← [rĕ́je] | 1: [rḗge] | quantity, substituted_chars:1 |
| 5 | [rẹi̯] | 5: [rẹ́i̯] | stress |
| 6 | [rǫi̯] | 6: [rǫ́i̯] | stress |
| 7 | [rwe] | 8: [rwẹ́] | stress, diacritic:1 |
| 8 | [rwa] | 8: [rwẹ́] | stress, substituted_chars:1 |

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
| 1 | [pekkátos] | 1: [pẹkkā́tos] | diacritic:1 |
| 2 | [pečátos] | 1: [pẹkkā́tos] | substituted_chars:2, missing_chars:1 |
| 3 | [pečáos] | 1: [pẹkkā́tos] | substituted_chars:2, missing_chars:2 |
| 4 | [pečéos] | 20: [pe̥šyẹ́s] | unrelated |
| 5 | [pečyéos] ← [pečjéos] | 20: [pe̥šyẹ́s] | unrelated |
| 6 | [pečyés] ← [pečjés] | 20: [pe̥šyẹ́s] | diacritic:2, substituted_chars:1 |
| 7 | [pešyés] ← [pešjés] | 20: [pe̥šyẹ́s] | diacritic:2 |
| 8 | [pešés] | 20: [pe̥šyẹ́s] | diacritic:2, missing_chars:1 |
| 9 | [péšé] | 23: [pœšẹ́(z)] | unrelated |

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
| 1 | [kĭ́nĕrĕ] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 2 | [kénerǝ] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 3 | [kénrǝ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 4 | [kéndrǝ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:2 |
| 5 | [tséndrǝ] | 3: [tsẹ́ndrę] | diacritic:1, substituted_chars:1 |
| 6 | [tsèndrǝ] | 3: [tsẹ́ndrę] | stress, diacritic:1, substituted_chars:1 |
| 7 | [sèndrǝ] | 7: [sã́ndre̥] | stress, substituted_chars:2 |
| 8 | [sẽndrǝ] | 7: [sã́ndre̥] | stress, substituted_chars:2 |
| 9 | [sẽdrǝ] | 9: [sã́drœ] | stress, substituted_chars:2 |
| 10 | [sãdrǝ] | 9: [sã́drœ] | stress, substituted_chars:1 |
| 11 | [sãdr] | 9: [sã́drœ] | stress, missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlĭṓrĕm] | ✗ parentheses |
| 1 | [melyṓre] | [mĕlyṓrĕ] ← [mĕljṓrĕ] (step 2) | ✓ wrong_date |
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
| 3 | [mĕl’ṓrĕ] | 1: [melyṓre] | substituted_chars:1 |
| 4 | [meil’ṓrĕ] | 1: [melyṓre] | substituted_chars:1, extra_chars:1 |
| 5 | [meil’ór] | 1: [melyṓre] | substituted_chars:1, extra_chars:1, missing_chars:1 |
| 6 | [meil’óur] | 1: [melyṓre] | substituted_chars:3, extra_chars:1 |
| 7 | [meil’ör] | 1: [melyṓre] | unrelated |
| 8 | [meiyọ̈́r] ← [meijör] | 1: [melyṓre] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 9 | [meyọ̈́r] ← [mejör] | 9: [męyœ̣́r] | diacritic:1, substituted_chars:1 |
| 10 | [mèyọ̈́r] ← [mèjör] | 9: [męyœ̣́r] | diacritic:1, substituted_chars:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kắlĭdŭm] (acc. masc. sg. de calidus) | ✗ missing_brackets, extra_chars:28 |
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
| 3 | [kald] | 2: [kál(ĭ)dŭ] | stress, missing_chars:2 |
| 4 | [čald] | 2: [kál(ĭ)dŭ] | stress, substituted_chars:1, missing_chars:2 |
| 5 | [šald] | 9: [tšáłd] | stress, substituted_chars:1, missing_chars:1 |
| 6 | [šaud] | 9: [tšáłd] | stress, substituted_chars:1, missing_chars:1 |
| 7 | [šaut] | 12: [šáu̯t] | stress, diacritic:1 |
| 8 | [šot] | 12: [šáu̯t] | stress, substituted_chars:1, missing_chars:1 |
| 9 | [šo] | 16: [šọ́] | stress, diacritic:1 |
