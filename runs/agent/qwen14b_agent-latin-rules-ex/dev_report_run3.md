# qwen14b_agent-latin-rules-ex — dev, run 3

Model `qwen3:14b`, prompt `react-rules-ex`, last run 2026-12-17T21:14:18+00:00.

Change from `agent/qwen14b_agent-latin-rules`: one worked example added to the prompt (sancta > sainte, jury report 2014, after Zink), showing at each step why a rule's conditions hold or not (prompt react-rules-ex); same as qwen8b_agent-latin-rules-ex with qwen3:14b

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 5/8 |
| final form correct | 1/8 |
| jury steps found, exact (recall) | 0.02 |
| model steps that are right, exact (precision) | 0.04 |
| order (words with 2+ steps found) | – |
| dates | 0.50 |
| weighted score: etymon / steps | 0.80 / 0.03 |

Errors (number of model steps with each tag): diacritic 19, unrelated 18, stress 14, substituted_chars 12, missing_chars 11, extra_chars 4, quantity 3, wrong_date 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 1/13 | 1/10 | – | ✓ | 0.00 | diacritic, substituted_chars, unrelated |
| bonitate > bonté | ✓ | 0/15 | 0/8 | – | ✗ | – | unrelated |
| pugnos > poinz | ✓ | 0/17 | 0/8 | – | ✗ | – | stress, diacritic, substituted_chars |
| regem > rei | ✓ | 1/11 | 1/4 | – | ✗ | 1.00 | stress, missing_chars |
| peccatos > pechiez | ✓ | 0/24 | 0/8 | – | ✗ | – | diacritic, missing_chars, extra_chars |
| cinerem > cendre | ✗ | 0/10 | 0/5 | – | ✗ | – | unrelated, missing_chars, stress |
| meliorem > meillor | ✗ | 0/12 | 0/1 | – | ✗ | – | stress, substituted_chars, diacritic |
| calidum > chaut | ✗ | 0/16 | 0/4 | – | ✗ | – | stress, quantity, diacritic |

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
| 13 | [šãtẹ́] | [šãtẹ́] ← [ʃɑ̃.te] (step 10) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kantā́r̥e̥] | 1: [kantáre] | diacritic:2 |
| 2 | [kantā́r̥ę] | 1: [kantáre] | diacritic:2 |
| 3 | [t͜santā́r̥ę] | 4: [t͜šantáre] | diacritic:3 |
| 4 | [t͜sãntā́r̥ę] ← [t͜sɑ̃ntā́r̥ę] | 4: [t͜šantáre] | diacritic:4 |
| 5 | [t͜sę̃ntā́r̥ę] ← [t͜sɛ̃ntā́r̥ę] | 4: [t͜šantáre] | diacritic:3, substituted_chars:1 |
| 6 | [t͜sę̃ntā́r̥] ← [t͜sɛ̃ntā́r̥] | 4: [t͜šantáre] | diacritic:1, substituted_chars:2, missing_chars:1 |
| 7 | [t͜sę̃́ntœ̥] ← [t͜sɛ̃ntœ̥] | 12: [šãntẹ́] | unrelated |
| 8 | [t͜sęntœ́] ← [t͜sɛntœ] | 12: [šãntẹ́] | unrelated |
| 9 | [šęntœ́] ← [ʃɛntœ] | 12: [šãntẹ́] | substituted_chars:2 |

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
| 1 | [bŏnĭtā́tĕ] → [bŏnytā́tĕ] | 1: [bǫnĭtátę] | unrelated |
| 2 | [bŏnytā́tĕ] → [bŏnẹtā́tĕ] | 2: [bǫnẹtā́tę] | unrelated |
| 3 | [bŏnẹtā́tĕ] → [bŏnẹtā́t̥] | 2: [bǫnẹtā́tę] | unrelated |
| 4 | [bŏnẹtā́t̥] → [bŏnẹtā́] | 2: [bǫnẹtā́tę] | unrelated |
| 5 | [bŏnẹtā́]→[bǫ̃ntā́] ← [bŏnẹtā́] → [bɔ̃ntā́] | 2: [bǫnẹtā́tę] | unrelated |
| 6 | [bǫ̃ntā́]→[bǫ̃nte̥] ← [bɔ̃ntā́] → [bɔ̃nte̥] | 3: [bǫntā́tę] | unrelated |
| 7 | [bǫ̃nte̥]→[bǫ̃ntẹ́] ← [bɔ̃nte̥] → [bɔ̃nte] | 14: [bǫ̃ntẹ̄́] | unrelated |
| 8 | [bǫ̃nte]→[bǫ̃ntẹ́] ← [bɔ̃nte] → [bɔ̃nte] | 14: [bǫ̃ntẹ̄́] | unrelated |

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
| 1 | [púṅǫs] | 1: [pŭ́ṅnọs] | diacritic:1, missing_chars:1 |
| 2 | [pọṅǫs] | 5: [pọ́yn̮s] | stress, substituted_chars:2 |
| 3 | [pọṅ̮ǫs] | 5: [pọ́yn̮s] | stress, substituted_chars:2 |
| 4 | [pọyṅ̮ǫs] | 4: [pọ́yn̮ọs] | stress, diacritic:2 |
| 5 | [pọyṅǫs] | 4: [pọ́yn̮ọs] | stress, diacritic:2 |
| 6 | [põ̯ṅǫs] | 1: [pŭ́ṅnọs] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 7 | [pǫ̃ṅǫ́s] ← [pɔ̃ṅǫs] | 1: [pŭ́ṅnọs] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 8 | [pǫ̃́z] ← [pɔ̃.z] | 17: [pwę̃́] | unrelated |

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
| 2 | [rẹgĕ] | 2: [rẹ́ge] | stress |
| 3 | [rẹg] | 2: [rẹ́ge] | stress, missing_chars:1 |
| 4 | [rẹ] | 4: [rẹ́y] | stress, missing_chars:1 |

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
| 1 | [pekkā́tō] | 1: [pẹkkā́tos] | diacritic:1, missing_chars:1 |
| 2 | [pek̮kā́tō] | 1: [pẹkkā́tos] | diacritic:2, missing_chars:1 |
| 3 | [pekt̮kā́tō] | 1: [pẹkkā́tos] | diacritic:1, extra_chars:1, missing_chars:1 |
| 4 | [pekt͜škā́tō] | 1: [pẹkkā́tos] | diacritic:1, extra_chars:2, missing_chars:1 |
| 5 | [pekt͜škā́tōe̥] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:1, extra_chars:2 |
| 6 | [pekt͜škā́te̥] | 1: [pẹkkā́tos] | unrelated |
| 7 | [pekt͜škā́t̥] | 1: [pẹkkā́tos] | unrelated |
| 8 | [pekt͜škā́t] | 1: [pẹkkā́tos] | unrelated |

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
| 2 | [kĭ́n̮rĕm] | 1: [kẹ́nęrę] | unrelated |
| 3 | [kĭ́n̮r̥m] | 1: [kẹ́nęrę] | unrelated |
| 4 | [kĩ̯r̥m] | 10: [sã́dR] | unrelated |
| 5 | [sęntœ] | 8: [sã́ndrœ] | stress, substituted_chars:2, missing_chars:1 |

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
| 1 | [mẹ́lẹ́ǫr] | 6: [mẹl̮ẹ́ur] | stress, diacritic:1, substituted_chars:1 |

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
| 1 | [k̮ālī́dŭm] | 1: [kálĭdŭ(m)] | stress, quantity, diacritic:1 |
| 2 | [t̮ālī́dŭm] | 1: [kálĭdŭ(m)] | stress, quantity, substituted_chars:1 |
| 3 | [t͜šālī́dŭm] | 1: [kálĭdŭ(m)] | stress, quantity, substituted_chars:1, extra_chars:1 |
| 4 | [šǫ́] ← [ʃɔ] | 16: [šọ́] | diacritic:1 |
