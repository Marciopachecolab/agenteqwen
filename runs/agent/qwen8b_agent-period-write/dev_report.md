# qwen8b_agent-period-write — dev

Model `qwen3:8b`, prompt `react-period-write`, last run 2026-12-18T12:39:12+00:00.

Change from `agent/qwen8b_agent-period-ex`: new tool write_form(current_form, rule_id): two model calls without thinking (write the form from the rule's 'change' field in free text, then extract the form); steps with no rule are skipped and removed from the example (prompt react-period-write)

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 5/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.01 |
| model steps that are right, exact (precision) | 0.02 |
| order (words with 2+ steps found) | – |
| dates | 1.00 |
| weighted score: etymon / steps | 0.80 / 0.00 |

Errors (number of model steps with each tag): unrelated 27, stress 10, missing_brackets 9, substituted_chars 8, missing_chars 8, extra_chars 5, diacritic 3, quantity 3

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 1/13 | 1/8 | – | ✗ | 1.00 | unrelated, extra_chars, missing_brackets |
| bonitate > bonté | ✓ | 0/15 | 0/6 | – | ✗ | – | diacritic, missing_chars, stress |
| pugnos > poinz | ✓ | 0/17 | 0/5 | – | ✗ | – | missing_brackets, unrelated, extra_chars |
| regem > rei | ✓ | 0/11 | 0/4 | – | ✗ | – | substituted_chars, missing_chars, stress |
| peccatos > pechiez | ✓ | 0/24 | 0/6 | – | ✗ | – | unrelated |
| cinerem > cendre | ✗ | 0/10 | 0/5 | – | ✗ | – | unrelated, missing_brackets |
| meliorem > meillor | ✗ | 0/12 | 0/4 | – | ✗ | – | unrelated, missing_brackets, extra_chars |
| calidum > chaut | ✗ | 0/16 | 0/6 | – | ✗ | – | stress, quantity, missing_chars |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantā́rĕ] | ✓ |
| 1 | [kantáre] | | not found |
| 2 | [k̮antáre] | [k̮antā́rĕ] (step 1) | ✓ |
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
| 2 | [k̮a i̯n tá i̯ rĕ] | 2: [k̮antáre] | extra_chars:6 |
| 3 | [k̮a n tá rĕ] | 2: [k̮antáre] | extra_chars:3 |
| 4 | [k̮e̥ n t̥e̥ rĕ] | 2: [k̮antáre] | unrelated |
| 5 | kentère | 1: [kantáre] | missing_brackets, stress, substituted_chars:2 |
| 6 | [sę̃tœ́] ← [sɛ̃tœ] | 13: [šãtẹ́] | unrelated |
| 7 | [sę̃́tǝ] ← [sɛ̃tǝ] | 13: [šãtẹ́] | unrelated |
| 8 | [sę̃́t] ← [sɛ̃t] | 13: [šãtẹ́] | unrelated |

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
| 1 | [bŏnĭtā́t] | 1: [bǫnĭtátę] | diacritic:1, missing_chars:1 |
| 2 | [bǫnitàt] | 1: [bǫnĭtátę] | stress, diacritic:1, missing_chars:1 |
| 3 | [bǫnìt] | 3: [bǫntā́tę] | stress, substituted_chars:1, missing_chars:2 |
| 4 | [bǫnìe̥] | 11: [bọntę̄́] | unrelated |
| 5 | [bǫnìe] | 11: [bọntę̄́] | unrelated |
| 6 | [bǫ̃tę́] ← [bɔ̃tɛ] | 15: [bǫ̃tẹ́] | diacritic:1 |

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
| 1 | pú i̯n nōs | 1: [pŭ́ṅnọs] | missing_brackets, unrelated |
| 2 | pü i̯n nōs | 7: [pọ́i̯nts] | missing_brackets, unrelated |
| 3 | pü ĩ nōs | 8: [pọ́ĩnts] | missing_brackets, stress, substituted_chars:2, extra_chars:2 |
| 4 | Ṽ ĩ nōs | 8: [pọ́ĩnts] | missing_brackets, unrelated |
| 5 | pǫ̃́z ← pɔ̃z | 17: [pwę̃́] | missing_brackets, unrelated |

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
| 1 | [rẏg] | 1: [rḗge] | stress, substituted_chars:1, missing_chars:1 |
| 2 | [rọg] | 1: [rḗge] | stress, substituted_chars:1, missing_chars:1 |
| 3 | [rǫ́g] ← [rɔg] | 6: [rǫ́i̯] | substituted_chars:1 |
| 4 | [ręí] ← [rɛi] | 4: [rẹ́y] | unrelated |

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
| 1 | [pek̮kǫ́s] ← [p e k̮ k ɔ s] | 20: [pe̥šyẹ́s] | unrelated |
| 2 | [pet̮tǫ́s] ← [p e t̮ t ɔ s] | 20: [pe̥šyẹ́s] | unrelated |
| 3 | [pet͜štǫ́s] ← [p e t͜š t ɔ s] | 20: [pe̥šyẹ́s] | unrelated |
| 4 | [pet͜štǫ́e̥] ← [p e t͜š t ɔ e̥] | 20: [pe̥šyẹ́s] | unrelated |
| 5 | [p e t͜š t i ǝ] | 5: [pẹtt͜šā́dos] | unrelated |
| 6 | [p e t͜š i ǝ] | 5: [pẹtt͜šā́dos] | unrelated |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kĭ́nis] | ✗ substituted_chars:2, missing_chars:2 |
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
| 1 | [kĭ́sis] | 1: [kẹ́nęrę] | unrelated |
| 2 | [kyssy] | 1: [kẹ́nęrę] | unrelated |
| 3 | [kʏssy] | 1: [kẹ́nęrę] | unrelated |
| 4 | kʏs̩e̥ | 10: [sã́dR] | missing_brackets, unrelated |
| 5 | kʏs̩œ | 9: [sã́drœ] | missing_brackets, unrelated |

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
| 1 | [męlìǫręm] | 1: [melyṓre] | unrelated |
| 2 | [męlìǫröm] | 1: [melyṓre] | unrelated |
| 3 | męliǫrǫ́m ← mɛlɪɔrɔm | 1: [melyṓre] | missing_brackets, unrelated |
| 4 | [męyl̮ǫ́r] ← [mɛjʎɔr] | 8: [męl̮œ̣́r] | substituted_chars:1, extra_chars:1 |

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
| 2 | [kālíd] | 2: [kál(ĭ)dŭ] | stress, missing_chars:1 |
| 3 | [kālīd] | 2: [kál(ĭ)dŭ] | stress, quantity, missing_chars:1 |
| 4 | [t͜sālīd] | 2: [kál(ĭ)dŭ] | stress, quantity, substituted_chars:1, extra_chars:1, missing_chars:1 |
| 5 | [t͜sld] | 2: [kál(ĭ)dŭ] | unrelated |
| 6 | [t͜svd] | 3: [káłdŭ] | unrelated |
