# 02_prompt-english — dev, run 3

Model `qwen/qwen3.8-27b`, prompt `v1-en`, last run 2026-12-02T14:17:07+00:00.

Change from `01_ipa-conversion`: instructions in English instead of French

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 1/8 |
| final form correct | 2/8 |
| jury steps found, exact (recall) | 0.02 |
| model steps that are right, exact (precision) | 0.03 |
| order (words with 2+ steps found) | – |
| dates | 0.50 |
| weighted score: etymon / steps | 0.34 / 0.05 |

Errors (number of model steps with each tag): unrelated 26, substituted_chars 22, stress 14, missing_chars 11, extra_chars 6, diacritic 6, wrong_date 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✗ | 0/13 | 0/11 | – | ✗ | – | substituted_chars, unrelated, missing_chars |
| bonitate > bonté | ✗ | 0/15 | 0/4 | – | ✗ | – | unrelated, extra_chars, stress |
| pugnos > poinz | ✗ | 0/17 | 0/8 | – | ✗ | – | unrelated, extra_chars, stress |
| regem > rei | ✗ | 1/11 | 1/6 | – | ✓ | 0.00 | unrelated, substituted_chars, wrong_date |
| peccatos > pechiez | ✓ | 0/24 | 0/7 | – | ✗ | – | diacritic, missing_chars, unrelated |
| cinerem > cendre | ✗ | 0/10 | 0/7 | – | ✗ | – | unrelated, substituted_chars, missing_chars |
| meliorem > meillor | ✗ | 0/12 | 0/3 | – | ✗ | – | substituted_chars, extra_chars, missing_chars |
| calidum > chaut | ✗ | 1/16 | 1/10 | – | ✓ | 1.00 | stress, substituted_chars, diacritic |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kãtá̄re] ← [kɑ̃ˈtɑːre] | ✗ substituted_chars:1, missing_chars:1 |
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
| 1 | [tšãtá̄re] ← [tʃɑ̃ˈtɑːre] | 1: [kantáre] | substituted_chars:3 |
| 2 | [tšãtẹ́̄i] ← [tʃɑ̃ˈteːi] | 10: [tšãntẹ̄́r] | substituted_chars:1, missing_chars:1 |
| 3 | [tšãtẹ̄́] ← [tʃɑ̃t eː] | 13: [šãtẹ́] | extra_chars:1 |
| 4 | [tšãtsœ́n̮] ← [tʃɑ̃tsœɲ] | 9: [tšãntę̄́r] | unrelated |
| 5 | [tšãtsœ̣̄ní] ← [tʃɑ̃tsøːni] | 9: [tšãntę̄́r] | unrelated |
| 6 | [tšãdzœ̣́n] ← [tʃɑ̃dzø n] | 9: [tšãntę̄́r] | unrelated |
| 7 | [tšãtšœ́n] ← [tʃɑ̃tʃœn] | 9: [tšãntę̄́r] | unrelated |
| 8 | [tšãtšœ̣́] ← [tʃɑ̃tʃø] | 9: [tšãntę̄́r] | stress, substituted_chars:2, missing_chars:1 |
| 9 | [tšã́tn̮] ← [tʃɑ̃ t ɲ] | 13: [šãtẹ́] | stress, substituted_chars:1, extra_chars:1 |
| 10 | [tšã́n] ← [tʃɑ̃ n] | 9: [tšãntę̄́r] | stress, missing_chars:3 |
| 11 | [tšãtẹ́] ← [tʃɑ̃ te] | 13: [šãtẹ́] | extra_chars:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bo'ní.ta.te] | ✗ stress, extra_chars:3 |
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
| 1 | [bo'yętatẹ́] ← [bo'jɛ.ta.te] | 1: [bǫnĭtátę] | unrelated |
| 2 | [bo'ye̥itatẹ́] ← [bo'jəi.ta.te] | 1: [bǫnĭtátę] | stress, diacritic:1, substituted_chars:2, extra_chars:2 |
| 3 | [bo'yętatẹ́] ← [bo'jɛ.ta.te] | 1: [bǫnĭtátę] | unrelated |
| 4 | [bo'yęsatẹ́] ← [bo'jɛ.sa.te] | 1: [bǫnĭtátę] | unrelated |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púgno] | ✗ substituted_chars:1, missing_chars:1 |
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
| 1 | [pún̮ęn] ← [púɲɛn] | 1: [pŭ́ṅnọs] | unrelated |
| 2 | [pún̮ę] ← [púɲɛ] | 5: [pọ́yn̮s] | unrelated |
| 3 | [pún̮ę̃] ← [púɲɛ̃] | 17: [pwę̃́] | stress, substituted_chars:1, extra_chars:1 |
| 4 | [pútzę̃] ← [pútzɛ̃] | 17: [pwę̃́] | unrelated |
| 5 | [púyǫ̃] ← [pújɔ̃] | 5: [pọ́yn̮s] | unrelated |
| 6 | [púyœ̣̃] ← [pújø̃] | 5: [pọ́yn̮s] | unrelated |
| 7 | [púœ̃] | 17: [pwę̃́] | unrelated |
| 8 | [pœ̃(z)] | 17: [pwę̃́] | unrelated |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rēgę́m] ← [ɾeːˈɡɛm] | ✗ stress, diacritic:1 |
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
| 11 | [Rwá] | [Rwá] ← [ʁwa] (step 6) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [rẹ̄́m] ← [ɾeːm] | 4: [rẹ́y] | substituted_chars:1 |
| 2 | [Rẹ̄́m] ← [ʁeːm] | 4: [rẹ́y] | unrelated |
| 3 | [Rẹ̄́] ← [ʁeː] | 4: [rẹ́y] | unrelated |
| 4 | [Reí] ← [ʁeɪ] | 10: [Rwę́] | unrelated |
| 5 | [Re̥w] ← [ʁəw] | 10: [Rwę́] | unrelated |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pekkátos] ← [pekˈkatos] | ✓ |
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
| 1 | [pekkáto] ← [pekˈkato] | 1: [pẹkkā́tos] | diacritic:1, missing_chars:1 |
| 2 | [pekkát] ← [pekˈkat] | 1: [pẹkkā́tos] | diacritic:1, missing_chars:2 |
| 3 | [petšát] ← [peˈtʃat] | 16: [pẹtšíẹts] | stress, diacritic:1, substituted_chars:1, missing_chars:2 |
| 4 | [petšá] ← [peˈtʃa] | 23: [pœšẹ́(z)] | unrelated |
| 5 | [pešá] ← [peʃa] | 23: [pœšẹ́(z)] | unrelated |
| 6 | [pešá+dye̥] ← [peʃa + djə] | 2: [pẹkkā́dos] | unrelated |
| 7 | [pešyẹ́] ← [peʃje] | 20: [pe̥šyẹ́s] | diacritic:1, missing_chars:1 |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kin^e.rem] | ✗ stress, extra_chars:2 |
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
| 1 | [tsenẹ́m] ← [tseˈnem] | 3: [tsẹ́ndrę] | unrelated |
| 2 | [tse̥nám] ← [tsəˈnam] | 3: [tsẹ́ndrę] | unrelated |
| 3 | [snám] ← [sˈnam] | 10: [sã́dR] | unrelated |
| 4 | [sã́m] ← [sˈɑ̃m] | 10: [sã́dR] | substituted_chars:1, missing_chars:1 |
| 5 | [sã́n] ← [sˈɑ̃n] | 10: [sã́dR] | substituted_chars:1, missing_chars:1 |
| 6 | [zã́n] ← [zˈɑ̃n] | 10: [sã́dR] | unrelated |
| 7 | [zã́dž] ← [zˈɑ̃dʒ] | 10: [sã́dR] | substituted_chars:2 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [melíorem] ← [meˈliorem] | ✗ stress |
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
| 1 | [meyọ́reṃ] ← [meˈjoreṃ] | 2: [mel̮ọ́re] | substituted_chars:1, extra_chars:1 |
| 2 | [męyọ́r] ← [mɛjor] | 9: [męyœ̣́r] | substituted_chars:1 |
| 3 | [myǫ́r] ← [mjɔr] | 9: [męyœ̣́r] | substituted_chars:1, missing_chars:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kalídum] ← [kaˈli.dum] | ✗ stress |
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
| 16 | [šọ́] | [šọ́] ← [ʃo] (step 10) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [calíδum] ← [caˈli.ðum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:2 |
| 2 | [calíδum̥] ← [caˈli.ðum̥] | 1: [kálĭdŭ(m)] | stress, diacritic:1, substituted_chars:2 |
| 3 | [kalọ́dum] ← [kaˈlo.dum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:1 |
| 4 | [kalọ́lum] ← [kaˈlo.lum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:2 |
| 5 | [kalọ́lu] ← [kaˈlo.lu] | 2: [kál(ĭ)dŭ] | stress, substituted_chars:2 |
| 6 | [kalọ́lo] ← [kaˈlo.lo] | 2: [kál(ĭ)dŭ] | stress, substituted_chars:3 |
| 7 | [kat͜šú] ← [kaˈt͡ʃu] | 3: [káłdŭ] | stress, substituted_chars:2 |
| 8 | [kašú] ← [kaˈʃu] | 3: [káłdŭ] | stress, substituted_chars:1, missing_chars:1 |
| 9 | [kǫ́š] ← [kɔʃ] | 14: [šáọ] | unrelated |
