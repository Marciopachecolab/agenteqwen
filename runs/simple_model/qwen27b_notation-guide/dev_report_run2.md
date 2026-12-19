# 04_notation-guide — dev, run 2

Model `qwen/qwen3.8-27b`, prompt `v3`, last run 2026-12-14T11:16:46+00:00.

Change from `baselines/qwen`: a short guide to the Bourciez notation is added to prompt v1 (prompt v3); no IPA conversion, as in the baseline

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 0/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.00 |
| model steps that are right, exact (precision) | 0.00 |
| order (words with 2+ steps found) | – |
| dates | – |
| weighted score: etymon / steps | 0.35 / 0.00 |

Errors (number of model steps with each tag): unrelated 43, substituted_chars 24, stress 20, ipa_symbol 15, diacritic 10, extra_chars 9, missing_chars 6

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✗ | 0/13 | 0/9 | – | ✗ | – | unrelated, ipa_symbol, substituted_chars |
| bonitate > bonté | ✗ | 0/15 | 0/11 | – | ✗ | – | unrelated, substituted_chars, stress |
| pugnos > poinz | ✗ | 0/17 | 0/10 | – | ✗ | – | unrelated, extra_chars, substituted_chars |
| regem > rei | ✗ | 0/11 | 0/9 | – | ✗ | – | extra_chars, substituted_chars, diacritic |
| peccatos > pechiez | ✗ | 0/24 | 0/6 | – | ✗ | – | diacritic, extra_chars, substituted_chars |
| cinerem > cendre | ✗ | 0/10 | 0/11 | – | ✗ | – | unrelated, substituted_chars, missing_chars |
| meliorem > meillor | ✗ | 0/12 | 0/7 | – | ✗ | – | substituted_chars, ipa_symbol, missing_chars |
| calidum > chaut | ✗ | 0/16 | 0/9 | – | ✗ | – | unrelated, stress, ipa_symbol |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kāntāRE] | ✗ stress, substituted_chars:2 |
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
| 1 | [kántaRE] | 1: [kantáre] | stress, substituted_chars:2 |
| 2 | [šántaRE] | 1: [kantáre] | stress, substituted_chars:3 |
| 3 | [šámeTE] | 8: [tšantę̄́r] | unrelated |
| 4 | [šampəTE] | 1: [kantáre] | ipa_symbol:ə, unrelated |
| 5 | [šaməTE] | 8: [tšantę̄́r] | ipa_symbol:ə, unrelated |
| 6 | [šɔ̃TE] | 13: [šãtẹ́] | unrelated |
| 7 | [šɔ̃tə] | 13: [šãtẹ́] | ipa_symbol:ə, stress, substituted_chars:2 |
| 8 | [ʃɑ̃tə] | 13: [šãtẹ́] | ipa_symbol:ə, ipa_symbol:ʃ, unrelated |
| 9 | [ʃɑ̃t] | 13: [šãtẹ́] | ipa_symbol:ʃ, unrelated |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bōnitàtɛ] | ✗ stress, quantity, diacritic:1, substituted_chars:1 |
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
| 1 | [bōnitàjɛ] | 1: [bǫnĭtátę] | ipa_symbol:j, stress, diacritic:2, substituted_chars:2 |
| 2 | [bōnjātɛ] | 3: [bǫntā́tę] | ipa_symbol:j, stress, diacritic:1, substituted_chars:2 |
| 3 | [bụ̃tɛ] | 15: [bǫ̃tẹ́] | stress, substituted_chars:2 |
| 4 | [bụ̃t] | 15: [bǫ̃tẹ́] | stress, substituted_chars:1, missing_chars:1 |
| 5 | [bũ̃t] | 15: [bǫ̃tẹ́] | stress, substituted_chars:1, missing_chars:1 |
| 6 | [bũ̃rn] | 15: [bǫ̃tẹ́] | unrelated |
| 7 | [bũ̃n] | 11: [bọntę̄́] | unrelated |
| 8 | [bũ̃] | 15: [bǫ̃tẹ́] | unrelated |
| 9 | [bõ̃] | 15: [bǫ̃tẹ́] | unrelated |
| 10 | [bójã] | 15: [bǫ̃tẹ́] | ipa_symbol:j, unrelated |
| 11 | [bṍ] | 15: [bǫ̃tẹ́] | unrelated |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [PÚgnǎs] | ✗ substituted_chars:4 |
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
| 1 | [PÚwoins] | 14: [pwẹ̃́ns] | unrelated |
| 2 | [PÚŭoins] | 1: [pŭ́ṅnọs] | unrelated |
| 3 | [PÚwoïðz] | 13: [pwẹ̃́nts] | unrelated |
| 4 | [PÚwoïz] | 14: [pwẹ̃́ns] | unrelated |
| 5 | [PÚŭoins] | 1: [pŭ́ṅnọs] | unrelated |
| 6 | [PÚüoins] | 14: [pwẹ̃́ns] | unrelated |
| 7 | [PÚęnz] | 14: [pwẹ̃́ns] | unrelated |
| 8 | [PÚǭoz] | 5: [pọ́yn̮s] | unrelated |
| 9 | [pwoinz] | 14: [pwẹ̃́ns] | stress, substituted_chars:2, extra_chars:1 |
| 10 | [pwoïnz] | 14: [pwẹ̃́ns] | stress, substituted_chars:2, extra_chars:1 |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [ré̄gẹm] | ✗ diacritic:1 |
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
| 1 | [ré̄gẹm] | 1: [rḗge] | substituted_chars:1, extra_chars:1 |
| 2 | [régẹm] | 1: [rḗge] | substituted_chars:1, extra_chars:1 |
| 3 | [réggẹ́] | 1: [rḗge] | stress, diacritic:1, extra_chars:1 |
| 4 | [réggę́] | 1: [rḗge] | stress, diacritic:1, extra_chars:1 |
| 5 | [regę́] | 1: [rḗge] | stress, diacritic:1 |
| 6 | [redjé̃́] | 1: [rḗge] | ipa_symbol:j, unrelated |
| 7 | [rel̪ę̃́] | 1: [rḗge] | stress, diacritic:1, substituted_chars:1 |
| 8 | [rɛiji̥] | 1: [rḗge] | ipa_symbol:j, unrelated |
| 9 | [rwá] | 8: [rwẹ́] | substituted_chars:1 |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pek-ká-tús] | ✗ stress, substituted_chars:1, extra_chars:2 |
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
| 1 | [pek-ká-d͜žos] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:1, extra_chars:3 |
| 2 | [pék-á-žos] | 1: [pẹkkā́tos] | stress, diacritic:1, substituted_chars:2, extra_chars:1 |
| 3 | [peké-á-žos] | 1: [pẹkkā́tos] | stress, diacritic:1, substituted_chars:2, extra_chars:2 |
| 4 | [pěč-ú-š-os] | 1: [pẹkkā́tos] | unrelated |
| 5 | [pěčúšos] | 1: [pẹkkā́tos] | unrelated |
| 6 | [pěčúš-o] | 23: [pœšẹ́(z)] | unrelated |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kínerɛm] | ✗ substituted_chars:1 |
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
| 1 | [t͜šínerɛm] | 2: [t͜sẹ́ndrę] | unrelated |
| 2 | [t͜šínɛrɛ] | 2: [t͜sẹ́ndrę] | unrelated |
| 3 | [t͜šínɛ́rɛ] | 2: [t͜sẹ́ndrę] | unrelated |
| 4 | [t͜šílɛ́rɛ] | 2: [t͜sẹ́ndrę] | unrelated |
| 5 | [t͜šíl̮ɛ́rɛ] | 2: [t͜sẹ́ndrę] | unrelated |
| 6 | [t͜šíl̮ɛ́r] | 2: [t͜sẹ́ndrę] | unrelated |
| 7 | [t͜še̥l̮ɛ́r] | 2: [t͜sẹ́ndrę] | unrelated |
| 8 | [t͜šɛ́r] | 9: [sã́drœ] | unrelated |
| 9 | [šɛ́r] | 9: [sã́drœ] | unrelated |
| 10 | [šɛ́R] | 10: [sã́dR] | unrelated |
| 11 | [sǣ́R] | 10: [sã́dR] | stress, substituted_chars:1, missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlĭṓrĕm] | ✗ parentheses |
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
| 1 | [mĕlĭṓrɛ] | 1: [melyṓre] | substituted_chars:2 |
| 2 | [mĕlĭɔ́rɛ] | 1: [melyṓre] | substituted_chars:3 |
| 3 | [mĕyɔ́rɛ] | 1: [melyṓre] | substituted_chars:2, missing_chars:1 |
| 4 | [mĕyɔ́r] | 9: [męyœ̣́r] | diacritic:1, substituted_chars:1 |
| 5 | [mĕjœ́r] | 2: [mel̮ọ́re] | ipa_symbol:j, substituted_chars:2, missing_chars:1 |
| 6 | [mœ̣jœ̣R] | 8: [męl̮œ̣́r] | ipa_symbol:j, unrelated |
| 7 | [mœ̣jœ̊R] | 11: [męl̮œ̨́R] | ipa_symbol:j, unrelated |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kălídúm] | ✗ stress |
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
| 1 | [kălídú] | 2: [kál(ĭ)dŭ] | stress |
| 2 | [kălýdú] | 2: [kál(ĭ)dŭ] | stress, substituted_chars:1 |
| 3 | [ʧólud] | 2: [kál(ĭ)dŭ] | unrelated |
| 4 | [ʧóud] | 3: [káłdŭ] | unrelated |
| 5 | [ʧəuld] | 9: [tšáłd] | ipa_symbol:ə, unrelated |
| 6 | [ʧəudʎ] | 3: [káłdŭ] | ipa_symbol:ə, ipa_symbol:ʎ, unrelated |
| 7 | [ʧud] | 14: [šáọ] | unrelated |
| 8 | [šud] | 14: [šáọ] | unrelated |
| 9 | [ša] | 14: [šáọ] | stress, missing_chars:1 |
