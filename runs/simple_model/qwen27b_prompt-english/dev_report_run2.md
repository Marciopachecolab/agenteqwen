# 02_prompt-english — dev, run 2

Model `qwen/qwen3.8-27b`, prompt `v1-en`, last run 2026-12-02T13:58:01+00:00.

Change from `01_ipa-conversion`: instructions in English instead of French

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 1/8 |
| final form correct | 4/8 |
| jury steps found, exact (recall) | 0.04 |
| model steps that are right, exact (precision) | 0.08 |
| order (words with 2+ steps found) | – |
| dates | 0.25 |
| weighted score: etymon / steps | 0.31 / 0.10 |

Errors (number of model steps with each tag): unrelated 23, missing_chars 22, substituted_chars 19, stress 15, diacritic 12, extra_chars 5, wrong_date 3, tie_bar 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 1/13 | 1/8 | – | ✓ | 0.00 | missing_chars, substituted_chars, unrelated |
| bonitate > bonté | ✗ | 1/15 | 1/7 | – | ✓ | 1.00 | diacritic, missing_chars, stress |
| pugnos > poinz | ✗ | 0/17 | 0/9 | – | ✗ | – | unrelated, stress, missing_chars |
| regem > rei | ✗ | 1/11 | 1/5 | – | ✓ | 0.00 | unrelated, substituted_chars, wrong_date |
| peccatos > pechiez | ✗ | 0/24 | 0/5 | – | ✗ | – | missing_chars, substituted_chars, diacritic |
| cinerem > cendre | ✗ | 0/10 | 0/10 | – | ✗ | – | unrelated, missing_chars, substituted_chars |
| meliorem > meillor | ✗ | 0/12 | 0/9 | – | ✗ | – | missing_chars, substituted_chars, stress |
| calidum > chaut | ✗ | 1/16 | 1/5 | – | ✓ | 0.00 | stress, substituted_chars, extra_chars |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantáre] ← [kanˈtare] | ✓ |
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
| 13 | [šãtẹ́] | [šãtẹ́] ← [ʃɑ̃.te] (step 8) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kantár] ← [kanˈtar] | 1: [kantáre] | missing_chars:1 |
| 2 | [kantšár] ← [kanˈtʃar] | 1: [kantáre] | extra_chars:1, missing_chars:1 |
| 3 | [kanšár] ← [kanˈʃar] | 1: [kantáre] | substituted_chars:1, missing_chars:1 |
| 4 | [kãšár] ← [kãˈʃar] | 1: [kantáre] | unrelated |
| 5 | [kãšá] ← [kãˈʃa] | 13: [šãtẹ́] | unrelated |
| 6 | [kãšẹ́] ← [kãˈʃe] | 13: [šãtẹ́] | substituted_chars:2 |
| 7 | [šãšę́] ← [ʃɑ̃ˈʃɛ] | 13: [šãtẹ́] | diacritic:1, substituted_chars:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bǫnitáte] ← [bɔ.niˈta.te] | ✗ diacritic:1 |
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
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ́] ← [bɔ̃.te] (step 7) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bǫnitáte] ← [bɔ.niˈta.te] | 1: [bǫnĭtátę] | diacritic:1 |
| 2 | [bǫne̥tá] ← [bɔ.nə.ta] | 1: [bǫnĭtátę] | substituted_chars:1, missing_chars:2 |
| 3 | [bǫ́ne̥] ← [bɔ.nə] | 11: [bọntę̄́] | unrelated |
| 4 | [bǫ̃́ne̥] ← [bɔ̃.nə] | 14: [bǫ̃ntẹ̄́] | stress, diacritic:1, missing_chars:1 |
| 5 | [bǫ̃́e̥] ← [bɔ̃.ə] | 15: [bǫ̃tẹ́] | stress, diacritic:1, missing_chars:1 |
| 6 | [bǫ̃́te̥] ← [bɔ̃.tə] | 15: [bǫ̃tẹ́] | stress, diacritic:1 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [pʋgnús] ← [pʋɡ.nus] | ✗ stress, substituted_chars:3 |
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
| 1 | [pʋgnọ́s] ← [pʋɡ.nos] | 1: [pŭ́ṅnọs] | stress, substituted_chars:2 |
| 2 | [punọ́s] ← [pʊn.os] | 1: [pŭ́ṅnọs] | stress, missing_chars:1 |
| 3 | [puǫ́s] ← [pʊ.ɔs] | 1: [pŭ́ṅnọs] | stress, diacritic:1, missing_chars:2 |
| 4 | [púz] ← [pʊ.z] | 17: [pwę̃́] | unrelated |
| 5 | [pú] ← [pʊ] | 17: [pwę̃́] | unrelated |
| 6 | [po] | 17: [pwę̃́] | unrelated |
| 7 | [poí] ← [poɪ] | 17: [pwę̃́] | unrelated |
| 8 | [p̮oí] ← [pʲoɪ] | 17: [pwę̃́] | unrelated |
| 9 | [pę̃́] ← [pɛ̃] | 17: [pwę̃́] | missing_chars:1 |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [Regẹ́m] ← [ʁeˈɡem] | ✗ stress, diacritic:1, substituted_chars:1 |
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
| 11 | [Rwá] | [Rwá] ← [ʁwa] (step 5) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [Reyẹ́m] ← [ʁejem] | 1: [rḗge] | unrelated |
| 2 | [Rwyẹ́m] ← [ʁwjem] | 8: [rwẹ́] | unrelated |
| 3 | [Rwɟẹ́m] ← [ʁwɟem] | 8: [rwẹ́] | unrelated |
| 4 | [Rwǫ́] ← [ʁwɔ] | 10: [Rwę́] | substituted_chars:1 |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pék̄atũs] ← [pékːatũs] | ✗ stress, substituted_chars:1, missing_chars:1 |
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
| 1 | [pék̄ats] ← [pékːats] | 1: [pẹkkā́tos] | stress, substituted_chars:1, missing_chars:2 |
| 2 | [pękkœ̣́ts] ← [pɛkkøts] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [pękœ̣́] ← [pɛkø] | 23: [pœšẹ́(z)] | unrelated |
| 4 | [pęšœ̣́] ← [pɛʃø] | 23: [pœšẹ́(z)] | unrelated |
| 5 | [pęšiẹ́] ← [pɛʃie] | 20: [pe̥šyẹ́s] | diacritic:1, substituted_chars:1, missing_chars:1 |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kinęrẹ́m] ← [kɪnɛrem] | ✗ stress, diacritic:2 |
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
| 1 | [kinẹ́r] ← [kɪner] | 1: [kẹ́nęrę] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 2 | [kÃ] | 10: [sã́dR] | unrelated |
| 3 | [kr] | 1: [kẹ́nęrę] | unrelated |
| 4 | [sr] | 9: [sã́drœ] | unrelated |
| 5 | [sr̥] | 10: [sã́dR] | unrelated |
| 6 | [sær] | 9: [sã́drœ] | unrelated |
| 7 | [ær] | 9: [sã́drœ] | unrelated |
| 8 | [ę́] ← [ɛ] | 10: [sã́dR] | unrelated |
| 9 | [sę̃́dr] ← [sɛ̃dr] | 9: [sã́drœ] | substituted_chars:1, missing_chars:1 |
| 10 | [sã́dr] ← [sɑ̃dr] | 9: [sã́drœ] | missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [melíoręm] ← [meˈliorɛm] | ✗ stress, diacritic:1 |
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
| 1 | [meyorę́m] ← [mejorɛm] | 1: [melyṓre] | stress, substituted_chars:1, extra_chars:1, missing_chars:1 |
| 2 | [myorę́] ← [mjorɛ] | 1: [melyṓre] | stress, diacritic:1, missing_chars:2 |
| 3 | [myọ́re̥] ← [mjorə] | 2: [mel̮ọ́re] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 4 | [myǫ́re̥] ← [mjɔrə] | 9: [męyœ̣́r] | unrelated |
| 5 | [myǫ́r] ← [mjɔr] | 9: [męyœ̣́r] | substituted_chars:1, missing_chars:1 |
| 6 | [mǫ́r] ← [mɔr] | 8: [męl̮œ̣́r] | unrelated |
| 7 | [mǫír] ← [mɔir] | 8: [męl̮œ̣́r] | unrelated |
| 8 | [mę́r] ← [mɛr] | 8: [męl̮œ̣́r] | stress, missing_chars:2 |
| 9 | [meyǫ́r] ← [mejɔr] | 9: [męyœ̣́r] | diacritic:1, substituted_chars:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kʼálidum] ← [kʼá.lɪ.dum] | ✗ extra_chars:1 |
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
| 16 | [šọ́] | [šọ́] ← [ʃo] (step 5) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kʼa.ldum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:2, extra_chars:1 |
| 2 | [tšaldúm] ← [tʃa.ldum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:1, extra_chars:1, missing_chars:1 |
| 3 | [tšawdúm] ← [tʃaw.dum] | 6: [t͜šáłdŭ] | stress, tie_bar, substituted_chars:1, extra_chars:1 |
| 4 | [šawdúm] ← [ʃaw.dum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:2, missing_chars:1 |
