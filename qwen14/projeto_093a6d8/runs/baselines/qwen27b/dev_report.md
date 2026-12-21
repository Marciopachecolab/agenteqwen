# qwen — dev

Model `qwen/qwen3.8-27b`, prompt `v1`, last run 2026-12-02T13:34:20+00:00.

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
| weighted score: etymon / steps | 0.12 / 0.00 |

Errors (number of model steps with each tag): ipa_symbol 53, unrelated 39, stress 20, substituted_chars 18, missing_chars 12, diacritic 5, extra_chars 2

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✗ | 0/13 | 0/10 | – | ✗ | – | ipa_symbol, unrelated, stress |
| bonitate > bonté | ✗ | 0/15 | 0/7 | – | ✗ | – | ipa_symbol, unrelated, stress |
| pugnos > poinz | ✗ | 0/17 | 0/9 | – | ✗ | – | ipa_symbol, unrelated, stress |
| regem > rei | ✗ | 0/11 | 0/7 | – | ✗ | – | stress, ipa_symbol, substituted_chars |
| peccatos > pechiez | ✓ | 0/24 | 0/5 | – | ✗ | – | ipa_symbol, unrelated, substituted_chars |
| cinerem > cendre | ✗ | 0/10 | 0/7 | – | ✗ | – | ipa_symbol, unrelated, stress |
| meliorem > meillor | ✗ | 0/12 | 0/9 | – | ✗ | – | ipa_symbol, unrelated, stress |
| calidum > chaut | ✗ | 0/16 | 0/7 | – | ✗ | – | unrelated, ipa_symbol |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [ˈkantaʀe] | ✗ ipa_symbol:ˈ, stress, substituted_chars:1 |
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
| 1 | [ˈkantar] | 1: [kantáre] | ipa_symbol:ˈ, stress, missing_chars:1 |
| 2 | [ˈknar] | 1: [kantáre] | ipa_symbol:ˈ, stress, missing_chars:3 |
| 3 | [ˈanr] | 1: [kantáre] | ipa_symbol:ˈ, unrelated |
| 4 | [ˈkɔŋr] | 13: [šãtẹ́] | ipa_symbol:ŋ, ipa_symbol:ˈ, unrelated |
| 5 | [ˈkõr] | 13: [šãtẹ́] | ipa_symbol:ˈ, unrelated |
| 6 | [ˈʧõr] | 13: [šãtẹ́] | ipa_symbol:ˈ, unrelated |
| 7 | [ˈʃõr] | 13: [šãtẹ́] | ipa_symbol:ˈ, ipa_symbol:ʃ, unrelated |
| 8 | [ˈʃɔ̃r] | 13: [šãtẹ́] | ipa_symbol:ˈ, ipa_symbol:ʃ, unrelated |
| 9 | [ˈʃɑ̃] | 13: [šãtẹ́] | ipa_symbol:ˈ, ipa_symbol:ʃ, unrelated |
| 10 | [ʃɑ̃te] | 13: [šãtẹ́] | ipa_symbol:ʃ, unrelated |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [boˈnitate] | ✗ ipa_symbol:ˈ, stress |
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
| 1 | [boˈnɛtate] | 1: [bǫnĭtátę] | ipa_symbol:ˈ, stress, diacritic:2, substituted_chars:1 |
| 2 | [boˈnɛte] | 11: [bọntę̄́] | ipa_symbol:ˈ, stress, diacritic:2, extra_chars:1 |
| 3 | [boˈnɛt] | 11: [bọntę̄́] | ipa_symbol:ˈ, unrelated |
| 4 | [boˈɔt] | 11: [bọntę̄́] | ipa_symbol:ˈ, unrelated |
| 5 | [brɔt] | 11: [bọntę̄́] | unrelated |
| 6 | [bɔ̃] | 15: [bǫ̃tẹ́] | unrelated |
| 7 | [bɔ̃te] | 15: [bǫ̃tẹ́] | stress, diacritic:1, substituted_chars:1 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [ˈpgnɔs] | ✗ ipa_symbol:ˈ, stress, substituted_chars:2, missing_chars:1 |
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
| 1 | [ˈpgnwɔs] | 1: [pŭ́ṅnọs] | ipa_symbol:ˈ, unrelated |
| 2 | [ˈpgnas] | 1: [pŭ́ṅnọs] | ipa_symbol:ˈ, stress, substituted_chars:2, missing_chars:1 |
| 3 | [ˈpɾɥas] | 5: [pọ́yn̮s] | ipa_symbol:ˈ, unrelated |
| 4 | [ˈpɥas] | 5: [pọ́yn̮s] | ipa_symbol:ˈ, unrelated |
| 5 | [ˈpɥas̄] | 5: [pọ́yn̮s] | ipa_symbol:ˈ, unrelated |
| 6 | [ˈpɥaːn] | 14: [pwẹ̃́ns] | ipa_symbol:ˈ, ipa_symbol:ː, unrelated |
| 7 | [ˈpɥɛn] | 14: [pwẹ̃́ns] | ipa_symbol:ˈ, unrelated |
| 8 | [pwɛn] | 14: [pwẹ̃́ns] | stress, substituted_chars:1, missing_chars:1 |
| 9 | [pwɛ̃] | 17: [pwę̃́] | stress, substituted_chars:1 |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [ˈreːɡeːm] | ✗ ipa_symbol:ˈ, ipa_symbol:ː, stress, substituted_chars:1 |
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
| 1 | [ˈreːm] | 1: [rḗge] | ipa_symbol:ˈ, ipa_symbol:ː, stress, substituted_chars:1, missing_chars:1 |
| 2 | [ˈrej] | 1: [rḗge] | ipa_symbol:j, ipa_symbol:ˈ, stress, substituted_chars:1, missing_chars:1 |
| 3 | [ˈre] | 1: [rḗge] | ipa_symbol:ˈ, stress, missing_chars:2 |
| 4 | [ˈrew] | 1: [rḗge] | ipa_symbol:ˈ, stress, substituted_chars:1, missing_chars:1 |
| 5 | [ˈrei] | 1: [rḗge] | ipa_symbol:ˈ, stress, substituted_chars:1, missing_chars:1 |
| 6 | [ʁoj] | 4: [rẹ́y] | ipa_symbol:j, unrelated |
| 7 | [ʁwa] | 11: [Rwá] | stress, substituted_chars:1 |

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
| 1 | [peʧátos] | 1: [pẹkkā́tos] | substituted_chars:2, missing_chars:1 |
| 2 | [peʃiátis] | 1: [pẹkkā́tos] | ipa_symbol:ʃ, diacritic:1, substituted_chars:3 |
| 3 | [pəʃié] | 23: [pœšẹ́(z)] | ipa_symbol:ə, ipa_symbol:ʃ, unrelated |
| 4 | [peʃié] | 23: [pœšẹ́(z)] | ipa_symbol:ʃ, unrelated |
| 5 | [peʃie] | 23: [pœšẹ́(z)] | ipa_symbol:ʃ, unrelated |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kiˈnɛrɛm] | ✗ ipa_symbol:ˈ, stress, substituted_chars:2 |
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
| 1 | [tsiˈnɛrɛm] | 3: [tsẹ́ndrę] | ipa_symbol:ˈ, stress, substituted_chars:3, extra_chars:1 |
| 2 | [tsˈnɛrɛm] | 3: [tsẹ́ndrę] | ipa_symbol:ˈ, unrelated |
| 3 | [sˈnɛrɛm] | 7: [sã́ndre̥] | ipa_symbol:ˈ, unrelated |
| 4 | [sˈɛ̃rɛm] | 9: [sã́drœ] | ipa_symbol:ˈ, unrelated |
| 5 | [sˈɛ̃r] | 9: [sã́drœ] | ipa_symbol:ˈ, unrelated |
| 6 | [sɑ̃ˈdʁ] | 10: [sã́dR] | ipa_symbol:ˈ, stress, substituted_chars:2 |
| 7 | [sɑ̃dʁ] | 10: [sã́dR] | stress, substituted_chars:2 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mɛlˈiɔrɛm] | ✗ ipa_symbol:ˈ, stress, substituted_chars:3 |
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
| 1 | [mɛlˈiɔrm] | 1: [melyṓre] | ipa_symbol:ˈ, unrelated |
| 2 | [mɛliˈɔr] | 1: [melyṓre] | ipa_symbol:ˈ, unrelated |
| 3 | [mɛlʲiˈɔr] | 1: [melyṓre] | ipa_symbol:ˈ, unrelated |
| 4 | [mɛljˈuːr] | 5: [mẹl̮ọ́ur] | ipa_symbol:j, ipa_symbol:ˈ, ipa_symbol:ː, stress, diacritic:1, substituted_chars:2 |
| 5 | [mɛˈuːr] | 5: [mẹl̮ọ́ur] | ipa_symbol:ˈ, ipa_symbol:ː, stress, substituted_chars:1, missing_chars:2 |
| 6 | [meˈøːr] | 2: [mel̮ọ́re] | ipa_symbol:ˈ, ipa_symbol:ː, stress, substituted_chars:1, missing_chars:2 |
| 7 | [mɛˈœːr] | 8: [męl̮œ̣́r] | ipa_symbol:ˈ, ipa_symbol:ː, unrelated |
| 8 | [mɛˈøːr] | 8: [męl̮œ̣́r] | ipa_symbol:ˈ, ipa_symbol:ː, unrelated |
| 9 | [møˈœʁ] | 10: [męl̮œ̣́] | ipa_symbol:ˈ, unrelated |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [ka.ˈlili.dum] | ✗ ipa_symbol:ˈ, stress, extra_chars:4 |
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
| 1 | [ka.ʃi.liv] | 1: [kálĭdŭ(m)] | ipa_symbol:ʃ, unrelated |
| 2 | [ka.ʃi.ʃus] | 1: [kálĭdŭ(m)] | ipa_symbol:ʃ, unrelated |
| 3 | [ka.ʃi] | 3: [káłdŭ] | ipa_symbol:ʃ, unrelated |
| 4 | [ka.ʃej] | 2: [kál(ĭ)dŭ] | ipa_symbol:j, ipa_symbol:ʃ, unrelated |
| 5 | [ka.ʃoj] | 2: [kál(ĭ)dŭ] | ipa_symbol:j, ipa_symbol:ʃ, unrelated |
| 6 | [ka.ʃo] | 3: [káłdŭ] | ipa_symbol:ʃ, unrelated |
| 7 | [ʃo] | 16: [šọ́] | ipa_symbol:ʃ, unrelated |
