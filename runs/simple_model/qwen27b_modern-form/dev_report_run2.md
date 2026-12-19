# 03_modern-form — dev, run 2

Model `qwen/qwen3.8-27b`, prompt `v2`, last run 2026-12-02T16:09:25+00:00.

Change from `01_ipa-conversion`: the modern French word is added to the prompt (prompt v2), e.g. regem > rei (français moderne : roi)

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 0/8 |
| final form correct | 2/8 |
| jury steps found, exact (recall) | 0.04 |
| model steps that are right, exact (precision) | 0.06 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.00 |
| weighted score: etymon / steps | 0.16 / 0.09 |

Errors (number of model steps with each tag): unrelated 42, substituted_chars 18, missing_chars 8, stress 8, extra_chars 5, wrong_date 4, diacritic 3

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✗ | 0/13 | 0/4 | – | ✗ | – | unrelated, missing_chars, stress |
| bonitate > bonté | ✗ | 1/15 | 1/7 | – | ✓ | 0.00 | substituted_chars, diacritic, missing_chars |
| pugnos > poinz | ✗ | 0/17 | 0/11 | – | ✗ | – | unrelated |
| regem > rei | ✗ | 2/11 | 2/9 | 1.00 | ✗ | 0.00 | unrelated, extra_chars, wrong_date |
| peccatos > pechiez | ✗ | 0/24 | 0/7 | – | ✗ | – | unrelated |
| cinerem > cendre | ✗ | 0/10 | 0/13 | – | ✗ | – | substituted_chars, unrelated, missing_chars |
| meliorem > meillor | ✗ | 0/12 | 0/7 | – | ✗ | – | unrelated, missing_chars, extra_chars |
| calidum > chaut | ✗ | 1/16 | 1/9 | – | ✓ | 0.00 | unrelated, substituted_chars, stress |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kʼántarę] ← [ˈkʼanta rɛ] | ✗ stress, diacritic:1, extra_chars:1 |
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
| 1 | [kʼánrę] ← [ˈkʼanrɛ] | 1: [kantáre] | unrelated |
| 2 | [tšánrę] ← [ˈtʃanrɛ] | 8: [tšantę̄́r] | stress, substituted_chars:1, missing_chars:1 |
| 3 | [tšáwnrę] ← [ˈtʃawnrɛ] | 8: [tšantę̄́r] | stress, substituted_chars:1, extra_chars:1, missing_chars:1 |
| 4 | [šáʔn] ← [ʃaʔn] | 13: [šãtẹ́] | unrelated |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bǫnitẹ́](bōnītāte) ← [bɔniˈte] (bōnītāte) | ✗ missing_brackets, stress, quantity, extra_chars:8 |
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
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ́] ← [bɔ̃te] (step 7) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bǫnitọ́:t] ← [bɔniˈto:t] | 1: [bǫnĭtátę] | substituted_chars:3 |
| 2 | [bǫnitọ́] ← [bɔniˈto] | 1: [bǫnĭtátę] | stress, substituted_chars:1, missing_chars:2 |
| 3 | [bǫn̮tọ́] ← [bɔ.ɲˈto] | 11: [bọntę̄́] | unrelated |
| 4 | [bǫ̃tọ́] ← [bɔ̃ˈto] | 15: [bǫ̃tẹ́] | substituted_chars:1 |
| 5 | [bǫ̃té̥] ← [bɔ̃ˈtə] | 15: [bǫ̃tẹ́] | diacritic:1 |
| 6 | [bu̯té̥] ← [bu̯ˈtə] | 15: [bǫ̃tẹ́] | diacritic:1, substituted_chars:1 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | ["PUṅzọ́s] ← ["PUŋzos] | ✗ stress, diacritic:1, substituted_chars:3, extra_chars:1 |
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
| 1 | ["PUṅyọ́s] ← ["PUŋjos] | 1: [pŭ́ṅnọs] | unrelated |
| 2 | ["PUṅ'yọ́s] ← ["PUŋ'jos] | 1: [pŭ́ṅnọs] | unrelated |
| 3 | ["PU'yos]>["PO'yọ́s] ← ["PU'jos] > ["PO'jos] | 2: [pŭ́yn̮n̮ọs] | unrelated |
| 4 | ["PO'yọ́s]>["POJOS]>["PEJOS] ← ["PO'jos] > ["POJOS] > ["PEJOS] | 1: [pŭ́ṅnọs] | unrelated |
| 5 | ["PEJOS] > ["PEos] | 1: [pŭ́ṅnọs] | unrelated |
| 6 | ["PEos] > ["PEWOS] > ["PUEOS] | 1: [pŭ́ṅnọs] | unrelated |
| 7 | ["PUEOS] > ["PUEOS] > ["PWEOZ] | 1: [pŭ́ṅnọs] | unrelated |
| 8 | ["PWEOZ] > ["PWEOZ] > ["PWA Z] > ["PWØZ] | 1: [pŭ́ṅnọs] | unrelated |
| 9 | ["PWØZ] > ["PWAZ] > ["PWAZ] > ["PWA Z] | 1: [pŭ́ṅnọs] | unrelated |
| 10 | ["PWA Z] > ["PWAEZ] | 1: [pŭ́ṅnọs] | unrelated |
| 11 | ["PWAEZ] > ["PWAEZ] > ["PWE] > ["PWE] | 1: [pŭ́ṅnọs] | unrelated |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rẹ́gem] ← [ˈreɡem] | ✗ diacritic:1 |
| 1 | [rḗge] | | not found |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | [rẹ́y] ← [ˈrej] (step 2) | ✓ wrong_date |
| 5 | [rẹ́i̯] | | not found |
| 6 | [rǫ́i̯] | | not found |
| 7 | [rúẹ̯] | | not found |
| 8 | [rwẹ́] | | not found |
| 9 | [rwę́] | | not found |
| 10 | [Rwę́] | | not found |
| 11 | [Rwá] | [Rwá] ← [ˈʁwa] (step 7) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [rẹ́yem] ← [ˈrejem] | 2: [rẹ́ge] | substituted_chars:1, extra_chars:1 |
| 3 | [áɟi] ← [ˈaɟi] | 4: [rẹ́y] | unrelated |
| 4 | [áɣi] ← [ˈɑɣi] | 4: [rẹ́y] | unrelated |
| 5 | [ágʷü] ← [ˈɑɡʷy] | 1: [rḗge] | unrelated |
| 6 | [ọ́y] ← [ˈoj] | 4: [rẹ́y] | unrelated |
| 8 | [Ruwá] ← [ʁuwa] | 11: [Rwá] | extra_chars:1 |
| 9 | [Rwuá] ← [ʁwua] | 11: [Rwá] | extra_chars:1 |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pekatos] | ✗ stress, substituted_chars:1, extra_chars:3 |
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
| 1 | [ekatos] | 1: [pẹkkā́tos] | unrelated |
| 2 | [ekatzos] | 1: [pẹkkā́tos] | unrelated |
| 3 | [eszos] | 1: [pẹkkā́tos] | unrelated |
| 4 | [estos] | 1: [pẹkkā́tos] | unrelated |
| 5 | [ests] | 14: [pẹtt͜šíẹts] | unrelated |
| 6 | [ests] | 1: [pẹkkā́tos] | unrelated |
| 7 | [pese] | 20: [pe̥šyẹ́s] | unrelated |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kī́nérm] ← [ˈkīnérm] | ✗ stress, quantity, missing_chars:1 |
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
| 1 | [kī́nęr] ← [ˈkīnɛr] | 1: [kẹ́nęrę] | substituted_chars:1, missing_chars:1 |
| 2 | [kī́n̮ęr] ← [ˈkīɲɛr]  | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [kī́n̮ęž] ← [ˈkīɲɛʒ] | 1: [kẹ́nęrę] | unrelated |
| 4 | [kī́ndžę] ← [ˈkīndʒɛ] | 1: [kẹ́nęrę] | substituted_chars:3 |
| 5 | [kī́ndę] ← [ˈkīndɛ] | 1: [kẹ́nęrę] | substituted_chars:2, missing_chars:1 |
| 6 | [kī́nda] ← [ˈkīndɑ] | 1: [kẹ́nęrę] | unrelated |
| 7 | [kę́nda] ← [ˈkɛndɑ] | 1: [kẹ́nęrę] | unrelated |
| 8 | [kandá] ← [kɑnˈdɑ] | 1: [kẹ́nęrę] | unrelated |
| 9 | [kãndá] ← [kɑ̃ndɑ] | 7: [sã́ndre̥] | stress, substituted_chars:2, missing_chars:1 |
| 10 | [kãtá] ← [kɑ̃tɑ] | 10: [sã́dR] | unrelated |
| 11 | [kãdá] ← [kɑ̃dɑ] | 10: [sã́dR] | stress, substituted_chars:2 |
| 12 | [kœ̃dá] ← [kœ̃dɑ] | 10: [sã́dR] | unrelated |
| 13 | [kãdá] ← [kɑ̃dɑ] | 10: [sã́dR] | stress, substituted_chars:2 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [melíǫrem] ← [meˈli.ɔ.rem] | ✗ stress, diacritic:1 |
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
| 1 | [melírem] ← [meˈli.rem] | 1: [melyṓre] | substituted_chars:1, extra_chars:1, missing_chars:1 |
| 2 | [meyrẹ́m] ← [meˈj.rem] | 1: [melyṓre] | unrelated |
| 3 | [mẹ́ym] ← [meˈj.m] | 9: [męyœ̣́r] | unrelated |
| 4 | [meáum] ← [meˈau.m] | 2: [mel̮ọ́re] | unrelated |
| 5 | [meœ́m] ← [meˈœ.m] | 10: [męl̮œ̣́] | unrelated |
| 6 | [meœ́] ← [meˈœ] | 10: [męl̮œ̣́] | unrelated |
| 7 | [meœ̃́] ← [meˈœ̃] | 10: [męl̮œ̣́] | unrelated |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kalídum] ← [kaˈlidum] | ✗ stress |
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
| 16 | [šọ́] | [šọ́] ← [ʃo] (step 9) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [gɕlídum] ← [gɕˈlidum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:2 |
| 2 | [gɕlẹ́dum] ← [gɕˈledum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:3 |
| 3 | [gɕęlúm] ← [gɕɛˈlum] | 1: [kálĭdŭ(m)] | unrelated |
| 4 | [kẹ́yum] ← [kˈejum] | 1: [kálĭdŭ(m)] | unrelated |
| 5 | [kę́um] ← [kˈɛum] | 1: [kálĭdŭ(m)] | unrelated |
| 6 | [kę́on] ← [kˈɛon] | 3: [káłdŭ] | unrelated |
| 7 | [káo] ← [kˈao] | 14: [šáọ] | unrelated |
| 8 | [kọ́] ← [kˈo] | 16: [šọ́] | substituted_chars:1 |
