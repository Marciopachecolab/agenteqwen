# qwen8b_boost_v3_writer — dev

Model `qwen3-vl:8b`, prompt `v4`, last run 2026-12-19T06:56:32+00:00.

Change from `None`: V3 isolada com rules_v3.csv; sem filtros não verificados ou few-shot do júri.

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 6/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.05 |
| model steps that are right, exact (precision) | 0.06 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.90 |
| weighted score: etymon / steps | 1.00 / 0.10 |

Errors (number of model steps with each tag): substituted_chars 40, diacritic 36, unrelated 29, extra_chars 28, stress 8, missing_chars 7, parentheses 1, wrong_date 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/12 | – | ✗ | – | diacritic, substituted_chars, stress |
| bonitate > bonté | ✓ | 2/15 | 2/16 | 1.00 | ✗ | 1.00 | substituted_chars, diacritic, extra_chars |
| pugnos > poinz | ✓ | 1/17 | 1/9 | – | ✗ | 1.00 | extra_chars, diacritic, missing_chars |
| regem > rei | ✓ | 1/11 | 1/17 | – | ✗ | 1.00 | unrelated, extra_chars, substituted_chars |
| peccatos > pechiez | ✓ | 0/24 | 0/14 | – | ✗ | – | substituted_chars, diacritic, stress |
| cinerem > cendre | ✗ | 0/10 | 0/13 | – | ✗ | – | extra_chars, substituted_chars, unrelated |
| meliorem > meillor | ✗ | 1/12 | 1/13 | – | ✗ | 1.00 | diacritic, unrelated, substituted_chars |
| calidum > chaut | ✓ | 1/16 | 1/13 | – | ✗ | 0.50 | unrelated, substituted_chars, missing_chars |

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
| 1 | [kantárę] | 1: [kantáre] | diacritic:1 |
| 2 | [kantā́rę] | 1: [kantáre] | diacritic:1 |
| 3 | [kantā́rẹ] | 1: [kantáre] | diacritic:1 |
| 4 | [k̮antā́rẹ] | 2: [k̮antáre] | diacritic:1 |
| 5 | [k̮antẹ́rẹ] | 2: [k̮antáre] | diacritic:1, substituted_chars:1 |
| 6 | [k̮antẹ́i̯rẹ] | 2: [k̮antáre] | stress, diacritic:1, substituted_chars:1, extra_chars:1 |
| 7 | [k̮antẹ́i̯r] | 2: [k̮antáre] | substituted_chars:3 |
| 8 | [k̮anté̥e̥r] | 2: [k̮antáre] | substituted_chars:3 |
| 9 | [k̮ãnté̥e̥r] | 11: [šãntẹ́r] | stress, diacritic:1, substituted_chars:1, extra_chars:1 |
| 10 | [k̮ãnté̥e̥] | 11: [šãntẹ́r] | diacritic:1, substituted_chars:2 |
| 11 | [k̮ãnté̥] | 12: [šãntẹ́] | diacritic:1, substituted_chars:1 |
| 12 | [k̮ãntœ́] | 12: [šãntẹ́] | substituted_chars:2 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
| 1 | [bǫnĭtátę] | [bǫnĭtátę] (step 1) | ✓ |
| 2 | [bǫnẹtā́tę] | [bǫnẹtátę] (step 2) | ✓ |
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
| 3 | [bǫnẹtā́tę] | 2: [bǫnẹtā́tę] |  |
| 4 | [bọnẹtā́tẹ] | 2: [bǫnẹtā́tę] | diacritic:2 |
| 5 | [bọnẹtẹ́tẹ] | 2: [bǫnẹtā́tę] | diacritic:2, substituted_chars:1 |
| 6 | [bọnẹtẹ́i̯tẹ] | 2: [bǫnẹtā́tę] | stress, diacritic:2, substituted_chars:1, extra_chars:1 |
| 7 | [bọnẹtẹ́i̯t] | 12: [bọntẹ̄́] | extra_chars:3 |
| 8 | [bọnẹtẹ́i̯] | 12: [bọntẹ̄́] | extra_chars:2 |
| 9 | [bọnẹtẹ́ĩ] | 12: [bọntẹ̄́] | extra_chars:2 |
| 10 | [bọne̥té̥ĩ] | 9: [bọntę̄́δ] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 11 | [bune̥té̥ĩ] | 9: [bọntę̄́δ] | unrelated |
| 12 | [bunté̥ĩ] | 9: [bọntę̄́δ] | diacritic:1, substituted_chars:2 |
| 13 | [bunté̥ę̃] | 9: [bọntę̄́δ] | diacritic:1, substituted_chars:2 |
| 14 | [buntœ́ę̃] | 9: [bọntę̄́δ] | substituted_chars:3 |
| 15 | [bọntẹ́ę̃] | 12: [bọntẹ̄́] | extra_chars:1 |
| 16 | [bọntę́ę̃] | 9: [bọntę̄́δ] | substituted_chars:1 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púṅnōs] | ✓ |
| 1 | [pŭ́ṅnọs] | [púṅnọs] (step 1) | ✓ |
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
| 2 | [pún̮n̮ọs] | 2: [pŭ́yn̮n̮ọs] | missing_chars:1 |
| 3 | [pọ́n̮n̮ọs] | 3: [pọ́yn̮n̮ọs] | missing_chars:1 |
| 4 | [pọ́un̮n̮ọs] | 3: [pọ́yn̮n̮ọs] | substituted_chars:1 |
| 5 | [pọ́unnọs] | 1: [pŭ́ṅnọs] | stress, diacritic:1, extra_chars:1 |
| 6 | [pọ́ünnọs] | 1: [pŭ́ṅnọs] | stress, diacritic:2, extra_chars:1 |
| 7 | [púünnọs] | 1: [pŭ́ṅnọs] | diacritic:1, extra_chars:1 |
| 8 | [púẅnnọs] | 1: [pŭ́ṅnọs] | diacritic:1, extra_chars:1 |
| 9 | [púẅnnws] | 1: [pŭ́ṅnọs] | diacritic:1, substituted_chars:1, extra_chars:1 |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rḗgĕm] | ✓ |
| 1 | [rḗge] | [rḗgĕ] (step 1) | ✓ |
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
| 2 | [rę́gę] | 1: [rḗge] | diacritic:2 |
| 3 | [rę́ęgę] | 1: [rḗge] | unrelated |
| 4 | [rę́ęγę] | 9: [rwę́] | unrelated |
| 5 | [rę́γę] | 9: [rwę́] | stress, substituted_chars:1, extra_chars:1 |
| 6 | [rę́ęγę] | 9: [rwę́] | unrelated |
| 7 | [rẹ́ẹγẹ] | 2: [rẹ́ge] | unrelated |
| 8 | [rẹ́i̯ẹγẹ] | 5: [rẹ́i̯] | extra_chars:3 |
| 9 | [rẹ́i̯ẹγ] | 5: [rẹ́i̯] | extra_chars:2 |
| 10 | [rẹ́ĩẹγ] | 2: [rẹ́ge] | unrelated |
| 11 | [ré̥ĩe̥γ] | 1: [rḗge] | unrelated |
| 12 | [ré̥ẹ̃e̥γ] | 1: [rḗge] | unrelated |
| 13 | [ré̥ẹ̃γ] | 1: [rḗge] | unrelated |
| 14 | [rœ́ẹ̃γ] | 1: [rḗge] | unrelated |
| 15 | [rẹ́ẹ̃γ] | 2: [rẹ́ge] | substituted_chars:2 |
| 16 | [rę́ẹ̃γ] | 1: [rḗge] | unrelated |
| 17 | [Rę́ẹ̃γ] | 10: [Rwę́] | unrelated |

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
| 1 | [pękkátọs] | 1: [pẹkkā́tos] | diacritic:2 |
| 2 | [pękkā́tọs] | 1: [pẹkkā́tos] | diacritic:2 |
| 3 | [pẹkkā́tọs] | 1: [pẹkkā́tos] | diacritic:1 |
| 4 | [pẹkk̮ā́tọs] | 1: [pẹkkā́tos] | diacritic:2 |
| 5 | [pẹkk̮ẹ́tọs] | 1: [pẹkkā́tos] | diacritic:2, substituted_chars:1 |
| 6 | [pẹkk̮ẹ́i̯tọs] | 1: [pẹkkā́tos] | stress, diacritic:1, substituted_chars:2, extra_chars:1 |
| 7 | [pẹkk̮ẹ́i̯ts] | 3: [pẹkk̮ā́dos] | substituted_chars:3 |
| 8 | [pẹkkẹ́i̯ts] | 1: [pẹkkā́tos] | substituted_chars:3 |
| 9 | [pẹkkẹ́ĩts] | 1: [pẹkkā́tos] | substituted_chars:3 |
| 10 | [pe̥kké̥ĩts] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:3 |
| 11 | [pe̥kké̥ę̃ts] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:3 |
| 12 | [pœkkœ́ę̃ts] | 1: [pẹkkā́tos] | substituted_chars:4 |
| 13 | [pẹkkẹ́ę̃ts] | 1: [pẹkkā́tos] | substituted_chars:3 |
| 14 | [pẹkkę́ę̃ts] | 1: [pẹkkā́tos] | substituted_chars:3 |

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
| 1 | [kĭ́nrĕm] | 1: [kẹ́nęrę] | unrelated |
| 2 | [kĭ́nręm] | 1: [kẹ́nęrę] | substituted_chars:1, extra_chars:1, missing_chars:1 |
| 3 | [kẹ́nręm] | 1: [kẹ́nęrę] | extra_chars:1, missing_chars:1 |
| 4 | [kẹ́ndręm] | 1: [kẹ́nęrę] | substituted_chars:1, extra_chars:1 |
| 5 | [kẹ́ndrẹm] | 1: [kẹ́nęrę] | substituted_chars:2, extra_chars:1 |
| 6 | [kẹ́i̯ndrẹm] | 1: [kẹ́nęrę] | substituted_chars:2, extra_chars:2 |
| 7 | [kẹ́i̯ndrm] | 1: [kẹ́nęrę] | substituted_chars:2, extra_chars:1 |
| 8 | [kẹ́i̯ntrm] | 1: [kẹ́nęrę] | substituted_chars:2, extra_chars:1 |
| 9 | [kẹ́ĩntrm] | 1: [kẹ́nęrę] | substituted_chars:2, extra_chars:1 |
| 10 | [ké̥ĩntrm] | 1: [kẹ́nęrę] | unrelated |
| 11 | [ké̥ĩntm] | 1: [kẹ́nęrę] | unrelated |
| 12 | [ké̥ę̃ntm] | 1: [kẹ́nęrę] | unrelated |
| 13 | [kœ́ę̃ntm] | 1: [kẹ́nęrę] | unrelated |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlĭṓrĕm] | ✗ parentheses |
| 1 | [melyṓre] | [mĕlyṓrĕ] (step 2) | ✓ |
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
| 3 | [mĕl̮yṓrĕ] | 1: [melyṓre] | diacritic:1 |
| 4 | [męl̮yọ́rę] | 2: [meyl̮yọ́re] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 5 | [męl̮yṓrę] | 1: [melyṓre] | diacritic:3 |
| 6 | [mẹl̮yṓrẹ] | 1: [melyṓre] | diacritic:3 |
| 7 | [mẹl̮yṓurẹ] | 4: [mẹyl̮yọ́ure] | diacritic:2, missing_chars:1 |
| 8 | [mẹl̮yṓur] | 5: [mẹl̮ọ́ur] | diacritic:1, extra_chars:1 |
| 9 | [mẹl̮yṓür] | 5: [mẹl̮ọ́ur] | diacritic:2, extra_chars:1 |
| 10 | [me̥l̮yṓür] | 1: [melyṓre] | unrelated |
| 11 | [me̥l̮yṓü] | 1: [melyṓre] | unrelated |
| 12 | [ml̮yṓü] | 9: [męyœ̣́r] | unrelated |
| 13 | [myyṓü] | 9: [męyœ̣́r] | unrelated |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kắlĭdŭm] | ✓ |
| 1 | [kálĭdŭ(m)] | | not found |
| 2 | [kál(ĭ)dŭ] | [kắldŭ] (step 2) | ≈ parentheses, wrong_date |
| 3 | [káłdŭ] | [kắłdŭ] (step 3) | ✓ |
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
| 1 | [kắldŭm] | 1: [kálĭdŭ(m)] | missing_chars:1 |
| 4 | [kắłdọ] | 3: [káłdŭ] | substituted_chars:1 |
| 5 | [kíęłdọ] | 3: [káłdŭ] | stress, substituted_chars:2, extra_chars:1 |
| 6 | [kíęłδọ] | 3: [káłdŭ] | unrelated |
| 7 | [kíẹẹłδọ] | 3: [káłdŭ] | unrelated |
| 8 | [kíẹẹłδ] | 2: [kál(ĭ)dŭ] | unrelated |
| 9 | [kíẹẹu̯δ] | 2: [kál(ĭ)dŭ] | unrelated |
| 10 | [kíe̥e̥u̯δ] | 2: [kál(ĭ)dŭ] | unrelated |
| 11 | [kíe̥e̥u̯] | 3: [káłdŭ] | unrelated |
| 12 | [kíu̯] | 12: [šáu̯t] | unrelated |
| 13 | [kíọ] | 14: [šáọ] | unrelated |
