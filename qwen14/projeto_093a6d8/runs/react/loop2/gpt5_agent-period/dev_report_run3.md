# gpt5_agent-period — dev, run 3

Model `gpt-5`, prompt `react-period`, last run 2026-12-19T17:07:52+00:00.

Change from `agent/qwen14b_agent-latin-rules`: GPT-5 (Azure) instead of qwen3:14b; search_rules and get_rule removed, from the tools and the prompt (react-period)

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 5/8 |
| final form correct | 3/8 |
| jury steps found, exact (recall) | 0.21 |
| model steps that are right, exact (precision) | 0.22 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.77 |
| weighted score: etymon / steps | 0.88 / 0.31 |

Errors (number of model steps with each tag): missing_chars 30, diacritic 27, substituted_chars 23, stress 18, extra_chars 12, unrelated 6, wrong_date 3, tie_bar 3

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 7/13 | 7/11 | 1.00 | ✗ | 1.00 | diacritic, missing_chars |
| bonitate > bonté | ✓ | 5/15 | 5/15 | 1.00 | ✗ | 0.80 | diacritic, extra_chars, missing_chars |
| pugnos > poinz | ✓ | 4/17 | 4/15 | 1.00 | ✓ | 1.00 | substituted_chars, missing_chars, diacritic |
| regem > rei | ✓ | 1/11 | 1/10 | – | ✗ | 1.00 | substituted_chars, stress, diacritic |
| peccatos > pechiez | ✗ | 0/24 | 0/12 | – | ✗ | – | substituted_chars, missing_chars, diacritic |
| cinerem > cendre | ✗ | 1/10 | 1/14 | – | ✓ | 0.00 | missing_chars, extra_chars, unrelated |
| meliorem > meillor | ✗ | 5/12 | 5/14 | 1.00 | ✓ | 0.80 | diacritic, substituted_chars, extra_chars |
| calidum > chaut | ✓ | 0/16 | 0/10 | – | ✗ | – | stress, missing_chars, extra_chars |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantā́rĕ] | ✓ |
| 1 | [kantáre] | | not found |
| 2 | [k̮antáre] | [k̮antā́rĕ] (step 1) | ✓ |
| 3 | [t̮antáre] | [t̮antā́rĕ] (step 2) | ✓ |
| 4 | [t͜šantáre] | [t͜šantā́rĕ] (step 3) | ✓ |
| 5 | [t͜šantáęre] | [t͜šantáęrĕ] (step 4) | ✓ |
| 6 | [t͜šantę̄́re] | [t͜šantę̄́rĕ] (step 5) | ✓ |
| 7 | [tšantę̄́re] | [tšantę̄́rĕ] (step 6) | ✓ |
| 8 | [tšantę̄́r] | [tšantę̄́r] (step 7) | ✓ |
| 9 | [tšãntę̄́r] | | not found |
| 10 | [tšãntẹ̄́r] | | not found |
| 11 | [šãntẹ́r] | | not found |
| 12 | [šãntẹ́] | | not found |
| 13 | [šãtẹ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 8 | [tšantér] | 8: [tšantę̄́r] | diacritic:1 |
| 9 | [šantér] | 8: [tšantę̄́r] | diacritic:1, missing_chars:1 |
| 10 | [šãtér] | 11: [šãntẹ́r] | diacritic:1, missing_chars:1 |
| 11 | [šãté] | 13: [šãtẹ́] | diacritic:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
| 1 | [bǫnĭtátę] | | not found |
| 2 | [bǫnẹtā́tę] | | not found |
| 3 | [bǫntā́tę] | | not found |
| 4 | [bọntā́tę] | | not found |
| 5 | [bọntā́dę] | [bọntádę] (step 5) | ✓ |
| 6 | [bọntā́δę] | [bọntáδę] (step 6) | ✓ |
| 7 | [bọntáęδę] | | not found |
| 8 | [bọntę̄́δę] | | not found |
| 9 | [bọntę̄́δ] | | not found |
| 10 | [bọntę̄́θ] | | not found |
| 11 | [bọntę̄́] | [bọntę̄́] (step 11) | ✓ |
| 12 | [bọntẹ̄́] | [bọntẹ̄́] (step 12) | ✓ |
| 13 | [bọ̃ntẹ̄́] | | not found |
| 14 | [bǫ̃ntẹ̄́] | | not found |
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ̄́] (step 14) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bǫnĭtáte] | 1: [bǫnĭtátę] | diacritic:1 |
| 2 | [bǫnẹtáte] | 2: [bǫnẹtā́tę] | diacritic:1 |
| 3 | [bǫntáte] | 3: [bǫntā́tę] | diacritic:1 |
| 4 | [bọntáte] | 4: [bọntā́tę] | diacritic:1 |
| 7 | [bọntáę δę] | 7: [bọntáęδę] | extra_chars:1 |
| 8 | [bọntę̄́ δę] | 8: [bọntę̄́δę] | extra_chars:1 |
| 9 | [bọntę̄́ δ] | 9: [bọntę̄́δ] | extra_chars:1 |
| 10 | [bọntę̄́ θ] | 10: [bọntę̄́θ] | extra_chars:1 |
| 13 | [bọ̃tẹ̄́] | 13: [bọ̃ntẹ̄́] | missing_chars:1 |
| 15 | [bǫ̃té] | 15: [bǫ̃tẹ́] | diacritic:1 |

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
| 7 | [pọ́i̯nts] | [pọ́i̯nts] (step 7) | ✓ |
| 8 | [pọ́ĩnts] | | not found |
| 9 | [pọ̃́ĩnts] | | not found |
| 10 | [pọ̃́ẹ̃nts] | | not found |
| 11 | [pṹẹ̃nts] | | not found |
| 12 | [pũẹ̃́nts] | | not found |
| 13 | [pwẹ̃́nts] | [pwẹ̃́nts] (step 11) | ✓ |
| 14 | [pwẹ̃́ns] | | not found |
| 15 | [pwę̃́ns] | | not found |
| 16 | [pwę̃́n(s)] | | not found |
| 17 | [pwę̃́] | [pwę̃́] ← [pwɛ̃] (step 15) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 2 | [pún̮n̮ọs] | 2: [pŭ́yn̮n̮ọs] | missing_chars:1 |
| 3 | [pọ́n̮n̮ọs] | 3: [pọ́yn̮n̮ọs] | missing_chars:1 |
| 4 | [pọ́n̮n̮s] | 5: [pọ́yn̮s] | substituted_chars:1 |
| 5 | [pọ́n̮n̮ts] | 6: [pọ́yn̮ts] | substituted_chars:1 |
| 6 | [pọ́n̮ts] | 6: [pọ́yn̮ts] | missing_chars:1 |
| 8 | [púẹ̯nts] | 1: [pŭ́ṅnọs] | substituted_chars:2 |
| 9 | [puẹ́nts] | 1: [pŭ́ṅnọs] | stress, substituted_chars:2 |
| 10 | [pwẹ́nts] | 13: [pwẹ̃́nts] | diacritic:1 |
| 12 | [pwę̃́nts] | 13: [pwẹ̃́nts] | diacritic:1 |
| 13 | [pwę̃́ts] | 15: [pwę̃́ns] | substituted_chars:1 |
| 14 | [pwę̃́s] | 15: [pwę̃́ns] | missing_chars:1 |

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
| 2 | [rẹ́gę] | 2: [rẹ́ge] | diacritic:1 |
| 3 | [rẹ́ye] | 2: [rẹ́ge] | substituted_chars:1 |
| 4 | [rẹ́i] | 4: [rẹ́y] | substituted_chars:1 |
| 5 | [rei] | 1: [rḗge] | stress, substituted_chars:1, missing_chars:1 |
| 6 | [roi] | 4: [rẹ́y] | unrelated |
| 7 | [ru̯e] | 1: [rḗge] | stress, substituted_chars:1, missing_chars:1 |
| 8 | [rwe] | 8: [rwẹ́] | stress, diacritic:1 |
| 9 | [rwę] | 9: [rwę́] | stress |
| 10 | [rwa] | 8: [rwẹ́] | stress, substituted_chars:1 |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | peccāta > [pekkā́ta] | ✗ missing_brackets, substituted_chars:2, extra_chars:11 |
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
| 1 | [pękkáta] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 2 | [pẹkkáta] | 1: [pẹkkā́tos] | substituted_chars:1, missing_chars:1 |
| 3 | [pẹt͜šáta] | 1: [pẹkkā́tos] | substituted_chars:3, missing_chars:1 |
| 4 | [pẹt͜šíẹta] | 14: [pẹtt͜šíẹts] | substituted_chars:1, missing_chars:1 |
| 5 | [pẹt͜šíete̥] | 14: [pẹtt͜šíẹts] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 6 | [pẹt͜šyéte̥] ← [pẹt͜šjéte̥] | 19: [pẹtšyẹ́ts] | tie_bar, diacritic:1, substituted_chars:1 |
| 7 | [pẹt͜šyé] ← [pẹt͜šjé] | 20: [pẹšyẹ́s] | stress, substituted_chars:1, extra_chars:1, missing_chars:1 |
| 8 | [pet͜šyé] ← [pet͜šjé] | 20: [pe̥šyẹ́s] | unrelated |
| 9 | [pet͜šyéts] ← [pet͜šjéts] | 19: [pe̥tšyẹ́ts] | tie_bar, diacritic:2 |
| 10 | [pešyéts] ← [pešjéts] | 19: [pe̥tšyẹ́ts] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 11 | [pešyé] ← [pešjé] | 20: [pe̥šyẹ́s] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 12 | [pešé] | 23: [pœšẹ́(z)] | unrelated |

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
| 10 | [sã́dR] | [sã́dR] (step 14) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kĭ́nrem] | 1: [kẹ́nęrę] | unrelated |
| 2 | [kĭ́nręm] | 1: [kẹ́nęrę] | substituted_chars:1, extra_chars:1, missing_chars:1 |
| 3 | [k̮ĭ́nręm] | 1: [kẹ́nęrę] | unrelated |
| 4 | [t̮ĭ́nręm] | 1: [kẹ́nęrę] | unrelated |
| 5 | [t͜sĭ́nręm] | 2: [t͜sẹ́ndrę] | substituted_chars:1, extra_chars:1, missing_chars:1 |
| 6 | [t͜sẹ́nręm] | 2: [t͜sẹ́ndrę] | extra_chars:1, missing_chars:1 |
| 7 | [t͜sẹ́ndręm] | 2: [t͜sẹ́ndrę] | extra_chars:1 |
| 8 | [t͜sẹ́ndr] | 2: [t͜sẹ́ndrę] | missing_chars:1 |
| 9 | [tsẹ́ndr] | 3: [tsẹ́ndrę] | missing_chars:1 |
| 10 | [tsẹ̃́ndr] | 5: [tsẹ̃́ndre̥] | missing_chars:1 |
| 11 | [tsã́ndr] | 6: [tsã́ndre̥] | missing_chars:1 |
| 12 | [sã́ndr] | 7: [sã́ndre̥] | missing_chars:1 |
| 13 | [sã́dr] | 9: [sã́drœ] | missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlĭṓrĕm] | ✗ parentheses |
| 1 | [melyṓre] | [mĕlyṓrĕ] (step 2) | ✓ |
| 2 | [meyl̮yọ́re] / [mel̮ọ́re] | | not found |
| 3 | [mẹyl̮yọ́re] / [mẹl̮ọ́re] | [mẹl̮ọ́rĕ] (step 5) | ✓ |
| 4 | [mẹyl̮yọ́ure] / [mẹl̮ọ́ure] | | not found |
| 5 | [mẹl̮ọ́ur] | | not found |
| 6 | [mẹl̮ẹ́ur] | | not found |
| 7 | [męl̮œ̣́ur] | | not found |
| 8 | [męl̮œ̣́r] | | not found |
| 9 | [męl̮œ̣́r] / [męyœ̣́r] | [męl̮œ̣́r] (step 11) | ✓ wrong_date |
| 10 | [męl̮œ̣́] | | not found |
| 11 | [męl̮œ̨́R] | [męl̮œ̨́R] (step 13) | ✓ |
| 12 | [męyœ̨́R] | [męyœ̨́R] (step 14) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [mĕlĭṓrĕ] | 1: [melyṓre] | substituted_chars:1 |
| 3 | [mĕl̮ṓrĕ] | 2: [mel̮ọ́re] | diacritic:1 |
| 4 | [męl̮ọ́rĕ] | 2: [mel̮ọ́re] | diacritic:1 |
| 6 | [mẹl̮ọ́u̯rĕ] | 3: [mẹl̮ọ́re] | extra_chars:1 |
| 7 | [mẹl̮ọ́u̯r] | 5: [mẹl̮ọ́ur] | diacritic:1 |
| 8 | [mẹl̮ẹ́u̯r] | 6: [mẹl̮ẹ́ur] | diacritic:1 |
| 9 | [mẹl̮œ̣́u̯r] | 5: [mẹl̮ọ́ur] | diacritic:1, substituted_chars:1 |
| 10 | [mẹl̮œ̣́r] | 8: [męl̮œ̣́r] | diacritic:1 |
| 12 | [męl̮œ̨́r] | 8: [męl̮œ̣́r] | diacritic:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kắlĭdŭm] | ✓ |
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
| 1 | [kaldŭm] | 1: [kálĭdŭ(m)] | stress, missing_chars:1 |
| 2 | [kałdŭm] | 3: [káłdŭ] | stress, extra_chars:1 |
| 3 | [t͜šałdŭm] | 6: [t͜šáłdŭ] | stress, extra_chars:1 |
| 4 | [t͜šałd] | 6: [t͜šáłdŭ] | stress, missing_chars:1 |
| 5 | [t͜šałt] | 10: [tšáłt] | stress, tie_bar |
| 6 | [tšałt] | 10: [tšáłt] | stress |
| 7 | [tšau̯t] | 11: [tšáu̯t] | stress |
| 8 | [tšau̯] | 11: [tšáu̯t] | stress, missing_chars:1 |
| 9 | [šau̯] | 12: [šáu̯t] | stress, missing_chars:1 |
| 10 | [šo] | 16: [šọ́] | stress, diacritic:1 |
