# agent_latin_rules — dev, run 2

Model `qwen3:8b`, prompt `react-rules`, last run 2026-12-06T10:09:42+00:00.

Change from `agent/agent_latin`: the three rule tools are added (rules_in_period, search_rules, get_rule), with their description and a period-by-period method in the prompt (prompt react-rules)

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 4/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.00 |
| model steps that are right, exact (precision) | 0.00 |
| order (words with 2+ steps found) | – |
| dates | 0.00 |
| weighted score: etymon / steps | 0.80 / 0.01 |

Errors (number of model steps with each tag): stress 13, substituted_chars 11, extra_chars 9, unrelated 6, diacritic 6, missing_chars 5, quantity 5, wrong_date 1, parentheses 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/5 | – | ✗ | – | stress, substituted_chars, unrelated |
| bonitate > bonté | ✗ | 0/15 | 0/1 | – | ✗ | – | missing_chars, stress, substituted_chars |
| pugnos > poinz | ✓ | 0/17 | 0/1 | – | ✗ | – | missing_chars, stress, diacritic |
| regem > rei | ✓ | 0/11 | 0/5 | – | ✗ | – | extra_chars, substituted_chars, stress |
| peccatos > pechiez | ✓ | 0/24 | 0/4 | – | ✗ | – | diacritic, missing_chars, substituted_chars |
| cinerem > cendre | ✗ | 0/10 | 0/2 | – | ✗ | – | unrelated |
| meliorem > meillor | ✗ | 0/12 | 0/2 | – | ✗ | – | extra_chars, substituted_chars, stress |
| calidum > chaut | ✗ | 0/16 | 0/4 | – | ✗ | 0.00 | stress, quantity, extra_chars |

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
| 1 | [kantārĕ] | 1: [kantáre] | stress |
| 2 | [kentārĕ] | 1: [kantáre] | stress, substituted_chars:1 |
| 3 | [kent͜sārĕ] | 1: [kantáre] | stress, substituted_chars:2, extra_chars:1 |
| 4 | [kent͜sę́r] ← [kent͜sɛr] | 1: [kantáre] | unrelated |
| 5 | [kant͜sę́] ← [kant͜sɛ] | 1: [kantáre] | unrelated |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏ́nĭtās] | ✗ stress, substituted_chars:1, missing_chars:1 |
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
| 1 | [bōnītās] | 1: [bǫnĭtátę] | stress, quantity, diacritic:1, substituted_chars:1, missing_chars:1 |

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
| 1 | [pūnōs] | 1: [pŭ́ṅnọs] | stress, quantity, diacritic:1, missing_chars:1 |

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
| 1 | [rḗgĕm] | 1: [rḗge] | extra_chars:1 |
| 2 | [rẹgẹm] | 2: [rẹ́ge] | stress, substituted_chars:1, extra_chars:1 |
| 3 | [rẹgẹi̯m] | 2: [rẹ́ge] | stress, substituted_chars:1, extra_chars:2 |
| 4 | [rẹgẹi̯] | 2: [rẹ́ge] | stress, substituted_chars:1, extra_chars:1 |
| 5 | [ręí] ← [rɛi] | 4: [rẹ́y] | unrelated |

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
| 1 | [pekkā́tōs] | 1: [pẹkkā́tos] | diacritic:1 |
| 2 | [pekkā́tō] | 1: [pẹkkā́tos] | diacritic:1, missing_chars:1 |
| 3 | [pekkī́tō] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 4 | [pečię́z] ← [pečiɛz] | 21: [pe̥šyẹ́(z)] | unrelated |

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
| 1 | [kĭnĕm] | 1: [kẹ́nęrę] | unrelated |
| 2 | [kĕn] | 1: [kẹ́nęrę] | unrelated |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlĭṓrĕm] | ✗ parentheses |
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
| 1 | [mĕlĭōrĕm] | 1: [melyṓre] | stress, substituted_chars:1, extra_chars:1 |
| 2 | [meillor] | 1: [melyṓre] | stress, substituted_chars:1, extra_chars:1, missing_chars:1 |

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
| 13 | [šáu̯(t)] | [šáu̯] ← [ʃaʊ̯] (step 4) | ≈ parentheses, wrong_date |
| 14 | [šáọ] | | not found |
| 15 | [šấọ] | | not found |
| 16 | [šọ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kālī́dŭm] | 1: [kálĭdŭ(m)] | stress, quantity |
| 2 | [t͜sālī́dŭm] | 1: [kálĭdŭ(m)] | stress, quantity, substituted_chars:1, extra_chars:1 |
| 3 | [t͜sālī̯dŭm] | 1: [kálĭdŭ(m)] | stress, quantity, diacritic:1, substituted_chars:1, extra_chars:1 |
