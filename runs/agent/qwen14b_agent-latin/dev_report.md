# qwen14b_agent-latin — dev

Model `qwen3:14b`, prompt `react-latin`, last run 2026-12-17T18:41:46+00:00.

Change from `agent/qwen8b_agent-latin`: same agent, bigger model: qwen3:14b instead of qwen3:8b

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 5/8 |
| final form correct | 2/8 |
| jury steps found, exact (recall) | 0.03 |
| model steps that are right, exact (precision) | 0.10 |
| order (words with 2+ steps found) | – |
| dates | 0.00 |
| weighted score: etymon / steps | 0.88 / 0.06 |

Errors (number of model steps with each tag): missing_chars 12, unrelated 12, stress 9, substituted_chars 9, diacritic 6, wrong_date 3, missing_brackets 2, extra_chars 2

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/2 | – | ✗ | – | stress, missing_chars, substituted_chars |
| bonitate > bonté | ✓ | 0/15 | 0/5 | – | ✗ | – | missing_chars, diacritic, stress |
| pugnos > poinz | ✓ | 0/17 | 0/5 | – | ✗ | – | unrelated, missing_brackets |
| regem > rei | ✓ | 1/11 | 1/4 | – | ✗ | 0.00 | stress, substituted_chars, wrong_date |
| peccatos > pechiez | ✓ | 0/24 | 0/3 | – | ✗ | – | unrelated |
| cinerem > cendre | ✗ | 1/10 | 1/4 | – | ✓ | 0.00 | substituted_chars, missing_chars, diacritic |
| meliorem > meillor | ✗ | 0/12 | 0/4 | – | ✗ | – | missing_chars, stress, substituted_chars |
| calidum > chaut | ✗ | 1/16 | 1/3 | – | ✓ | 0.00 | stress, extra_chars, unrelated |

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
| 1 | [kantār] | 1: [kantáre] | stress, missing_chars:1 |
| 2 | [kentār] | 1: [kantáre] | stress, substituted_chars:1, missing_chars:1 |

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
| 15 | [bǫ̃tẹ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bŏnĭtā́] | 1: [bǫnĭtátę] | diacritic:1, missing_chars:2 |
| 2 | [bŏnĭntā́] | 1: [bǫnĭtátę] | stress, diacritic:1, substituted_chars:2, missing_chars:1 |
| 3 | [bōnātā] | 3: [bǫntā́tę] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 4 | [bōnēt] | 11: [bọntę̄́] | unrelated |
| 5 | [bōnę́] ← [bōnɛ] | 11: [bọntę̄́] | diacritic:1, missing_chars:1 |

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
| 1 | [púnnōs] > [púnnōs] (transition vers le latin vulgaire, sans changement immédiat) | 1: [pŭ́ṅnọs] | missing_brackets, unrelated |
| 2 | [púnnōs] > [púnnōs] (perte possible du 'g' en milieu vocalique) | 1: [pŭ́ṅnọs] | missing_brackets, unrelated |
| 3 | [púnnōs] > [pōn̥z] | 1: [pŭ́ṅnọs] | unrelated |
| 4 | [pōn̥z] > [poi̯nz] | 7: [pọ́i̯nts] | unrelated |
| 5 | [poi̯nz] > [poi̯nz] | 7: [pọ́i̯nts] | unrelated |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rḗgĕm] | ✓ |
| 1 | [rḗge] | [rḗgē] (step 1) | ✓ wrong_date |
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
| 2 | [rēi] | 1: [rḗge] | stress, substituted_chars:1, missing_chars:1 |
| 3 | [rōi] | 4: [rẹ́y] | unrelated |
| 4 | [rwa] | 8: [rwẹ́] | stress, substituted_chars:1 |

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
| 1 | [pekkā́tōs]>[pękkǫ̃z] ← [pekkā́tōs] > [pɛkkɔ̃z] | 1: [pẹkkā́tos] | unrelated |
| 2 | [pękkǫ̃z]>[pękiyẹ́z] ← [pɛkkɔ̃z] > [pɛkijez] | 21: [pe̥šyẹ́(z)] | unrelated |
| 3 | [pękiyez]>[pęki̯ẹ́z] ← [pɛkijez] > [pɛki̯ez] | 21: [pe̥šyẹ́(z)] | unrelated |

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
| 10 | [sã́dR] | [sã̃́dR] ← [sã̃.dʁ] (step 4) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kĭ́nęr] ← [kĭ́nɛr] | 1: [kẹ́nęrę] | substituted_chars:1, missing_chars:1 |
| 2 | [kę́nęr] ← [kɛ́nɛr] | 1: [kẹ́nęrę] | diacritic:1, missing_chars:1 |
| 3 | [kę́nędR] ← [kɛ́nɛdʁ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:2 |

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
| 1 | [melior] | 1: [melyṓre] | stress, substituted_chars:1, missing_chars:1 |
| 2 | [meillor] | 1: [melyṓre] | stress, substituted_chars:1, extra_chars:1, missing_chars:1 |
| 3 | [meilleur] | 1: [melyṓre] | unrelated |
| 4 | [męyœ̣́] ← [mɛjø] | 9: [męyœ̣́r] | missing_chars:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kă-lí-dŭm] | ✗ stress, extra_chars:2 |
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
| 16 | [šọ́] | [šọ̄́] ← [ʃō] (step 3) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kă-lí-dŭ] | 2: [kál(ĭ)dŭ] | stress, extra_chars:2 |
| 2 | [kă-lō] | 3: [káłdŭ] | unrelated |
