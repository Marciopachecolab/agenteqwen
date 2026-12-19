# 04_notation-guide — dev

Model `qwen/qwen3.8-27b`, prompt `v3`, last run 2026-12-14T11:15:30+00:00.

Change from `baselines/qwen`: a short guide to the Bourciez notation is added to prompt v1 (prompt v3); no IPA conversion, as in the baseline

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 2/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.00 |
| model steps that are right, exact (precision) | 0.00 |
| order (words with 2+ steps found) | – |
| dates | – |
| weighted score: etymon / steps | 0.55 / 0.00 |

Errors (number of model steps with each tag): unrelated 45, substituted_chars 18, missing_chars 13, stress 12, ipa_symbol 12, diacritic 8, extra_chars 7, quantity 4

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/8 | – | ✗ | – | unrelated, missing_chars, stress |
| bonitate > bonté | ✗ | 0/15 | 0/13 | – | ✗ | – | unrelated, diacritic, stress |
| pugnos > poinz | ✗ | 0/17 | 0/8 | – | ✗ | – | unrelated, diacritic, substituted_chars |
| regem > rei | ✗ | 0/11 | 0/8 | – | ✗ | – | unrelated, quantity, substituted_chars |
| peccatos > pechiez | ✗ | 0/24 | 0/5 | – | ✗ | – | missing_chars, substituted_chars, diacritic |
| cinerem > cendre | ✗ | 0/10 | 0/12 | – | ✗ | – | unrelated, ipa_symbol, substituted_chars |
| meliorem > meillor | ✗ | 0/12 | 0/8 | – | ✗ | – | unrelated, ipa_symbol, missing_chars |
| calidum > chaut | ✓ | 0/16 | 0/9 | – | ✗ | – | unrelated, extra_chars, substituted_chars |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kāntā́re] | ✓ |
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
| 1 | [kántar] | 1: [kantáre] | stress, missing_chars:1 |
| 2 | [kān̮ar] | 1: [kantáre] | stress, substituted_chars:1, missing_chars:2 |
| 3 | [kát͜šar] | 1: [kantáre] | stress, substituted_chars:2, missing_chars:1 |
| 4 | [ášar] | 1: [kantáre] | unrelated |
| 5 | [ášaR] | 13: [šãtẹ́] | unrelated |
| 6 | [ášR] | 13: [šãtẹ́] | unrelated |
| 7 | [áɔR] | 13: [šãtẹ́] | unrelated |
| 8 | [ášaR] | 13: [šãtẹ́] | unrelated |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏˈnitǽtte] | ✗ ipa_symbol:ˈ, stress, substituted_chars:1, extra_chars:1 |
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
| 1 | [bōnitàtë] | 1: [bǫnĭtátę] | stress, diacritic:3 |
| 2 | [bōnūtate] | 1: [bǫnĭtátę] | stress, quantity, diacritic:2, substituted_chars:1 |
| 3 | [bōnúnade] | 5: [bọntā́dę] | stress, diacritic:2, substituted_chars:1, extra_chars:1 |
| 4 | [bōnōnadë] | 5: [bọntā́dę] | stress, diacritic:2, substituted_chars:1, extra_chars:1 |
| 5 | [bōnūtãd] | 5: [bọntā́dę] | unrelated |
| 6 | [bōnūnã] | 9: [bọntę̄́δ] | unrelated |
| 7 | [bōnũd] | 11: [bọntę̄́] | unrelated |
| 8 | [bōnũ] | 11: [bọntę̄́] | unrelated |
| 9 | [bɔnz] | 11: [bọntę̄́] | unrelated |
| 10 | [bɔ̃z] | 15: [bǫ̃tẹ́] | unrelated |
| 11 | [bɔ̃] | 15: [bǫ̃tẹ́] | unrelated |
| 12 | [bõ] | 15: [bǫ̃tẹ́] | unrelated |
| 13 | [bɔ̃] | 15: [bǫ̃tẹ́] | unrelated |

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
| 1 | [púɣnos] | 1: [pŭ́ṅnọs] | diacritic:1, substituted_chars:1 |
| 2 | [púnos] | 1: [pŭ́ṅnọs] | diacritic:1, missing_chars:1 |
| 3 | [púu̯os] | 1: [pŭ́ṅnọs] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 4 | [pnous] | 5: [pọ́yn̮s] | unrelated |
| 5 | [pous] | 5: [pọ́yn̮s] | unrelated |
| 6 | [pon] | 17: [pwę̃́] | unrelated |
| 7 | [poṍn] | 14: [pwẹ̃́ns] | unrelated |
| 8 | [pṍn] | 17: [pwę̃́] | unrelated |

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
| 1 | [rĕ́ɣĕm] | 1: [rḗge] | quantity, substituted_chars:1, extra_chars:1 |
| 2 | [rĕ́ĕm] | 1: [rḗge] | quantity, substituted_chars:2 |
| 3 | [rĕ́ẹym] | 4: [rẹ́y] | stress, extra_chars:2 |
| 4 | [rĕ́ỹ] | 1: [rḗge] | quantity, substituted_chars:1, missing_chars:1 |
| 5 | [Rĕ́ę̃] | 10: [Rwę́] | unrelated |
| 6 | [Rĩ] | 10: [Rwę́] | unrelated |
| 7 | [Rɛ̃] | 10: [Rwę́] | unrelated |
| 8 | [Rę̃́] | 10: [Rwę́] | unrelated |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pɛkkā́ːtōːs] | ✗ ipa_symbol:ː, substituted_chars:1 |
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
| 1 | [pekā́tős] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 2 | [pkā́ts] | 1: [pẹkkā́tos] | missing_chars:3 |
| 3 | [pekā́ts] | 1: [pẹkkā́tos] | substituted_chars:1, missing_chars:2 |
| 4 | [pkā́ts] | 1: [pẹkkā́tos] | missing_chars:3 |
| 5 | [pekā́ts] | 1: [pẹkkā́tos] | substituted_chars:1, missing_chars:2 |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kínerem] | ✗ parentheses |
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
| 1 | [škínerem] | 1: [kẹ́nęrę] | unrelated |
| 2 | [škínrem] | 1: [kẹ́nęrę] | unrelated |
| 3 | [šíe̥ʁem] | 1: [kẹ́nęrę] | unrelated |
| 4 | [šɛ́ɛ̃ʁem] | 1: [kẹ́nęrę] | unrelated |
| 5 | [šãʁem] | 9: [sã́drœ] | unrelated |
| 6 | [šãʒem] | 9: [sã́drœ] | ipa_symbol:ʒ, unrelated |
| 7 | [šɔ̃ʒem] | 9: [sã́drœ] | ipa_symbol:ʒ, unrelated |
| 8 | [ɕɔ̃ʒem] | 9: [sã́drœ] | ipa_symbol:ʒ, unrelated |
| 9 | [ɕɔ̃ʒ] | 10: [sã́dR] | ipa_symbol:ʒ, unrelated |
| 10 | [ɕɑ̃ʒ] | 10: [sã́dR] | ipa_symbol:ʒ, unrelated |
| 11 | [ɑ̃ʒ] | 10: [sã́dR] | ipa_symbol:ʒ, unrelated |
| 12 | [sɑ̃dʒ] | 10: [sã́dR] | ipa_symbol:ʒ, stress, substituted_chars:2 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [méljorem] | ✗ ipa_symbol:j, stress, substituted_chars:1 |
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
| 1 | [mëljoRım] | 1: [melyṓre] | ipa_symbol:j, unrelated |
| 2 | [mëljoRǐ] | 1: [melyṓre] | ipa_symbol:j, unrelated |
| 3 | [mḗlyor] | 1: [melyṓre] | stress, missing_chars:1 |
| 4 | [mḗylor] | 1: [melyṓre] | stress, substituted_chars:2, missing_chars:1 |
| 5 | [mḣd͜žor] | 1: [melyṓre] | unrelated |
| 6 | [mḣd͜žœ̣R] | 8: [męl̮œ̣́r] | unrelated |
| 7 | [mḑd͜žœ̣R] | 8: [męl̮œ̣́r] | unrelated |
| 8 | [md͜žœ̣R] | 8: [męl̮œ̣́r] | unrelated |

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
| 1 | [kálöwidum] | 1: [kálĭdŭ(m)] | extra_chars:2 |
| 2 | [kálöwʎum] | 1: [kálĭdŭ(m)] | ipa_symbol:ʎ, substituted_chars:2, extra_chars:1 |
| 3 | [xálöwʎum] | 1: [kálĭdŭ(m)] | ipa_symbol:ʎ, substituted_chars:3, extra_chars:1 |
| 4 | [t͡šálüʎu] | 2: [kál(ĭ)dŭ] | ipa_symbol:ʎ, unrelated |
| 5 | [t͡šálöi] | 6: [t͜šáłdŭ] | unrelated |
| 6 | [t͡šáon] | 9: [tšáłd] | unrelated |
| 7 | [t͡šoN] | 14: [šáọ] | unrelated |
| 8 | [t͡šo] | 16: [šọ́] | unrelated |
| 9 | [šɔ] | 16: [šọ́] | stress, substituted_chars:1 |
