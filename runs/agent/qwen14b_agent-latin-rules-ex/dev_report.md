# qwen14b_agent-latin-rules-ex — dev

Model `qwen3:14b`, prompt `react-rules-ex`, last run 2026-12-17T20:12:26+00:00.

Change from `agent/qwen14b_agent-latin-rules`: one worked example added to the prompt (sancta > sainte, jury report 2014, after Zink), showing at each step why a rule's conditions hold or not (prompt react-rules-ex); same as qwen8b_agent-latin-rules-ex with qwen3:14b

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 5/8 |
| final form correct | 1/8 |
| jury steps found, exact (recall) | 0.01 |
| model steps that are right, exact (precision) | 0.03 |
| order (words with 2+ steps found) | – |
| dates | 0.00 |
| weighted score: etymon / steps | 0.80 / 0.03 |

Errors (number of model steps with each tag): substituted_chars 25, stress 15, diacritic 15, missing_chars 12, unrelated 10, extra_chars 8, quantity 4, missing_brackets 2, wrong_date 1, tie_bar 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/8 | – | ✗ | – | substituted_chars, missing_chars, extra_chars |
| bonitate > bonté | ✓ | 1/15 | 1/5 | – | ✓ | 0.00 | substituted_chars, diacritic, missing_chars |
| pugnos > poinz | ✓ | 0/17 | 0/2 | – | ✗ | – | missing_chars, diacritic, unrelated |
| regem > rei | ✓ | 0/11 | 0/6 | – | ✗ | – | substituted_chars, stress, diacritic |
| peccatos > pechiez | ✓ | 0/24 | 0/3 | – | ✗ | – | diacritic, missing_chars, substituted_chars |
| cinerem > cendre | ✗ | 0/10 | 0/13 | – | ✗ | – | unrelated, substituted_chars, extra_chars |
| meliorem > meillor | ✗ | 0/12 | 0/4 | – | ✗ | – | stress, missing_chars, quantity |
| calidum > chaut | ✗ | 0/16 | 0/5 | – | ✗ | – | stress, diacritic, quantity |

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
| 1 | [kantā́r̥] | 1: [kantáre] | substituted_chars:1, missing_chars:1 |
| 2 | [k̮antā́r̥] | 2: [k̮antáre] | substituted_chars:1, missing_chars:1 |
| 3 | [t̮antā́r̥] | 3: [t̮antáre] | substituted_chars:1, missing_chars:1 |
| 4 | [t͜šantā́r̥] | 4: [t͜šantáre] | substituted_chars:1, missing_chars:1 |
| 5 | [t͜šẹntā́r̥] | 4: [t͜šantáre] | substituted_chars:2, missing_chars:1 |
| 6 | [t͜šẹntę̥] | 12: [šãntẹ́] | stress, diacritic:1, substituted_chars:1, extra_chars:1 |
| 7 | [t͜šẹntœ] | 12: [šãntẹ́] | stress, substituted_chars:2, extra_chars:1 |
| 8 | [t͜šẹtœ] | 13: [šãtẹ́] | unrelated |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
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
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ́] ← [bɔ̃te] (step 5) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bęnĭtā́tĕ] | 1: [bǫnĭtátę] | diacritic:1, substituted_chars:1 |
| 2 | [bęnẹtā́tĕ] | 2: [bǫnẹtā́tę] | diacritic:1, substituted_chars:1 |
| 3 | [bęnẹtā́t] | 2: [bǫnẹtā́tę] | substituted_chars:1, missing_chars:1 |
| 4 | [bęnẹtã̃] | 11: [bọntę̄́] | stress, substituted_chars:2, extra_chars:1 |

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
| 1 | [púṅōs] | 1: [pŭ́ṅnọs] | diacritic:1, missing_chars:1 |
| 2 | [poinz] | 14: [pwẹ̃́ns] | unrelated |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rḗgĕm] | ✓ |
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
| 1 | [rḗyĕm] | 1: [rḗge] | substituted_chars:1, extra_chars:1 |
| 2 | [rḗyĕ] | 1: [rḗge] | substituted_chars:1 |
| 3 | [rḗy] | 4: [rẹ́y] | diacritic:1 |
| 4 | [rēy] | 4: [rẹ́y] | stress, diacritic:1 |
| 5 | [rẹy] | 4: [rẹ́y] | stress |
| 6 | [rei] | 1: [rḗge] | stress, substituted_chars:1, missing_chars:1 |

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
| 1 | [pekkā́tọs] | 1: [pẹkkā́tos] | diacritic:2 |
| 2 | [pekkā́t̥e̥] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:2, missing_chars:1 |
| 3 | [pẹt̮ā́t̥e̥] | 4: [pẹtt̮ā́dos] | substituted_chars:2, missing_chars:2 |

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
| 2 | [kĭ́nȳrĕm] | 1: [kẹ́nęrę] | unrelated |
| 3 | [kĭ́nȳrĕm] > [kĭ́nȳrĕm] (sans changement immédiat, mais préparation pour les étapes suivantes) | 2: [t͜sẹ́ndrę] | missing_brackets, unrelated |
| 4 | [kĭ́nȳrĕm] > [k̮ĭ́nȳrĕm] | 1: [kẹ́nęrę] | unrelated |
| 5 | [t̮ĭ́nȳrĕm] | 1: [kẹ́nęrę] | unrelated |
| 6 | [t͜sĭ́nȳrĕm] | 2: [t͜sẹ́ndrę] | substituted_chars:3, extra_chars:1 |
| 7 | [t͜sĭ́nȳrĕ̥] | 2: [t͜sẹ́ndrę] | diacritic:1, substituted_chars:2 |
| 8 | [t͜sĩ́nȳrĕ̥] | 2: [t͜sẹ́ndrę] | diacritic:1, substituted_chars:2 |
| 9 | [t͜sãĩ́nȳrĕ̥] | 6: [tsã́ndre̥] | stress, tie_bar, substituted_chars:1, extra_chars:1 |
| 10 | [t͜sęĩ́nȳrĕ̥] | 2: [t͜sẹ́ndrę] | diacritic:1, substituted_chars:2, extra_chars:1 |
| 11 | [t͜sęĩ́nȳrœ] | 2: [t͜sẹ́ndrę] | substituted_chars:3, extra_chars:1 |
| 12 | [t͜sęĩ́nȳrœ] > [t͜sęĩ́nȳrœ] (sans changement immédiat, mais préparation pour les étapes suivantes) | 2: [t͜sẹ́ndrę] | missing_brackets, unrelated |
| 13 | [sẽ̃tRẹ́] ← [sẽ̃tʁe] | 10: [sã́dR] | unrelated |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕ́lĭŏr] | ✗ stress, quantity, missing_chars:2 |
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
| 1 | [mĕ́lŏr] | 1: [melyṓre] | stress, quantity, missing_chars:2 |
| 2 | [mĕ̄́lŏr] | 1: [melyṓre] | stress, quantity, missing_chars:2 |
| 3 | [mę́lǫr] | 8: [męl̮œ̣́r] | stress, diacritic:1, substituted_chars:1 |
| 4 | [mę̃́lǫ̃r] | 8: [męl̮œ̣́r] | unrelated |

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
| 1 | [kālī́du] | 2: [kál(ĭ)dŭ] | stress, quantity |
| 2 | [kālī̯du] | 2: [kál(ĭ)dŭ] | stress, quantity, diacritic:1 |
| 3 | [kālĩdu] | 2: [kál(ĭ)dŭ] | stress, diacritic:1 |
| 4 | [kālẽdu] | 2: [kál(ĭ)dŭ] | stress, substituted_chars:1 |
| 5 | [kãlẽdu] | 2: [kál(ĭ)dŭ] | stress, diacritic:1, substituted_chars:1 |
