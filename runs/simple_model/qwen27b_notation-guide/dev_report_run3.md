# 04_notation-guide — dev, run 3

Model `qwen/qwen3.8-27b`, prompt `v3`, last run 2026-12-14T11:16:46+00:00.

Change from `baselines/qwen`: a short guide to the Bourciez notation is added to prompt v1 (prompt v3); no IPA conversion, as in the baseline

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 1/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.00 |
| model steps that are right, exact (precision) | 0.00 |
| order (words with 2+ steps found) | – |
| dates | – |
| weighted score: etymon / steps | 0.33 / 0.00 |

Errors (number of model steps with each tag): unrelated 38, substituted_chars 23, stress 13, ipa_symbol 12, diacritic 10, missing_chars 10, extra_chars 3

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✗ | 0/13 | 0/15 | – | ✗ | – | unrelated, substituted_chars, stress |
| bonitate > bonté | ✓ | 0/15 | 0/7 | – | ✗ | – | diacritic, substituted_chars, missing_chars |
| pugnos > poinz | ✗ | 0/17 | 0/5 | – | ✗ | – | substituted_chars, diacritic, missing_chars |
| regem > rei | ✗ | 0/11 | 0/8 | – | ✗ | – | substituted_chars, stress, ipa_symbol |
| peccatos > pechiez | ✗ | 0/24 | 0/5 | – | ✗ | – | unrelated, ipa_symbol |
| cinerem > cendre | ✗ | 0/10 | 0/6 | – | ✗ | – | unrelated |
| meliorem > meillor | ✗ | 0/12 | 0/9 | – | ✗ | – | unrelated, ipa_symbol |
| calidum > chaut | ✗ | 0/16 | 0/8 | – | ✗ | – | unrelated, missing_chars, substituted_chars |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantā̀re] | ✗ stress, diacritic:1 |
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
| 1 | [d͜žantsā̀re] | 1: [kantáre] | stress, diacritic:1, substituted_chars:1, extra_chars:2 |
| 2 | [d͜žantsǫr̩] | 1: [kantáre] | unrelated |
| 3 | [d͜žantsǫ́r] | 8: [tšantę̄́r] | substituted_chars:3, extra_chars:1 |
| 4 | [t͜šantsǫ́r] | 4: [t͜šantáre] | stress, substituted_chars:3 |
| 5 | [t͜šntsǫ́r] | 4: [t͜šantáre] | stress, substituted_chars:3, missing_chars:1 |
| 6 | [t͜šntsǫ̃́r] | 4: [t͜šantáre] | stress, substituted_chars:3, missing_chars:1 |
| 7 | [t͜šnsǫ̃́r] | 4: [t͜šantáre] | substituted_chars:2, missing_chars:2 |
| 8 | [t͜šɔ̃́ns] | 12: [šãntẹ́] | unrelated |
| 9 | [t͜šɔ̃́n] | 12: [šãntẹ́] | unrelated |
| 10 | [t͜šɔ̃́s] | 13: [šãtẹ́] | unrelated |
| 11 | [t͜šɔ̃́] | 13: [šãtẹ́] | unrelated |
| 12 | [šɔ̃́] | 13: [šãtẹ́] | unrelated |
| 13 | [šǫ̃́] | 13: [šãtẹ́] | unrelated |
| 14 | [šɔ̃́] | 13: [šãtẹ́] | unrelated |
| 15 | [šā́ntə] | 12: [šãntẹ́] | ipa_symbol:ə, stress, diacritic:1, substituted_chars:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bonĭtā́te] | ✓ |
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
| 1 | [bonĭtāt] | 1: [bǫnĭtátę] | stress, diacritic:1, missing_chars:1 |
| 2 | [bonĭd͜ȝā́t] | 1: [bǫnĭtátę] | diacritic:1, substituted_chars:1, extra_chars:1, missing_chars:1 |
| 3 | [bond͜ȝā́t] | 1: [bǫnĭtátę] | diacritic:1, substituted_chars:2, missing_chars:1 |
| 4 | [bontỹ́] | 11: [bọntę̄́] | diacritic:1, substituted_chars:1 |
| 5 | [bonty̯ū́] | 9: [bọntę̄́δ] | stress, diacritic:1, substituted_chars:2 |
| 6 | [bontū́] | 11: [bọntę̄́] | diacritic:1, substituted_chars:1 |
| 7 | [bṓ] | 15: [bǫ̃tẹ́] | unrelated |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púgnos] | ✗ substituted_chars:1 |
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
| 1 | [púno̯s] | 1: [pŭ́ṅnọs] | diacritic:1, missing_chars:1 |
| 2 | [púnows] | 1: [pŭ́ṅnọs] | diacritic:1, substituted_chars:2 |
| 3 | [pwãs] | 14: [pwẹ̃́ns] | stress, substituted_chars:1, missing_chars:1 |
| 4 | [pwãzs̠] | 14: [pwẹ̃́ns] | unrelated |
| 5 | [pwã] | 17: [pwę̃́] | stress, substituted_chars:1 |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rẹ̄gǝm] | ✗ stress, diacritic:1, substituted_chars:1 |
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
| 1 | [rẹ̄ɟǝm] | 2: [rẹ́ge] | unrelated |
| 2 | [rẹ̄ɟe] | 2: [rẹ́ge] | stress, substituted_chars:1 |
| 3 | [rẹ̄ʃe] | 2: [rẹ́ge] | ipa_symbol:ʃ, stress, substituted_chars:1 |
| 4 | [rẹ́ə] | 4: [rẹ́y] | ipa_symbol:ə, substituted_chars:1 |
| 5 | [rə́ə] | 4: [rẹ́y] | ipa_symbol:ə, unrelated |
| 6 | [rúa] | 7: [rúẹ̯] | substituted_chars:1 |
| 7 | [ruó] | 7: [rúẹ̯] | stress, substituted_chars:1 |
| 8 | [ruá] | 7: [rúẹ̯] | stress, substituted_chars:1 |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [péccĀtos] | ✗ stress, substituted_chars:3 |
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
| 1 | [piccĕθos] | 1: [pẹkkā́tos] | unrelated |
| 2 | [picĕnkos] | 1: [pẹkkā́tos] | unrelated |
| 3 | [pit͡sec̃os] | 1: [pẹkkā́tos] | unrelated |
| 4 | [pět͡şec̃oz] | 1: [pẹkkā́tos] | unrelated |
| 5 | [pěşec̃oʒ] | 1: [pẹkkā́tos] | ipa_symbol:ʒ, unrelated |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [KinÉrĕm] | ✗ stress, substituted_chars:2 |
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
| 1 | [šнерĕm] | 1: [kẹ́nęrę] | unrelated |
| 2 | [šRĕm] | 10: [sã́dR] | unrelated |
| 3 | [šřãe̥m] | 10: [sã́dR] | unrelated |
| 4 | [ɒ̃Rm] | 10: [sã́dR] | unrelated |
| 5 | [ɒ̃dʁÉ] | 9: [sã́drœ] | unrelated |
| 6 | [ɑ̃dʁÉ] | 9: [sã́drœ] | unrelated |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [melíǫrĕm] | ✗ stress, diacritic:1 |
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
| 1 | [mértiǫẽ̥m̥] | 1: [melyṓre] | unrelated |
| 2 | [mirei̯ẽ̃m̃] | 1: [melyṓre] | unrelated |
| 3 | [məɽīẽ̃m̃] | 2: [mel̮ọ́re] | ipa_symbol:ə, unrelated |
| 4 | [məɽɽīẽ̥m̥] | 1: [melyṓre] | ipa_symbol:ə, unrelated |
| 5 | [məɽɽīt͜šːẽ̥] | 1: [melyṓre] | ipa_symbol:ː, ipa_symbol:ə, unrelated |
| 6 | [məɽɽīẽ̥] | 2: [mel̮ọ́re] | ipa_symbol:ə, unrelated |
| 7 | [məɽīẽ̥] | 8: [męl̮œ̣́r] | ipa_symbol:ə, unrelated |
| 8 | [məɽːīẽ̥] | 8: [męl̮œ̣́r] | ipa_symbol:ː, ipa_symbol:ə, unrelated |
| 9 | [məɽīə̃] | 8: [męl̮œ̣́r] | ipa_symbol:ə, unrelated |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [ắlidum] | ✗ missing_chars:1 |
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
| 1 | [ắwidum] | 1: [kálĭdŭ(m)] | substituted_chars:1, missing_chars:1 |
| 2 | [ắwdum] | 1: [kálĭdŭ(m)] | substituted_chars:1, missing_chars:2 |
| 3 | [ắšum] | 14: [šáọ] | unrelated |
| 4 | [ắšu] | 16: [šọ́] | unrelated |
| 5 | [ó̥šu] | 16: [šọ́] | unrelated |
| 6 | [ɔ́yʊ] | 14: [šáọ] | unrelated |
| 7 | [oáud] | 3: [káłdŭ] | unrelated |
| 8 | [ɔ́] | 16: [šọ́] | unrelated |
