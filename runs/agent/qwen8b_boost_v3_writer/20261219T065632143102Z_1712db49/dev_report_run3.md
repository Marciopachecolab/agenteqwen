# qwen8b_boost_v3_writer — dev, run 3

Model `qwen3-vl:8b`, prompt `v4`, last run 2026-12-19T07:25:14+00:00.

Change from `None`: V3 isolada com rules_v3.csv; sem filtros não verificados ou few-shot do júri.

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 5/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.05 |
| model steps that are right, exact (precision) | 0.05 |
| order (words with 2+ steps found) | 1.00 |
| dates | 1.00 |
| weighted score: etymon / steps | 0.93 / 0.06 |

Errors (number of model steps with each tag): diacritic 46, substituted_chars 38, unrelated 30, extra_chars 28, stress 14, missing_chars 8, quantity 2

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/10 | – | ✗ | – | diacritic, extra_chars, missing_chars |
| bonitate > bonté | ✓ | 2/15 | 2/12 | 1.00 | ✗ | 1.00 | substituted_chars, diacritic, extra_chars |
| pugnos > poinz | ✓ | 1/17 | 1/9 | – | ✗ | 1.00 | extra_chars, diacritic, missing_chars |
| regem > rei | ✓ | 1/11 | 1/17 | – | ✗ | 1.00 | unrelated, extra_chars, diacritic |
| peccatos > pechiez | ✓ | 0/24 | 0/12 | – | ✗ | – | diacritic, substituted_chars, extra_chars |
| cinerem > cendre | ✗ | 0/10 | 0/16 | – | ✗ | – | unrelated, substituted_chars, diacritic |
| meliorem > meillor | ✗ | 1/12 | 1/12 | – | ✗ | 1.00 | substituted_chars, diacritic, extra_chars |
| calidum > chaut | ✗ | 0/16 | 0/17 | – | ✗ | – | unrelated, stress, substituted_chars |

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
| 5 | [k̮antā́ęrẹ] | 2: [k̮antáre] | diacritic:1, extra_chars:1 |
| 6 | [k̮antā́ẹrẹ] | 2: [k̮antáre] | diacritic:1, extra_chars:1 |
| 7 | [k̮ãntā́ẹrẹ] | 2: [k̮antáre] | diacritic:2, extra_chars:1 |
| 8 | [k̮ãntā́e̥re̥] | 2: [k̮antáre] | diacritic:2, extra_chars:1 |
| 9 | [k̮ãntā́r] | 2: [k̮antáre] | diacritic:1, missing_chars:1 |
| 10 | [k̮ãntā́R] | 2: [k̮antáre] | diacritic:1, substituted_chars:1, missing_chars:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
| 1 | [bǫnĭtátę] | [bǫnĭtátę] (step 1) | ✓ |
| 2 | [bǫnẹtā́tę] | [bǫnẹtā́tę] (step 3) | ✓ |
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
| 2 | [bǫnĭtā́tę] | 1: [bǫnĭtátę] |  |
| 4 | [bọnẹtā́tẹ] | 2: [bǫnẹtā́tę] | diacritic:2 |
| 5 | [bọnẹdā́dẹ] | 5: [bọntā́dę] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 6 | [bọnẹdẹ́dẹ] | 5: [bọntā́dę] | diacritic:1, substituted_chars:2, extra_chars:1 |
| 7 | [bọnẹδẹ́δẹ] | 6: [bọntā́δę] | diacritic:1, substituted_chars:2, extra_chars:1 |
| 8 | [bọnẹδẹ́δ] | 9: [bọntę̄́δ] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 9 | [bọnẹẹ́] | 12: [bọntẹ̄́] | substituted_chars:1 |
| 10 | [bunẹẹ́] | 12: [bọntẹ̄́] | substituted_chars:2 |
| 11 | [bọnẹẹ́] | 12: [bọntẹ̄́] | substituted_chars:1 |
| 12 | [bọnẹę́] | 11: [bọntę̄́] | substituted_chars:1 |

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
| 4 | [rę́ęyę] | 3: [rẹ́yye] | unrelated |
| 5 | [rę́yę] | 4: [rẹ́y] | diacritic:1, extra_chars:1 |
| 6 | [rę́ęyę] | 3: [rẹ́yye] | unrelated |
| 7 | [rę́ęy] | 4: [rẹ́y] | stress, diacritic:1, extra_chars:1 |
| 8 | [rẹ́ẹy] | 4: [rẹ́y] | stress, extra_chars:1 |
| 9 | [rẹ́ẹi̯] | 5: [rẹ́i̯] | stress, extra_chars:1 |
| 10 | [rẹ́ẹĩ] | 2: [rẹ́ge] | substituted_chars:2 |
| 11 | [ré̥e̥ĩ] | 1: [rḗge] | unrelated |
| 12 | [ré̥e̥ę̃] | 1: [rḗge] | unrelated |
| 13 | [ré̥ę̃] | 4: [rẹ́y] | unrelated |
| 14 | [rœ́ę̃] | 4: [rẹ́y] | unrelated |
| 15 | [rẹ́ę̃] | 4: [rẹ́y] | substituted_chars:1 |
| 16 | [rę́ę̃] | 4: [rẹ́y] | unrelated |
| 17 | [Rę́ę̃] | 10: [Rwę́] | unrelated |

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
| 4 | [pẹkkā́dọs] | 2: [pẹkkā́dos] | diacritic:1 |
| 5 | [pẹkk̮ā́dọs] | 3: [pẹkk̮ā́dos] | diacritic:1 |
| 6 | [pẹkk̮ā́δọs] | 3: [pẹkk̮ā́dos] | diacritic:1, substituted_chars:1 |
| 7 | [pẹkk̮áęδọs] | 3: [pẹkk̮ā́dos] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 8 | [pẹkk̮áẹδọs] | 3: [pẹkk̮ā́dos] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 9 | [pe̥kk̮áe̥δọs] | 3: [pẹkk̮ā́dos] | diacritic:2, substituted_chars:1, extra_chars:1 |
| 10 | [pe̥kk̮áe̥ọs] | 3: [pẹkk̮ā́dos] | diacritic:2, substituted_chars:1 |
| 11 | [pœkk̮áœọs] | 3: [pẹkk̮ā́dos] | diacritic:1, substituted_chars:2 |
| 12 | [pẹkk̮áẹọs] | 3: [pẹkk̮ā́dos] | diacritic:1, substituted_chars:1 |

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
| 2 | [kĭ́nrĕ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [kĭ́nrę] | 1: [kẹ́nęrę] | substituted_chars:1, missing_chars:1 |
| 4 | [kẹ́nrę] | 1: [kẹ́nęrę] | missing_chars:1 |
| 5 | [kẹ́nndrę] | 1: [kẹ́nęrę] | substituted_chars:1, extra_chars:1 |
| 6 | [kẹ́nndrẹ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 7 | [kẹ́ẹnndrẹ] | 1: [kẹ́nęrę] | stress, diacritic:1, substituted_chars:1, extra_chars:2 |
| 8 | [kẹ́ẹnnδrẹ] | 1: [kẹ́nęrę] | stress, diacritic:1, substituted_chars:1, extra_chars:2 |
| 9 | [kẹ́ẹnnδr] | 1: [kẹ́nęrę] | unrelated |
| 10 | [ké̥e̥nnδr] | 1: [kẹ́nęrę] | unrelated |
| 11 | [ké̥e̥nnr] | 1: [kẹ́nęrę] | unrelated |
| 12 | [ké̥e̥nn] | 1: [kẹ́nęrę] | unrelated |
| 13 | [ké̥nn] | 1: [kẹ́nęrę] | unrelated |
| 14 | [kœ́nn] | 1: [kẹ́nęrę] | unrelated |
| 15 | [kẹ́nn] | 1: [kẹ́nęrę] | substituted_chars:1, missing_chars:2 |
| 16 | [kę́nn] | 1: [kẹ́nęrę] | unrelated |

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
| 3 | [mĕl̮l̮ṓrĕ] | 1: [melyṓre] | diacritic:1, substituted_chars:1 |
| 4 | [męl̮l̮ọ́rę] | 2: [mel̮ọ́re] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 5 | [męl̮l̮ṓrę] | 7: [męl̮œ̣́ur] | stress, substituted_chars:2, extra_chars:1 |
| 6 | [mẹl̮l̮ṓrẹ] | 3: [mẹl̮ọ́re] | diacritic:2, extra_chars:1 |
| 7 | [mẹl̮l̮ṓǫrẹ] | 3: [mẹyl̮yọ́re] | stress, diacritic:2, substituted_chars:2 |
| 8 | [mẹl̮l̮ṓrẹ] | 3: [mẹl̮ọ́re] | diacritic:2, extra_chars:1 |
| 9 | [me̥l̮l̮ṓre̥] | 1: [melyṓre] | unrelated |
| 10 | [me̥yyṓre̥] | 1: [melyṓre] | diacritic:2, substituted_chars:1 |
| 11 | [myyṓr] | 9: [męyœ̣́r] | substituted_chars:2 |
| 12 | [myyṓR] | 12: [męyœ̨́R] | substituted_chars:2 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kālī́dŭm] | ✗ stress, quantity |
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
| 1 | [kālī́dŭ] | 2: [kál(ĭ)dŭ] | stress, quantity |
| 2 | [kalī́dŭ] | 2: [kál(ĭ)dŭ] | stress, quantity |
| 3 | [kalẹ́dŭ] | 2: [kál(ĭ)dŭ] | stress, substituted_chars:1 |
| 4 | [kalẹ́dọ] | 2: [kál(ĭ)dŭ] | stress, substituted_chars:2 |
| 5 | [k̮alẹ́dọ] | 2: [kál(ĭ)dŭ] | stress, diacritic:1, substituted_chars:2 |
| 6 | [k̮alẹ́δọ] | 2: [kál(ĭ)dŭ] | unrelated |
| 7 | [k̮alẹ́i̯δọ] | 1: [kálĭdŭ(m)] | unrelated |
| 8 | [k̮ẹlẹ́i̯δọ] | 1: [kálĭdŭ(m)] | unrelated |
| 9 | [k̮ẹlẹ́i̯δ] | 2: [kál(ĭ)dŭ] | unrelated |
| 10 | [k̮e̥lé̥i̯δ] | 2: [kál(ĭ)dŭ] | unrelated |
| 11 | [k̮e̥lé̥i̯] | 4: [k̮áłdŭ] | unrelated |
| 12 | [k̮e̥lé̥y] | 4: [k̮áłdŭ] | unrelated |
| 13 | [k̮e̥lé̥] | 4: [k̮áłdŭ] | unrelated |
| 14 | [k̮lé̥] | 14: [šáọ] | unrelated |
| 15 | [k̮lœ́] | 14: [šáọ] | unrelated |
| 16 | [k̮lẹ́] | 14: [šáọ] | unrelated |
| 17 | [k̮lę́] | 14: [šáọ] | unrelated |
