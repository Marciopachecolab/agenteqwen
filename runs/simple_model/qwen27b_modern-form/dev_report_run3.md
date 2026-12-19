# 03_modern-form — dev, run 3

Model `qwen/qwen3.8-27b`, prompt `v2`, last run 2026-12-02T16:09:25+00:00.

Change from `01_ipa-conversion`: the modern French word is added to the prompt (prompt v2), e.g. regem > rei (français moderne : roi)

## Summary

| | |
|---|---|
| words scored | 7/8 |
| Latin form correct | 1/7 |
| final form correct | 2/7 |
| jury steps found, exact (recall) | 0.03 |
| model steps that are right, exact (precision) | 0.03 |
| order (words with 2+ steps found) | – |
| dates | 0.00 |
| weighted score: etymon / steps | 0.37 / 0.06 |

Errors (number of model steps with each tag): unrelated 28, missing_chars 16, substituted_chars 16, diacritic 15, stress 12, wrong_date 2, extra_chars 2

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 1/13 | 1/11 | – | ✓ | 0.00 | stress, missing_chars, unrelated |
| bonitate > bonté | ✗ | 0/15 | 0/11 | – | ✗ | – | diacritic, unrelated, missing_chars |
| pugnos > poinz | ✗ | 0/17 | 0/6 | – | ✗ | – | unrelated, diacritic, stress |
| regem > rei | ✗ | 0/11 | 0/14 | – | ✗ | – | unrelated, substituted_chars, diacritic |
| cinerem > cendre | ✗ | 1/10 | 1/10 | – | ✓ | 0.00 | unrelated, substituted_chars, missing_chars |
| meliorem > meillor | ✗ | 0/12 | 0/4 | – | ✗ | – | substituted_chars, diacritic, missing_chars |
| calidum > chaut | ✗ | 0/16 | 0/7 | – | ✗ | – | unrelated, missing_chars, stress |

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
| 13 | [šãtẹ́] | [šãtẹ́] ← [ʃɑ̃te] (step 11) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kántre] ← [ˈkantre] | 1: [kantáre] | stress, missing_chars:1 |
| 2 | [kányre] ← [ˈkanjre] | 1: [kantáre] | stress, substituted_chars:1, missing_chars:1 |
| 3 | [kán̮e] ← [ˈkaɲe] | 1: [kantáre] | unrelated |
| 4 | [šán̮e] ← [ˈʃaɲe] | 13: [šãtẹ́] | unrelated |
| 5 | [šã́n̮e] ← [ˈʃãɲe] | 13: [šãtẹ́] | stress, diacritic:1, substituted_chars:1 |
| 6 | [šã́e] ← [ˈʃãe] | 13: [šãtẹ́] | stress, diacritic:1, missing_chars:1 |
| 7 | [šã́] ← [ˈʃã] | 13: [šãtẹ́] | stress, missing_chars:2 |
| 8 | [ã] | 13: [šãtẹ́] | unrelated |
| 9 | [šã́] ← [ˈʃã] | 13: [šãtẹ́] | stress, missing_chars:2 |
| 10 | [šã́t] ← [ʃɑ̃t] | 13: [šãtẹ́] | stress, missing_chars:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bonítate] ← [boˈni.ta.te] | ✗ stress |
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
| 1 | [bonẹ́tate] ← [boˈne.ta.te] | 2: [bǫnẹtā́tę] | stress, diacritic:2 |
| 2 | [bontę́] ← [boˈn.tɛ] | 11: [bọntę̄́] | diacritic:1 |
| 3 | [boltę́] ← [boˈl.tɛ] | 11: [bọntę̄́] | diacritic:1, substituted_chars:1 |
| 4 | [bolí] ← [boˈl.i] | 15: [bǫ̃tẹ́] | unrelated |
| 5 | [boní] ← [boˈn.i] | 11: [bọntę̄́] | unrelated |
| 6 | [bonę́] ← [boˈn.ɛ] | 11: [bọntę̄́] | diacritic:1, missing_chars:1 |
| 7 | [bǫnę́] ← [bɔˈn.ɛ] | 11: [bọntę̄́] | diacritic:1, missing_chars:1 |
| 8 | [bǫ́n] ← [bɔn] | 11: [bọntę̄́] | unrelated |
| 9 | [bǫnáte] ← [bɔˈn.a.te] | 3: [bǫntā́tę] | diacritic:1, missing_chars:1 |
| 10 | [bǫǫ́te] ← [bɔˈɔ.te] | 11: [bọntę̄́] | unrelated |
| 11 | [bǫtẹ́] ← [bɔ.te] | 15: [bǫ̃tẹ́] | diacritic:1 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [pugnǫ́s] ← [puɡˈnɔs] | ✗ stress, diacritic:1, substituted_chars:1 |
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
| 1 | [pun̮ús] ← [puɲus] | 1: [pŭ́ṅnọs] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 2 | [šušin̮ú] ← [ʃuʃiɲu] | 1: [pŭ́ṅnọs] | unrelated |
| 3 | [šun̮ú] ← [ʃuɲu] | 5: [pọ́yn̮s] | unrelated |
| 4 | [šūn̮ú] ← [ʃuːɲu] | 5: [pọ́yn̮s] | unrelated |
| 5 | [šūn̮ús] ← [ʃuːɲus] | 1: [pŭ́ṅnọs] | unrelated |
| 6 | [šūn̮ú] ← [ʃuːɲu] | 5: [pọ́yn̮s] | unrelated |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rę́gęm] ← [ˈrɛɡɛm] | ✗ diacritic:2 |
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
| 1 | [rę́gę] ← [ˈrɛɡɛ] | 1: [rḗge] | diacritic:2 |
| 2 | [rę́ge] ← [ˈrɛɡe] | 1: [rḗge] | diacritic:1 |
| 3 | [rę́dže] ← [ˈrɛdʒe] | 1: [rḗge] | unrelated |
| 4 | [rę́dž] ← [ˈrɛdʒ] | 1: [rḗge] | unrelated |
| 5 | [rę́ž] ← [ˈrɛʒ] | 4: [rẹ́y] | unrelated |
| 6 | [rę́y] ← [ˈrɛj] | 4: [rẹ́y] | diacritic:1 |
| 7 | [rę́w] ← [ˈrɛw] | 4: [rẹ́y] | unrelated |
| 8 | [rẹ́u] ← [ˈreʊ] | 4: [rẹ́y] | substituted_chars:1 |
| 9 | [rẹ́w] ← [ˈrew] | 4: [rẹ́y] | substituted_chars:1 |
| 10 | [rę́w] ← [ˈrɛw] | 4: [rẹ́y] | unrelated |
| 11 | [rẹ́w] ← [ˈrew] | 4: [rẹ́y] | substituted_chars:1 |
| 12 | [rę́w] ← [ˈrɛw] | 4: [rẹ́y] | unrelated |
| 13 | [rwá] ← [ˈɾwa] | 8: [rwẹ́] | substituted_chars:1 |
| 14 | [wá] ← [ˈwa] | 11: [Rwá] | missing_chars:1 |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kíneręm] ← [ˈkine‿rɛm] | ✗ diacritic:1 |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | | not found |
| 3 | [tsẹ́ndrę] | | not found |
| 4 | [tsẹ́ndre̥] | | not found |
| 5 | [tsẹ̃́ndre̥] | | not found |
| 6 | [tsã́ndre̥] | | not found |
| 7 | [sã́ndre̥] | | not found |
| 8 | [sã́ndrœ] | | not found |
| 9 | [sã́drœ] | | not found |
| 10 | [sã́dR] | [sã́dR] ← [sɑ̃dʁ] (step 10) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [tšíneręm] ← [ˈtʃine‿rɛm] | 3: [tsẹ́ndrę] | diacritic:1, substituted_chars:2, extra_chars:1 |
| 2 | [tšnẹ́ręm] ← [ˈtʃne‿rɛm] | 1: [kẹ́nęrę] | unrelated |
| 3 | [tsrę́m] ← [ˈtsrɛm] | 3: [tsẹ́ndrę] | unrelated |
| 4 | [zrę́m] ← [ˈzrɛm] | 10: [sã́dR] | unrelated |
| 5 | [zę́m] ← [ˈzɛm] | 10: [sã́dR] | unrelated |
| 6 | [zę́] ← [ˈzɛ] | 10: [sã́dR] | unrelated |
| 7 | [zę̃́dR] ← [zɛ̃dʁ] | 10: [sã́dR] | substituted_chars:2 |
| 8 | [sę̃́R] ← [sɛ̃ʁ] | 10: [sã́dR] | stress, substituted_chars:1, missing_chars:1 |
| 9 | [sã́R] ← [sɑ̃ʁ] | 10: [sã́dR] | missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [męlíoęm] ← [mɛˈli.o.ɛm] | ✗ stress, diacritic:2, missing_chars:1 |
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
| 1 | [męlíęr] ← [mɛˈli.ɛr] | 7: [męl̮œ̣́ur] | diacritic:1, substituted_chars:2 |
| 2 | [męwíęr] ← [mɛˈwi.ɛr] | 7: [męl̮œ̣́ur] | substituted_chars:3 |
| 3 | [męǘr] ← [mɛˈy.r] | 8: [męl̮œ̣́r] | substituted_chars:1, missing_chars:1 |
| 4 | [mœ́r] ← [mœˈr] | 8: [męl̮œ̣́r] | unrelated |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kęlidúm] ← [kɛ.li.dum] | ✗ stress, substituted_chars:1 |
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
| 1 | [kęlíd] ← [kɛ.li.d] | 2: [kál(ĭ)dŭ] | stress, substituted_chars:1, missing_chars:1 |
| 2 | [keaylíd] ← [ke.aj.li.d] | 2: [kál(ĭ)dŭ] | stress, extra_chars:2, missing_chars:1 |
| 3 | [ke.li.d] | 2: [kál(ĭ)dŭ] | unrelated |
| 4 | [kẹ́ge̥ž] ← [ke.ɡəʒ] | 3: [káłdŭ] | unrelated |
| 5 | [kežẹ́] ← [ke.ʒe] | 3: [káłdŭ] | unrelated |
| 6 | [žẹ́] ← [ʒe] | 16: [šọ́] | unrelated |
| 7 | [žọ́] ← [ʒo] | 16: [šọ́] | substituted_chars:1 |
