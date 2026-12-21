# 01_ipa-conversion — dev

Model `qwen/qwen3.8-27b`, prompt `v1`, last run 2026-12-02T13:57:32+00:00.

Change from `baselines/qwen`: same answers as the baseline (no new API call), with IPA symbols converted to Bourciez notation

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 1/8 |
| final form correct | 6/8 |
| jury steps found, exact (recall) | 0.07 |
| model steps that are right, exact (precision) | 0.12 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.33 |
| weighted score: etymon / steps | 0.29 / 0.19 |

Errors (number of model steps with each tag): unrelated 23, substituted_chars 20, stress 17, missing_chars 16, diacritic 10, extra_chars 5, wrong_date 4

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✗ | 1/13 | 1/10 | – | ✓ | 1.00 | unrelated, missing_chars, stress |
| bonitate > bonté | ✗ | 1/15 | 1/7 | – | ✓ | 0.00 | diacritic, stress, substituted_chars |
| pugnos > poinz | ✗ | 1/17 | 1/9 | – | ✓ | 0.00 | unrelated, missing_chars, stress |
| regem > rei | ✗ | 2/11 | 2/7 | 1.00 | ✓ | 1.00 | substituted_chars, missing_chars, unrelated |
| peccatos > pechiez | ✓ | 0/24 | 0/5 | – | ✗ | – | substituted_chars, diacritic, missing_chars |
| cinerem > cendre | ✗ | 1/10 | 1/6 | – | ✓ | 0.00 | extra_chars, stress, substituted_chars |
| meliorem > meillor | ✗ | 0/12 | 0/9 | – | ✗ | – | stress, substituted_chars, missing_chars |
| calidum > chaut | ✗ | 1/16 | 1/7 | – | ✓ | 0.00 | unrelated, stress, substituted_chars |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kántaRe] ← [ˈkantaʀe] | ✗ stress, substituted_chars:1 |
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
| 13 | [šãtẹ́] | [šãtẹ́] ← [ʃɑ̃te] (step 10) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kántar] ← [ˈkantar] | 1: [kantáre] | stress, missing_chars:1 |
| 2 | [knár] ← [ˈknar] | 1: [kantáre] | missing_chars:3 |
| 3 | [ánr] ← [ˈanr] | 1: [kantáre] | unrelated |
| 4 | [kǫ́ṅr] ← [ˈkɔŋr] | 13: [šãtẹ́] | unrelated |
| 5 | [kọ̃́r] ← [ˈkõr] | 13: [šãtẹ́] | unrelated |
| 6 | [t͜šọ̃́r] ← [ˈʧõr] | 13: [šãtẹ́] | unrelated |
| 7 | [šọ̃́r] ← [ˈʃõr] | 13: [šãtẹ́] | unrelated |
| 8 | [šǫ̃́r] ← [ˈʃɔ̃r] | 13: [šãtẹ́] | unrelated |
| 9 | [šã́] ← [ˈʃɑ̃] | 13: [šãtẹ́] | stress, missing_chars:2 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bonítate] ← [boˈnitate] | ✗ stress |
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
| 1 | [bonę́tate] ← [boˈnɛtate] | 1: [bǫnĭtátę] | stress, diacritic:2, substituted_chars:1 |
| 2 | [bonę́te] ← [boˈnɛte] | 11: [bọntę̄́] | stress, diacritic:2, extra_chars:1 |
| 3 | [bonę́t] ← [boˈnɛt] | 9: [bọntę̄́δ] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 4 | [boǫ́t] ← [boˈɔt] | 11: [bọntę̄́] | unrelated |
| 5 | [brǫ́t] ← [brɔt] | 11: [bọntę̄́] | unrelated |
| 6 | [bǫ̃́] ← [bɔ̃] | 15: [bǫ̃tẹ́] | stress, missing_chars:2 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [pgnǫ́s] ← [ˈpgnɔs] | ✗ stress, diacritic:1, substituted_chars:1, missing_chars:1 |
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
| 17 | [pwę̃́] | [pwę̃́] ← [pwɛ̃] (step 9) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [pgnwǫ́s] ← [ˈpgnwɔs] | 1: [pŭ́ṅnọs] | unrelated |
| 2 | [pgnás] ← [ˈpgnas] | 1: [pŭ́ṅnọs] | stress, substituted_chars:2, missing_chars:1 |
| 3 | [prü̯ás] ← [ˈpɾɥas] | 5: [pọ́yn̮s] | unrelated |
| 4 | [pü̯ás] ← [ˈpɥas] | 5: [pọ́yn̮s] | unrelated |
| 5 | [pü̯ás̄] ← [ˈpɥas̄] | 5: [pọ́yn̮s] | unrelated |
| 6 | [pü̯á̄n] ← [ˈpɥaːn] | 14: [pwẹ̃́ns] | unrelated |
| 7 | [pü̯ę́n] ← [ˈpɥɛn] | 14: [pwẹ̃́ns] | unrelated |
| 8 | [pwę́n] ← [pwɛn] | 14: [pwẹ̃́ns] | diacritic:1, missing_chars:1 |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rẹ́̄gēm] ← [ˈreːɡeːm] | ✗ diacritic:1 |
| 1 | [rḗge] | | not found |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | [rẹ́y] ← [ˈrej] (step 2) | ✓ |
| 5 | [rẹ́i̯] | | not found |
| 6 | [rǫ́i̯] | | not found |
| 7 | [rúẹ̯] | | not found |
| 8 | [rwẹ́] | | not found |
| 9 | [rwę́] | | not found |
| 10 | [Rwę́] | | not found |
| 11 | [Rwá] | [Rwá] ← [ʁwa] (step 7) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [rẹ́̄m] ← [ˈreːm] | 4: [rẹ́y] | substituted_chars:1 |
| 3 | [rẹ́] ← [ˈre] | 4: [rẹ́y] | missing_chars:1 |
| 4 | [rẹ́w] ← [ˈrew] | 4: [rẹ́y] | substituted_chars:1 |
| 5 | [rẹ́i] ← [ˈrei] | 4: [rẹ́y] | substituted_chars:1 |
| 6 | [Rọ́y] ← [ʁoj] | 4: [rẹ́y] | unrelated |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pekkátos] | ✓ |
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
| 1 | [pet͜šátos] ← [peʧátos] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:2 |
| 2 | [pešiátis] ← [peʃiátis] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:3 |
| 3 | [pe̥šié] ← [pəʃié] | 20: [pe̥šyẹ́s] | stress, substituted_chars:2, missing_chars:1 |
| 4 | [pešié] ← [peʃié] | 23: [pœšẹ́(z)] | unrelated |
| 5 | [pešiẹ́] ← [peʃie] | 20: [pe̥šyẹ́s] | diacritic:1, substituted_chars:1, missing_chars:1 |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kinę́ręm] ← [kiˈnɛrɛm] | ✗ stress, diacritic:2 |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | | not found |
| 3 | [tsẹ́ndrę] | | not found |
| 4 | [tsẹ́ndre̥] | | not found |
| 5 | [tsẹ̃́ndre̥] | | not found |
| 6 | [tsã́ndre̥] | | not found |
| 7 | [sã́ndre̥] | | not found |
| 8 | [sã́ndrœ] | | not found |
| 9 | [sã́drœ] | | not found |
| 10 | [sã́dR] | [sã́dR] ← [sɑ̃ˈdʁ] (step 6) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [tsinę́ręm] ← [tsiˈnɛrɛm] | 3: [tsẹ́ndrę] | stress, substituted_chars:2, extra_chars:1 |
| 2 | [tsnę́ręm] ← [tsˈnɛrɛm] | 1: [kẹ́nęrę] | stress, substituted_chars:2, extra_chars:1 |
| 3 | [snę́ręm] ← [sˈnɛrɛm] | 1: [kẹ́nęrę] | stress, substituted_chars:1, extra_chars:1, missing_chars:1 |
| 4 | [sę̃́ręm] ← [sˈɛ̃rɛm] | 9: [sã́drœ] | unrelated |
| 5 | [sę̃́r] ← [sˈɛ̃r] | 9: [sã́drœ] | unrelated |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [męlíǫręm] ← [mɛlˈiɔrɛm] | ✗ stress, diacritic:3 |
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
| 1 | [męlíǫrm] ← [mɛlˈiɔrm] | 1: [melyṓre] | unrelated |
| 2 | [męliǫ́r] ← [mɛliˈɔr] | 7: [męl̮œ̣́ur] | stress, diacritic:1, substituted_chars:2 |
| 3 | [męl̮iǫ́r] ← [mɛlʲiˈɔr] | 7: [męl̮œ̣́ur] | stress, substituted_chars:2 |
| 4 | [męlyú̄r] ← [mɛljˈuːr] | 7: [męl̮œ̣́ur] | stress, diacritic:1, substituted_chars:1 |
| 5 | [męú̄r] ← [mɛˈuːr] | 7: [męl̮œ̣́ur] | stress, missing_chars:2 |
| 6 | [meœ̣́̄r] ← [meˈøːr] | 8: [męl̮œ̣́r] | substituted_chars:1, missing_chars:1 |
| 7 | [męœ́̄r] ← [mɛˈœːr] | 8: [męl̮œ̣́r] | diacritic:1, missing_chars:1 |
| 8 | [męœ̣́̄r] ← [mɛˈøːr] | 8: [męl̮œ̣́r] | missing_chars:1 |
| 9 | [mœ̣œ́R] ← [møˈœʁ] | 10: [męl̮œ̣́] | unrelated |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kalílidum] ← [ka.ˈlili.dum] | ✗ stress, extra_chars:2 |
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
| 16 | [šọ́] | [šọ́] ← [ʃo] (step 7) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kašilív] ← [ka.ʃi.liv] | 1: [kálĭdŭ(m)] | unrelated |
| 2 | [kašišús] ← [ka.ʃi.ʃus] | 1: [kálĭdŭ(m)] | stress, substituted_chars:3 |
| 3 | [kaší] ← [ka.ʃi] | 2: [kál(ĭ)dŭ] | stress, substituted_chars:1, missing_chars:2 |
| 4 | [kašẹ́y] ← [ka.ʃej] | 3: [káłdŭ] | unrelated |
| 5 | [kašọ́y] ← [ka.ʃoj] | 3: [káłdŭ] | unrelated |
| 6 | [kašọ́] ← [ka.ʃo] | 14: [šáọ] | stress, substituted_chars:1, extra_chars:1 |
