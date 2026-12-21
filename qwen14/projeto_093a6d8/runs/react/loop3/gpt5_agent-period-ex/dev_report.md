# gpt5_agent-period-ex — dev

Model `gpt-5`, prompt `react-period-ex`, last run 2026-12-19T14:16:09+00:00.

Change from `agent/qwen14b_agent-latin-rules-ex`: GPT-5 (Azure) instead of qwen3:14b; search_rules and get_rule removed, from the tools and the prompt (react-period-ex)

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 6/8 |
| final form correct | 2/8 |
| jury steps found, exact (recall) | 0.34 |
| model steps that are right, exact (precision) | 0.33 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.87 |
| weighted score: etymon / steps | 1.00 / 0.42 |

Errors (number of model steps with each tag): substituted_chars 29, diacritic 28, extra_chars 22, stress 19, missing_chars 18, wrong_date 5, tie_bar 2, unrelated 1, missing_brackets 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 11/13 | 11/13 | 1.00 | ✗ | 0.91 | missing_chars, wrong_date, diacritic |
| bonitate > bonté | ✓ | 5/15 | 5/13 | 1.00 | ✓ | 0.80 | extra_chars, substituted_chars, diacritic |
| pugnos > poinz | ✓ | 3/17 | 3/16 | 1.00 | ✓ | 0.67 | extra_chars, diacritic, substituted_chars |
| regem > rei | ✓ | 3/11 | 3/9 | 1.00 | ✗ | 1.00 | diacritic, substituted_chars, missing_chars |
| peccatos > pechiez | ✓ | 0/24 | 0/12 | – | ✗ | – | diacritic, substituted_chars, missing_chars |
| cinerem > cendre | ✗ | 7/10 | 7/16 | 1.00 | ✗ | 0.86 | substituted_chars, missing_chars, diacritic |
| meliorem > meillor | ✗ | 1/12 | 1/12 | – | ✗ | 1.00 | stress, diacritic, substituted_chars |
| calidum > chaut | ✓ | 5/16 | 5/15 | 1.00 | ✗ | 0.83 | substituted_chars, stress, missing_chars |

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
| 7 | [tšantę̄́re] | | not found |
| 8 | [tšantę̄́r] | [tšantę̄́r] (step 7) | ✓ |
| 9 | [tšãntę̄́r] | [tšãntę̄́r] (step 8) | ✓ |
| 10 | [tšãntẹ̄́r] | [tšãntẹ̄́r] (step 9) | ✓ |
| 11 | [šãntẹ́r] | [šãntẹ̄́r] (step 10) | ✓ |
| 12 | [šãntẹ́] | [šãntẹ̄́] (step 11) | ✓ wrong_date |
| 13 | [šãtẹ́] | [šãtẹ̄́] (step 12) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 6 | [t͜šantę̄́r] | 6: [t͜šantę̄́re] | missing_chars:1 |
| 13 | [šãté] | 13: [šãtẹ́] | diacritic:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
| 1 | [bǫnĭtátę] | [bǫnĭtā́tę] (step 2) | ✓ |
| 2 | [bǫnẹtā́tę] | [bǫnẹtā́tę] (step 3) | ✓ |
| 3 | [bǫntā́tę] | [bǫntā́tę] (step 4) | ✓ |
| 4 | [bọntā́tę] | [bọntā́tę] (step 5) | ✓ |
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
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ́] (step 13) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bǫnĭtā́tĕ] | 1: [bǫnĭtátę] | diacritic:1 |
| 6 | [bọntáętę] | 4: [bọntā́tę] | extra_chars:1 |
| 7 | [bọntę̄́tę] | 4: [bọntā́tę] | substituted_chars:1 |
| 8 | [bọntę̄́t] | 9: [bọntę̄́δ] | substituted_chars:1 |
| 9 | [bọntẹ̄́t] | 12: [bọntẹ̄́] | extra_chars:1 |
| 10 | [bọ̃ntẹ̄́t] | 13: [bọ̃ntẹ̄́] | extra_chars:1 |
| 11 | [bǫ̃ntẹ̄́t] | 14: [bǫ̃ntẹ̄́] | extra_chars:1 |
| 12 | [bǫ̃tẹ̄́t] | 15: [bǫ̃tẹ́] | extra_chars:1 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púṅnōs] | ✓ |
| 1 | [pŭ́ṅnọs] | | not found |
| 2 | [pŭ́yn̮n̮ọs] | | not found |
| 3 | [pọ́yn̮n̮ọs] | | not found |
| 4 | [pọ́yn̮ọs] | | not found |
| 5 | [pọ́yn̮s] | | not found |
| 6 | [pọ́yn̮ts] | | not found |
| 7 | [pọ́i̯nts] | [pọ́i̯nts] (step 8) | ✓ wrong_date |
| 8 | [pọ́ĩnts] | [pọ́ĩnts] (step 9) | ✓ |
| 9 | [pọ̃́ĩnts] | | not found |
| 10 | [pọ̃́ẹ̃nts] | | not found |
| 11 | [pṹẹ̃nts] | | not found |
| 12 | [pũẹ̃́nts] | | not found |
| 13 | [pwẹ̃́nts] | | not found |
| 14 | [pwẹ̃́ns] | | not found |
| 15 | [pwę̃́ns] | | not found |
| 16 | [pwę̃́n(s)] | | not found |
| 17 | [pwę̃́] | [pwę̃́] ← [pwɛ̃] (step 16) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [pú n̮n̮ ōs] | 2: [pŭ́yn̮n̮ọs] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 2 | [pú y n̮n̮ ōs] | 2: [pŭ́yn̮n̮ọs] | diacritic:1, extra_chars:3 |
| 3 | [pọ́ y n̮n̮ ōs] | 3: [pọ́yn̮n̮ọs] | diacritic:1, extra_chars:3 |
| 4 | [pọ́ y n̮n̮ s] | 3: [pọ́yn̮n̮ọs] | substituted_chars:1, extra_chars:2 |
| 5 | [pọ́ y n̮ s] | 3: [pọ́yn̮n̮ọs] | substituted_chars:2, extra_chars:1 |
| 6 | [pọ́ y n̮ts] | 6: [pọ́yn̮ts] | extra_chars:2 |
| 7 | [pọ́ y i̯nts] | 7: [pọ́i̯nts] | extra_chars:3 |
| 10 | [põĩnts] | 8: [pọ́ĩnts] | stress, diacritic:1 |
| 11 | [põĩnts] (graphie: « poinz ») | 8: [pọ́ĩnts] | missing_brackets, unrelated |
| 12 | [põĩns] | 8: [pọ́ĩnts] | stress, diacritic:1, missing_chars:1 |
| 13 | [pwẽns] | 14: [pwẹ̃́ns] | stress, diacritic:1 |
| 14 | [pwẽs] | 14: [pwẹ̃́ns] | stress, substituted_chars:1, missing_chars:1 |
| 15 | [pwę̃́s] ← [pwɛ̃s] | 15: [pwę̃́ns] | missing_chars:1 |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rḗgĕm] | ✓ |
| 1 | [rḗge] | [rḗgĕ] (step 1) | ✓ |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | [rẹ́y] (step 5) | ✓ |
| 5 | [rẹ́i̯] | [rẹ́i̯] (step 6) | ✓ |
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
| 3 | [rẹ́yyę] | 3: [rẹ́yye] | diacritic:1 |
| 4 | [rẹ́yy] | 3: [rẹ́yye] | missing_chars:1 |
| 7 | [rói̯] | 5: [rẹ́i̯] | substituted_chars:1 |
| 8 | [rwe] | 8: [rwẹ́] | stress, diacritic:1 |
| 9 | [rwá] | 8: [rwẹ́] | substituted_chars:1 |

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
| 2 | [pẹkkátọs] | 1: [pẹkkā́tos] | diacritic:1 |
| 3 | [pẹkk̮átọs] | 1: [pẹkkā́tos] | diacritic:2 |
| 4 | [pẹkt̮átọs] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:1 |
| 5 | [pẹkt͜šátọs] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 6 | [pẹt͜šátọs] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:2 |
| 7 | [pẹt͜šíẹtọs] | 14: [pẹtt͜šíẹts] | extra_chars:1, missing_chars:1 |
| 8 | [pẹtšíẹtọs] | 16: [pẹtšíẹts] | extra_chars:1 |
| 9 | [pẹtšíẹs] | 16: [pẹtšíẹts] | missing_chars:1 |
| 10 | [pẹšíẹs] | 20: [pẹšyẹ́s] | stress, substituted_chars:1 |
| 11 | [pẹšẹs] | 20: [pẹšyẹ́s] | stress, missing_chars:1 |
| 12 | [pẹšẹ] | 23: [pẹšẹ́(z)] | stress, missing_chars:1 |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kĭ́nĕrĕm] | ✗ parentheses |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | [t͜sẹ́ndrę] (step 8) | ✓ wrong_date |
| 3 | [tsẹ́ndrę] | [tsẹ́ndrę] (step 9) | ✓ |
| 4 | [tsẹ́ndre̥] | [tsẹ́ndre̥] (step 10) | ✓ |
| 5 | [tsẹ̃́ndre̥] | [tsẹ̃́ndre̥] (step 11) | ✓ |
| 6 | [tsã́ndre̥] | [tsã́ndre̥] (step 12) | ✓ |
| 7 | [sã́ndre̥] | [sã́ndre̥] (step 13) | ✓ |
| 8 | [sã́ndrœ] | [sã́ndrœ] (step 14) | ✓ |
| 9 | [sã́drœ] | | not found |
| 10 | [sã́dR] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kĭ́nĕrĕ] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 2 | [kĭ́nrĕ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [kĭ́nrę] | 1: [kẹ́nęrę] | substituted_chars:1, missing_chars:1 |
| 4 | [k̮ĭ́nrę] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 5 | [t̮ĭ́nrę] | 1: [kẹ́nęrę] | substituted_chars:2, missing_chars:1 |
| 6 | [t͜sĭ́nrę] | 2: [t͜sẹ́ndrę] | substituted_chars:1, missing_chars:1 |
| 7 | [t͜sẹ́nrę] | 2: [t͜sẹ́ndrę] | missing_chars:1 |
| 15 | [sã́ndrǝ] | 7: [sã́ndre̥] | substituted_chars:1 |
| 16 | [sã́ndr] | 7: [sã́ndre̥] | missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlĭṓrĕm] | ✗ parentheses |
| 1 | [melyṓre] | [mĕlyṓre] (step 2) | ✓ |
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
| 1 | [mĕlĭṓre] | 1: [melyṓre] | substituted_chars:1 |
| 3 | [męlyọre] | 1: [melyṓre] | stress, diacritic:2 |
| 4 | [męl̮ọre] | 2: [mel̮ọ́re] | stress, diacritic:1 |
| 5 | [męy l̮ ọre] | 2: [meyl̮yọ́re] | stress, diacritic:1, substituted_chars:1, extra_chars:1 |
| 6 | [męy l̮ uọre] | 2: [meyl̮yọ́re] | stress, diacritic:1, substituted_chars:1, extra_chars:2 |
| 7 | [męi̯l̮uọre] | 2: [meyl̮yọ́re] | stress, diacritic:1, substituted_chars:2 |
| 8 | [męi̯l̮uọr] | 7: [męl̮œ̣́ur] | stress, substituted_chars:2, extra_chars:1 |
| 9 | [męi̯l̮uęr] | 7: [męl̮œ̣́ur] | stress, substituted_chars:2, extra_chars:1 |
| 10 | [męi̯l̮œ̣́r] ← [męi̯l̮ør] | 8: [męl̮œ̣́r] | extra_chars:1 |
| 11 | [męi̯l̮œr] | 8: [męl̮œ̣́r] | stress, diacritic:1, extra_chars:1 |
| 12 | [męyœ́r] ← [męjœr] | 9: [męyœ̣́r] | diacritic:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kắlĭdŭm] | ✓ |
| 1 | [kálĭdŭ(m)] | | not found |
| 2 | [kál(ĭ)dŭ] | | not found |
| 3 | [káłdŭ] | [káłdŭ] (step 3) | ✓ wrong_date |
| 4 | [k̮áłdŭ] | | not found |
| 5 | [t̮áłdŭ] | | not found |
| 6 | [t͜šáłdŭ] | | not found |
| 7 | [t͜šáłdọ] | [t͜šáłdọ] (step 7) | ✓ |
| 8 | [tšáłdọ] | | not found |
| 9 | [tšáłd] | [t͜šáłd] (step 8) | ≈ tie_bar |
| 10 | [tšáłt] | [tšáłt] (step 10) | ✓ |
| 11 | [tšáu̯t] | [tšáu̯t] (step 11) | ✓ |
| 12 | [šáu̯t] | [šáu̯t] (step 12) | ✓ |
| 13 | [šáu̯(t)] | | not found |
| 14 | [šáọ] | | not found |
| 15 | [šấọ] | | not found |
| 16 | [šọ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [káldŭm] | 1: [kálĭdŭ(m)] | missing_chars:1 |
| 2 | [káłdŭm] | 3: [káłdŭ] | extra_chars:1 |
| 4 | [káłdọ] | 3: [káłdŭ] | substituted_chars:1 |
| 5 | [k̮áłdọ] | 4: [k̮áłdŭ] | substituted_chars:1 |
| 6 | [t̮áłdọ] | 5: [t̮áłdŭ] | substituted_chars:1 |
| 9 | [t͜šáłt] | 10: [tšáłt] | tie_bar |
| 13 | [šǫt] | 12: [šáu̯t] | stress, substituted_chars:1, missing_chars:1 |
| 14 | [šǫ] | 16: [šọ́] | stress, diacritic:1 |
| 15 | [šọ] | 16: [šọ́] | stress |
